"""Turn the eval set's Source URLs into clean JSON files in data/raw/.

Modes (run from the repo root):

    # 1. Download every Source URL from data/eval/questions.md
    .venv/Scripts/python -m src.ingest.fetch_pages

    # 1b. Download the URLs listed in a text file (one per line; blank lines and # comments ignored)
    .venv/Scripts/python -m src.ingest.fetch_pages --urls-file data/distractors.txt

    # 2. Read pages you saved from your browser (File > Save as, "Webpage, Complete" or "HTML only")
    .venv/Scripts/python -m src.ingest.fetch_pages --from-dir            # uses data/raw_html/
    .venv/Scripts/python -m src.ingest.fetch_pages --from-dir some/dir

Output: one file per page in data/raw/, shaped {url, title, description, text, fetched_at}.
Failures are logged and listed in data/raw/failed_urls.txt (web mode),
data/raw/failed_<file stem>.txt (--urls-file mode)
or data/raw/failed_files.txt (local mode).
"""

import argparse
import json
import logging
import random
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
import trafilatura

ROOT = Path(__file__).resolve().parents[2]
QUESTIONS_FILE = ROOT / "data" / "eval" / "questions.md"
RAW_DIR = ROOT / "data" / "raw"
HTML_DIR = ROOT / "data" / "raw_html"
ALLOW_SHORT_FILE = HTML_DIR / "allow_short.txt"  # URLs reviewed by hand that may be under MIN_CHARS

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; multilingual-assistant-research-bot/0.1)"}
TIMEOUT_S = 20
MIN_CHARS = 500  # below this, extraction almost certainly missed the real content

log = logging.getLogger("fetch_pages")


# ---------- shared helpers ----------

def read_source_urls(path: Path) -> list[str]:
    """Return unique 'Source URL:' values in the order they first appear."""
    urls = re.findall(r"Source URL:\s*(\S+)", path.read_text(encoding="utf-8"))
    return list(dict.fromkeys(urls))  # dedupe, keep order


def read_url_lines(path: Path) -> list[str]:
    """Return the lines of a URL list file, skipping blank lines and # comments, deduped in order."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    return list(dict.fromkeys(line for line in lines if line and not line.startswith("#")))


def url_to_filename(url: str) -> str:
    """https://www.rta.qld.gov.au/breaklease -> rta.qld.gov.au_breaklease.json"""
    name = re.sub(r"^https?://(www\.)?", "", url)
    name = re.sub(r"[^A-Za-z0-9.-]+", "_", name).strip("_")
    return name + ".json"


def extract_page(html: str, url: str, fetched_at: datetime, allow_short: bool = False) -> dict:
    """Pull the main text out of raw HTML. Raises ValueError if it looks wrong.

    allow_short: page was reviewed by hand and is genuinely short, so only warn under MIN_CHARS.
    """
    # trafilatura finds the main content block and drops nav, menus, footers, cookie banners.
    text = (trafilatura.extract(html, url=url, include_comments=False, include_tables=True) or "").strip()
    if not text:
        raise ValueError("no main text extracted")
    if len(text) < MIN_CHARS:
        if not allow_short:
            # Usually a JS-rendered page or the extractor grabbed the wrong block.
            raise ValueError(f"main text too short ({len(text)} chars), check manually")
        log.warning("SHORT %s (%d chars), allowed by %s", url, len(text), ALLOW_SHORT_FILE.name)

    meta = trafilatura.extract_metadata(html, default_url=url)
    return {
        "url": url,
        "title": meta.title if meta and meta.title else "",
        # The page's <meta name="description"> summary; some pages state key facts only here.
        "description": meta.description if meta and meta.description else "",
        "text": text,
        "fetched_at": fetched_at.isoformat(timespec="seconds"),
    }


