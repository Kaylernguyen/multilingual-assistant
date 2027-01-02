# Project Notes — decisions and why

## Week 1 — Eval set
- Built 26 eval questions (VI + EN) before writing any code, so every change can be measured.
- Question types: single-fact, multi-source, partial, unanswerable, false-premise, ambiguous — each tests a different failure.
- Key facts only contain info the answer adds (not words from the question), so grading isn't fooled.
- Plan: grade with an LLM judge using key facts as the rubric, then check the judge against my own grading on ~20 answers.

## Week 2 — Data collection
- Gov sites (Services Australia, ATO, Fair Work…) block scrapers (403). I chose not to bypass bot protection; saved pages manually from the browser and built a local-file ingestion mode instead.
- myGov needs JavaScript, so downloading gave only the menu; a browser save fixed it.
- Quality filter: pages under 500 chars are rejected. Short pages I've reviewed by hand go in allow_short.txt — automatic filter + human review for exceptions.
- Gov URLs change (Fair Work redirected minimum-wages). Eval URLs updated; "Date checked" tracks this.
- Some facts only appear in the page title/meta description (RHCA–New Zealand), so I keep title + description as metadata for the chunker to use.
- Q12 source moved from the RTA entry-to-the-property page (no "7 days" in its text) to the routine inspections page, which states both facts.
- Q5 needed a third source (RHCA visiting New Zealand page) because neither original page mentioned New Zealand in its text.


- baseline index: 148chunks x 384 dims. Cross-lingual retrieval works (VI question - EN medicare page). Top-5 tends to come from one page, which is a risk for multi-source questions.

Baseline (fixed-size 500/100 chunks, e5-small, 19 pages): recall@5 = 0.88 (23/26). EN 0.85, VI 0.92 (1-question difference, not significant). Partial questions weakest (1/3).

Q23 analysis: the English version of the question retrieves the break-lease page at #2; the Vietnamese version misses it entirely → cross-lingual weakness in e5-small for this phrasing. Both rank a JobSeeker page #1, likely matching "pay" to "payment" rather than the lease topic.

With 69 pages (50 distractors), recall@5 = 0.81 (EN 0.92, VI 0.69). 4 of 5 misses are VI renting questions: the model finds the right area (RTA renting) but the wrong page. Long pages (20+ chunks) show up for unrelated queries. I checked and it isn't boilerplate; more chunks just means more chances to score high.

Twin test: English versions of the 4 missed VI renting questions all hit (4/4 pairs VI miss, EN hit). Confirms a cross-lingual weakness in e5-small on this domain. Overall recall@5 0.83 (EN 0.94, VI 0.69) with 29 questions.

Cost: bge-m3 indexes 660 chunks in 257.5s vs 21.6s for e5-small (~12× slower). Acceptable because indexing happens offline, once per page update. Chose bge-m3 as the default: +0.23 VI recall, EN unchanged.

Found a bug: leftover lines forced e5's "query:/passage:" prefixes onto bge-m3. Clean rerun with no prefixes gives the same result (0.93, VI 0.92), so the finding holds.
