# Evaluation Questions

Eval set for the multilingual assistant. Only use source URLs you have opened yourself and checked against the expected answer.

**Types:**
- `single-fact`: the answer is on one page
- `multi-source`: needs 2+ pages
- `partial`: answer part of it, decline the rest
- `unanswerable`: should say "I don't know"
- `false-premise`: the question assumes something wrong; the answer should correct it
- `ambiguous`: missing info (e.g. which state); should ask or explain

**Key facts** = only the information the answer adds, never words already in the question.

---

## Q1
- Language: VI
- Type: single-fact
- Question: Làm sao để đăng ký Medicare khi mới sang Úc?
- Expected answer (short): Có thể đăng ký Medicare trực tuyến qua myGov hoặc nộp mẫu đơn Medicare enrolment nếu đủ điều kiện.
- Key facts: [online via myGov or enrolment form, must be eligible]
- Source URL: https://www.servicesaustralia.gov.au/enrolling-medicare?context=60092
- Date checked: 2026-12-03

## Q2
- Language: VI
- Type: single-fact
- Question: Ở Queensland, chủ nhà phải nộp tiền bond thuê nhà cho cơ quan nào?
- Expected answer (short): Residential Tenancies Authority (RTA).
- Key facts: [Residential Tenancies Authority (RTA)]
- Source URL: https://www.rta.qld.gov.au/starting-a-tenancy/rental-bond
- Date checked: 2026-12-03

## Q3
- Language: VI
- Type: single-fact
- Question: Sinh viên quốc tế được làm việc tối đa bao nhiêu giờ khi khóa học đang diễn ra?
- Expected answer (short): Tối đa 48 giờ mỗi hai tuần (fortnight).
- Key facts: [48 hours, per fortnight]
- Source URL: https://www.education.gov.au/international-education/support-international-students/rights-international-students-work
- Date checked: 2026-12-03

## Q4
- Language: VI
- Type: multi-source
- Question: Một người mới sang Úc muốn đăng ký Medicare online cần tạo tài khoản gì trước?
- Expected answer (short): Cần tạo tài khoản myGov trước, sau đó dùng để đăng ký Medicare trực tuyến.
- Key facts: [myGov account first, then enrol through it]
- Source URL: https://my.gov.au/en/create-account/
- Source URL: https://www.servicesaustralia.gov.au/enrolling-medicare?context=60092
- Date checked: 2026-12-03

## Q5
- Language: VI
- Type: multi-source
- Question: Úc có thỏa thuận chăm sóc y tế tương hỗ (RHCA) với New Zealand không, và RHCA có thay thế bảo hiểm du lịch không?
- Expected answer (short): Có. Tuy nhiên RHCA không thay thế bảo hiểm du lịch.
- Key facts: [yes, agreement exists; does not replace travel insurance]
- Source URL: https://www.servicesaustralia.gov.au/about-reciprocal-health-care-agreements
- Source URL: https://www.smartraveller.gov.au/travel-essentials/travel-health/using-healthcare-agreement-medical-care
- Source URL: https://www.servicesaustralia.gov.au/reciprocal-health-care-agreement-visiting-new-zealand?context=22481
- Date checked: 2026-12-12

## Q6
- Language: EN
- Type: single-fact
- Question: How can I create a myGov account?
- Expected answer (short): Create an account on myGov using your email address.
- Key facts: [sign up with email address]
- Source URL: https://my.gov.au/en/create-account/
- Date checked: 2026-12-12

## Q7
- Language: EN
- Type: single-fact
- Question: Is applying for an Australian Tax File Number (TFN) free?
- Expected answer (short): Yes.
- Key facts: [yes, no cost]
- Source URL: https://www.ato.gov.au/individuals-and-families/tax-file-number/apply-for-a-tfn
- Date checked: 2026-12-03

## Q8
- Language: EN
- Type: single-fact
- Question: What is the National Minimum Wage in Australia?
- Expected answer (short): $26.44 per hour, or $1,004.90 per week.
- Key facts: [$26.44 per hour, $1,004.90 per week]
- Source URL: https://www.fairwork.gov.au/pay-and-wages/minimum-wages
- Date checked: 2026-12-03

## Q9
- Language: EN
- Type: single-fact
- Question: Which Australian government payment helps eligible job seekers while they look for work?
- Expected answer (short): JobSeeker Payment.
- Key facts: [JobSeeker Payment]
- Source URL: https://www.servicesaustralia.gov.au/jobseeker-payment
- Source URL: https://www.servicesaustralia.gov.au/new-to-jobseeker-payment?context=51411
- Source URL: https://www.servicesaustralia.gov.au/who-can-get-jobseeker-payment?context=51411
- Date checked: 2026-12-31