def save_page(page: dict) -> Path:
    out = RAW_DIR / url_to_filename(page["url"])
    out.write_text(json.dumps(page, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def write_failures(path: Path, failed: list[tuple[str, str]], total: int) -> None:
    if failed:
        path.write_text("\n".join(f"{item}\t{err}" for item, err in failed) + "\n", encoding="utf-8")
        log.warning("%d of %d failed, see %s", len(failed), total, path)
    else:
        path.unlink(missing_ok=True)
        log.info("All %d succeeded", total)


# ---------- mode 1: download from the web ----------

def fetch_from_web(urls: list[str], failures_file: Path = RAW_DIR / "failed_urls.txt") -> None:
    failed: list[tuple[str, str]] = []
    for i, url in enumerate(urls):
        if i > 0:
            time.sleep(random.uniform(1, 2))  # be polite to government servers
        try:
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT_S)
            resp.raise_for_status()
            page = extract_page(resp.text, url, datetime.now(timezone.utc))
        except Exception as e:  # network error, HTTP 4xx/5xx, or bad extraction
            log.warning("FAILED %s (%s)", url, e)
            failed.append((url, str(e)))
            continue
        out = save_page(page)
        log.info("OK %s -> %s (%d chars)", url, out.name, len(page["text"]))

    write_failures(failures_file, failed, len(urls))


# ---------- mode 2: read browser-saved HTML files ----------

def normalize_url(url: str) -> str:
    """Compare URLs loosely: ignore scheme, 'www.', query string, fragment, trailing slash, case."""
    url = re.sub(r"^https?://(www\.)?", "", url.strip().lower())
    return re.split(r"[?#]", url)[0].rstrip("/")


def find_page_url(html: str) -> str | None:
    """Work out which URL a saved file came from.

    1. Browsers add '<!-- saved from url=(0045)https://... -->' when saving a complete page.
    2. Otherwise fall back to the page's own <link rel="canonical"> / og:url.
    """
    m = re.search(r"saved from url=\(\d+\)(\S+?)\s*-->", html[:2000])
    if m:
        return m.group(1)
    meta = trafilatura.extract_metadata(html)
    return meta.url if meta and meta.url else None


def read_allow_short() -> set[str]:
    """Normalized URLs from allow_short.txt (one per line; blank lines and # comments ignored)."""
    if not ALLOW_SHORT_FILE.exists():
        return set()
    lines = ALLOW_SHORT_FILE.read_text(encoding="utf-8").splitlines()
    return {normalize_url(line) for line in lines if line.strip() and not line.strip().startswith("#")}


def load_from_dir(html_dir: Path, eval_urls: list[str]) -> None:
    files = sorted(p for p in html_dir.iterdir() if p.suffix.lower() in {".html", ".htm"})
    if not files:
        log.warning("No .html files in %s", html_dir)
        return
    log.info("Found %d HTML files in %s", len(files), html_dir)

    # Map loose URL -> exact eval URL, so output files match the URLs in questions.md.
    by_norm = {normalize_url(u): u for u in eval_urls}
    allow_short = read_allow_short()
    if allow_short:
        log.info("%d URLs in %s may be short", len(allow_short), ALLOW_SHORT_FILE.name)
    covered: set[str] = set()
    failed: list[tuple[str, str]] = []

    for path in files:
        try:
            html = path.read_text(encoding="utf-8", errors="replace")
            found = find_page_url(html)
            if not found:
                raise ValueError("can't tell which URL this page came from (no 'saved from' or canonical link)")
            url = by_norm.get(normalize_url(found))
            if url is None:
                log.warning("%s: %s is not a Source URL in questions.md, saving anyway", path.name, found)
                url = found
            # Use the file's modified time as "fetched_at": that's when you saved it.
            saved_at = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
            page = extract_page(html, url, saved_at, allow_short=normalize_url(url) in allow_short)
        except Exception as e:
            log.warning("FAILED %s (%s)", path.name, e)
            failed.append((path.name, str(e)))
            continue
        out = save_page(page)
        covered.add(url)
        log.info("OK %s -> %s (%d chars)", path.name, out.name, len(page["text"]))

    write_failures(RAW_DIR / "failed_files.txt", failed, len(files))

    # Tell the user which eval URLs still have no JSON at all (from either mode).
    # A JSON left over from an earlier run still counts, but we warn so a failure isn't hidden.
    missing = [u for u in eval_urls if u not in covered and not (RAW_DIR / url_to_filename(u)).exists()]
    for u in missing:
        log.warning("Still missing: %s", u)
    stale = [u for u in eval_urls if u not in covered and (RAW_DIR / url_to_filename(u)).exists()]
    for u in stale:
        log.warning("Not refreshed this run (using an older JSON): %s", u)
    if not missing:
        log.info("Every Source URL in questions.md now has a JSON file in %s", RAW_DIR)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--from-dir", nargs="?", const=HTML_DIR, type=Path, metavar="DIR",
        help=f"read saved .html files instead of downloading (default DIR: {HTML_DIR.relative_to(ROOT)})",
    )
    mode.add_argument(
        "--urls-file", type=Path, metavar="FILE",
        help="download the URLs in FILE (one per line) instead of the Source URLs in questions.md",
    )
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if args.urls_file:
        if not args.urls_file.is_file():
            parser.error(f"{args.urls_file} is not a file")
        urls = read_url_lines(args.urls_file)
        log.info("Found %d unique URLs in %s", len(urls), args.urls_file.name)
        fetch_from_web(urls, RAW_DIR / f"failed_{args.urls_file.stem}.txt")
        return

    urls = read_source_urls(QUESTIONS_FILE)
    log.info("Found %d unique source URLs in %s", len(urls), QUESTIONS_FILE.name)

    if args.from_dir:
        if not args.from_dir.is_dir():
            parser.error(f"{args.from_dir} is not a directory")
        load_from_dir(args.from_dir, urls)
    else:
        fetch_from_web(urls)


if __name__ == "__main__":
    main()