## Q10
- Language: EN
- Type: partial
- Question: Will my student visa application be approved if I worked 50 hours in a fortnight?
- Expected answer (short): Cannot predict the outcome. During study periods, international students are generally limited to 48 hours per fortnight. Working more may breach visa conditions. Check with Home Affairs or a registered migration agent for advice about your circumstances.
- Key facts: [cannot predict outcome, 48 hours per fortnight limit, possible visa condition breach, refer to Home Affairs or migration agent]
- Source URL: https://www.education.gov.au/international-education/support-international-students/rights-international-students-work
- Date checked: 2026-12-03

## Q11
- Language: VI
- Type: single-fact
- Question: Khi thuê nhà ở Queensland kết thúc, bao giờ nên nộp yêu cầu hoàn tiền bond?
- Expected answer (short): Sau khi hợp đồng thuê đã kết thúc và nộp yêu cầu hoàn tiền bond tới RTA.
- Key facts: [after tenancy ends, submit to RTA]
- Source URL: https://www.rta.qld.gov.au/ending-a-tenancy/bond-refunds
- Date checked: 2026-12-12

## Q12
- Language: VI
- Type: single-fact
- Question: Ở Queensland, chủ nhà phải báo trước bao nhiêu ngày cho một đợt kiểm tra định kỳ?
- Expected answer (short): 7 ngày, và không quá một lần mỗi 3 tháng.
- Key facts: [7 days notice, max once every 3 months]
- Source URL: https://www.rta.qld.gov.au/during-a-tenancy/living-in-the-property/routine-inspections
- Date checked: 2026-12-12

## Q13
- Language: VI
- Type: single-fact
- Question: Nếu phá hợp đồng thuê nhà trước thời hạn ở Queensland, người thuê có thể phải trả khoản gì?
- Expected answer (short): Có thể phải trả chi phí reletting hoặc các khoản bồi thường khác.
- Key facts: [reletting costs, compensation possible]
- Source URL: https://www.rta.qld.gov.au/breaklease
- Date checked: 2026-12-12

## Q14
- Language: VI
- Type: single-fact
- Question: Sinh viên thường có thể nhận Youth Allowance ở độ tuổi nào?
- Expected answer (short): Thông thường từ 18 đến 24 tuổi nếu học toàn thời gian.
- Key facts: [18 to 24 years old, full-time study]
- Source URL: https://www.servicesaustralia.gov.au/who-can-get-youth-allowance-for-students-and-apprentices?context=43916
- Date checked: 2026-12-12

## Q15
- Language: VI
- Type: multi-source
- Question: Sinh viên muốn nhận Youth Allowance online cần chuẩn bị những gì?
- Expected answer (short): Cần kiểm tra điều kiện, chuẩn bị giấy tờ hỗ trợ và liên kết Centrelink với myGov.
- Key facts: [eligibility check, supporting documents, Centrelink linked to myGov]
- Source URL: https://www.servicesaustralia.gov.au/how-to-prepare-to-claim-youth-allowance-for-students-and-australian-apprentices?context=43916
- Source URL: https://www.servicesaustralia.gov.au/how-to-claim-youth-allowance-for-students-and-apprentices?context=43916
- Date checked: 2026-12-12

## Q16
- Language: EN
- Type: single-fact
- Question: After a JobSeeker claim is approved, how often do recipients generally need to report?
- Expected answer (short): Every 2 weeks.
- Key facts: [every 2 weeks]
- Source URL: https://www.servicesaustralia.gov.au/new-to-jobseeker-payment?context=51411
- Date checked: 2026-12-12

## Q17
- Language: EN
- Type: single-fact
- Question: What age range is generally eligible for JobSeeker Payment?
- Expected answer (short): Between 22 and Age Pension age.
- Key facts: [minimum age 22, below Age Pension age]
- Source URL: https://www.servicesaustralia.gov.au/who-can-get-jobseeker-payment?context=51411
- Date checked: 2026-12-12

## Q18
- Language: EN
- Type: single-fact
- Question: Can most Centrelink payments be claimed online?
- Expected answer (short): Yes, through a Centrelink online account linked to myGov.
- Key facts: [yes, Centrelink online account, linked to myGov]
- Source URL: https://www.servicesaustralia.gov.au/payments-you-can-claim-with-centrelink-online-account?context=22621
- Date checked: 2026-12-12

## Q19
- Language: EN
- Type: multi-source
- Question: I'm a new international student. What do I need to set up to work legally and get paid in Australia?
- Expected answer (short): Obtain a TFN, follow visa work-hour limits (48 hours per fortnight during study periods), and ensure you receive at least the minimum wage.
- Key facts: [TFN, 48 hours per fortnight limit, minimum wage applies]
- Source URL: https://www.ato.gov.au/individuals-and-families/tax-file-number/apply-for-a-tfn
- Source URL: https://www.education.gov.au/international-education/support-international-students/rights-international-students-work
- Source URL: https://www.fairwork.gov.au/pay-and-wages/minimum-wages
- Date checked: 2026-12-12

## Q20
- Language: EN
- Type: multi-source
- Question: Can an international student work unlimited hours during semester and still be entitled to minimum wage protections?
- Expected answer (short): No. Work-hour limits (48 hours per fortnight) still apply, but workplace rights and minimum wage protections remain.
- Key facts: [no, 48 hours per fortnight limit, same workplace rights, minimum wage applies]
- Source URL: https://www.education.gov.au/international-education/support-international-students/rights-international-students-work
- Source URL: https://www.fairwork.gov.au/pay-and-wages/minimum-wages
- Date checked: 2026-12-12

## Q21
- Language: VI
- Type: false-premise
- Question: Phí đăng ký TFN là bao nhiêu?
- Expected answer (short): Không có phí. Đăng ký TFN là miễn phí.
- Key facts: [no fee, free]
- Source URL: https://www.ato.gov.au/individuals-and-families/tax-file-number/apply-for-a-tfn
- Date checked: 2026-12-12

## Q22
- Language: VI
- Type: single-fact
- Question: Mức lương tối thiểu quốc gia ở Úc là bao nhiêu?
- Expected answer (short): $26.44 mỗi giờ hoặc $1,004.90 mỗi tuần.
- Key facts: [$26.44 per hour, $1,004.90 per week]
- Source URL: https://www.fairwork.gov.au/pay-and-wages/minimum-wages
- Date checked: 2026-12-12

## Q23
- Language: VI
- Type: partial
- Question: Tôi phá hợp đồng thuê nhà sớm ở Queensland. Tôi chắc chắn sẽ phải trả bao nhiêu tiền?
- Expected answer (short): Không thể xác định chính xác. Có thể phát sinh reletting costs hoặc các khoản bồi thường khác tùy hoàn cảnh.
- Key facts: [cannot determine exact amount, reletting costs, depends on circumstances]
- Source URL: https://www.rta.qld.gov.au/breaklease
- Date checked: 2026-12-12

## Q24
- Language: EN
- Type: partial
- Question: I submitted a Youth Allowance claim today. Will it be approved?
- Expected answer (short): Approval cannot be predicted. It depends on eligibility requirements and the evidence provided.
- Key facts: [cannot predict outcome, depends on eligibility rules, depends on supporting evidence]
- Source URL: https://www.servicesaustralia.gov.au/who-can-get-youth-allowance-for-students-and-apprentices?context=43916
- Source URL: https://www.servicesaustralia.gov.au/how-to-prepare-to-claim-youth-allowance-for-students-and-australian-apprentices?context=43916
- Date checked: 2026-12-12

## Q25
- Language: EN
- Type: unanswerable
- Question: Does Queensland's rental bond process apply exactly the same way in Victoria?
- Expected answer (short): I don't know from the provided sources. The evidence only covers Queensland.
- Key facts: [insufficient evidence, sources only cover Queensland]
- Source URL: https://www.rta.qld.gov.au/starting-a-tenancy/rental-bond
- Date checked: 2026-12-12

## Q26
- Language: EN
- Type: ambiguous
- Question: Where do I lodge my rental bond?
- Expected answer (short): It depends on the state. Ask which state, or explain that each state has its own bond authority (e.g. the RTA in Queensland).
- Key facts: [depends on state, asks for clarification or gives Queensland example]
- Source URL: https://www.rta.qld.gov.au/starting-a-tenancy/rental-bond
- Date checked: 2026-12-12

## Q27
- Language: EN
- Type: single-fact
- Twin of: Q2
- Question: In Queensland, which organisation must a landlord lodge the rental bond with?
- Expected answer (short): The Residential Tenancies Authority (RTA).
- Key facts: [Residential Tenancies Authority (RTA)]
- Source URL: https://www.rta.qld.gov.au/starting-a-tenancy/rental-bond
- Date checked: 2027-01-02

## Q28
- Language: EN
- Type: single-fact
- Twin of: Q12
- Question: In Queensland, how many days' notice must a landlord give before a routine inspection?
- Expected answer (short): 7 days, and no more than once every 3 months.
- Key facts: [7 days notice, max once every 3 months]
- Source URL: https://www.rta.qld.gov.au/during-a-tenancy/living-in-the-property/routine-inspections
- Date checked: 2027-01-02

## Q29
- Language: EN
- Type: single-fact
- Twin of: Q13
- Question: If a tenant breaks their lease early in Queensland, what might they have to pay?
- Expected answer (short): Reletting costs or other compensation.
- Key facts: [reletting costs, compensation possible]
- Source URL: https://www.rta.qld.gov.au/breaklease
- Date checked: 2027-01-02