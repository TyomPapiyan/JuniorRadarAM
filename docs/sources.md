# Job sources research

Research date: **2026-12-06**. All numbers below come from one request per source made on that
date with User-Agent `JuniorRadarAM (+https://github.com/TyomPapiyan/JuniorRadarAM)`.
Anything not fetched is marked "not checked".

Method:
- robots.txt was read before every request. A 4xx on robots.txt is treated as "no restrictions"
  (RFC 9309); an explicit `Disallow` was respected and the source was not called.
- "In Armenia" = location fields mention Armenia / Yerevan / Gyumri / Vanadzor (including
  multi-location remote roles that list Yerevan).
- "Junior-titled" = title matches `intern|internship|junior|trainee|entry|graduate`; the number in
  brackets is how many of them are in Armenia. Title-only, so it undercounts real entry-level roles.
- Not visited: linkedin.com, indeed, glassdoor, wellfound, staff.am, job.am. Search engines were
  used to find careers pages and ATS boards.

## 1. Companies with an office in Yerevan

| Company | Careers URL | ATS | Public API endpoint | Total | In Armenia | Junior-titled | Notes |
|---|---|---|---|---|---|---|---|
| Picsart | https://picsart.com/careers | Greenhouse (`picsart`) | `boards-api.greenhouse.io/v1/boards/picsart/jobs` | 1 | 1 | 0 (0) | Careers page is JS-rendered; third-party boards show more Picsart roles, so most jobs are likely not on this board (not checked). |
| PandaDoc | https://www.pandadoc.com/careers/ | Greenhouse (`pandadoc`) | `boards-api.greenhouse.io/v1/boards/pandadoc/jobs` | 11 | 0 | 1 (0) | Careers page returned 429. |
| JetBrains | https://www.jetbrains.com/careers/jobs/ | Greenhouse (`jetbrains`) | `boards-api.greenhouse.io/v1/boards/jetbrains/jobs` | 3 | 0 | 0 (0) | Own site renders jobs with JS; the board has only 3, main list likely elsewhere (not checked). |
| XTX Markets | https://www.xtxmarkets.com/careers/ | Greenhouse (`xtxmarketstechnologies`) | `boards-api.greenhouse.io/v1/boards/xtxmarketstechnologies/jobs` | 7 | 0 | 0 (0) | Careers page disallowed by robots.txt for our UA; Yerevan roles seen in search are closed. |
| WorldQuant | https://job-boards.greenhouse.io/worldquant | Greenhouse (`worldquant`) | `boards-api.greenhouse.io/v1/boards/worldquant/jobs` | 81 | 5 | 5 (0) | Quant research; Yerevan roles are senior. |
| SADA GDC | https://job-boards.greenhouse.io/sadagdc | Greenhouse (`sadagdc`) | `boards-api.greenhouse.io/v1/boards/sadagdc/jobs` | 0 | 0 | 0 (0) | Board is empty. |
| Lineate | https://www.lineate.com/careers | Greenhouse (`lineate`) | `boards-api.greenhouse.io/v1/boards/lineate/jobs` | 5 | 3 | 0 (0) | |
| Provectus | https://provectus.com/careers/ | Lever (`provectus`) | `api.lever.co/v0/postings/provectus?mode=json` | 49 | 7 | 0 (0) | Remote roles listing Yerevan among several countries. A "Junior AI/ML Engineer" seen in search is no longer listed. |
| Planner5D | https://jobs.lever.co/planner5d | Lever (`planner5d`) | `api.lever.co/v0/postings/planner5d?mode=json` | 6 | 3 | 0 (0) | Remote contractor roles. |
| SuperAnnotate | https://www.superannotate.com/careers | Lever (`superannotate`) | `api.lever.co/v0/postings/superannotate?mode=json` | 3 | 0 | 0 (0) | Old SmartRecruiters postings also appear in search. |
| Teza Technologies | https://www.teza.com/careers | Ashby (`teza-technologies`) | `api.ashbyhq.com/posting-api/job-board/teza-technologies` | 9 | 6 | 1 (1) | 2027 Quantitative Research Internship in Yerevan. Careers page disallowed by robots.txt. |
| Alan | https://jobs.ashbyhq.com/alan | Ashby (`alan`) | `api.ashbyhq.com/posting-api/job-board/alan` | 143 | 2 | 11 (0) | Just opened a Yerevan office; Armenian roles are on-site. |
| npv labs | https://jobs.ashbyhq.com/npv | Ashby (`npv`) | `api.ashbyhq.com/posting-api/job-board/npv` | 18 | 1 | 0 (0) | HFT/quant hiring for trading firms. |
| Sperasoft | https://sperasoft.com/careers/ | Workable (`sperasoft`) | `www.workable.com/api/accounts/sperasoft?details=true` | 48 | 12 | 3 (2) | Junior Build and Release Engineer; Junior Functional Tester. Careers page disallowed by robots.txt. |
| Joomag | https://apply.workable.com/joomag/ | Workable (`joomag`) | `www.workable.com/api/accounts/joomag?details=true` | 0 | 0 | 0 (0) | joomag.com/careers returned 404. |
| CloudLinux | https://cloudlinux.com/careers | Workable (`cloudlinux-1`) | `www.workable.com/api/accounts/cloudlinux-1?details=true` | 25 | 3 | 5 (1) | Graduate Engineer (remote work), open to Armenia. |
| Emerging Travel Group | https://apply.workable.com/emerging-travel-group/ | Workable (`emerging-travel-group`) | `www.workable.com/api/accounts/emerging-travel-group?details=true` | 42 | 5 | 0 (0) | |
| Krisp | https://krisp.ai/careers/ | SmartRecruiters (`Krisp1`) | `api.smartrecruiters.com/v1/companies/Krisp1/postings` | not checked | not checked | not checked | robots.txt of api.smartrecruiters.com is `Disallow: /` for all except LinkedInBot. Search: SR board shows no openings. |
| TeamViewer | https://www.teamviewer.com/en/company/careers/ | SmartRecruiters (`TeamViewer1`) | `api.smartrecruiters.com/v1/companies/TeamViewer1/postings` | not checked | not checked | not checked | Same robots.txt block. Search shows an IT Operations intern role in Yerevan. |
| SFL | https://careers.smartrecruiters.com/SFL | SmartRecruiters (`SFL`) | `api.smartrecruiters.com/v1/companies/SFL/postings` | not checked | not checked | not checked | Same robots.txt block. sflpro.com did not resolve. |
| EGS | https://careers.smartrecruiters.com/EGS3 | SmartRecruiters (`EGS3`) | `api.smartrecruiters.com/v1/companies/EGS3/postings` | not checked | not checked | not checked | Same robots.txt block. |
| InConcept Labs | https://careers.smartrecruiters.com/InConceptLabs | SmartRecruiters (`InConceptLabs`) | `api.smartrecruiters.com/v1/companies/InConceptLabs/postings` | not checked | not checked | not checked | Same robots.txt block. |
| Syrve | https://syrve.recruitee.com | Recruitee (`syrve`) | `syrve.recruitee.com/api/offers/` | 3 | 1 | 0 (0) | |
| CodeSignal | https://codesignal.com/careers/ | Gem (`codesignal`) | `api.gem.com/job_board/v0/codesignal/job_posts/` | 1 | 0 | 0 (0) | Yerevan roles appear on local job boards instead. |
| ServiceTitan | https://www.servicetitan.com/careers | Workday (`servicetitan.wd1.myworkdayjobs.com`) | none documented | not checked | not checked | not checked | |
| NVIDIA | https://www.nvidia.com/en-us/about-nvidia/careers/ | Workday (`nvidia.wd5.myworkdayjobs.com`, from search results) | none documented | not checked | not checked | not checked | Search shows several 2027 internships in Yerevan. |
| Synopsys | https://careers.synopsys.com/Armenia | Own site (Radancy + Avature) | none | not checked | not checked | not checked | Search shows Yerevan internships. |
| Adobe | https://careers.adobe.com/us/en | Own site (Phenom) | none | not checked | not checked | not checked | |
| Sololearn | https://www.sololearn.com/en/careers | BambooHR (`sololearn`, from search results) | none documented | not checked | not checked | not checked | |
| Webb Fontaine | https://webbfontaine.com/about-us/careers | Teamtailor (`webbfontainegroup`) | API needs a key | not checked | not checked | not checked | |
| EveryMatrix | https://everymatrix.teamtailor.com | Teamtailor (`everymatrix`) | API needs a key | not checked | not checked | not checked | |
| Grid Dynamics | https://www.griddynamics.com/careers/discover-openings | Own site | none | not checked | not checked | not checked | Search shows Data Science and DevOps intern roles in Yerevan. |
| EPAM | https://www.epam.com/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| DISQO | https://www.disqo.com/careers/ | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Podcastle | https://podcastle.ai/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt; jobs seen on local boards. |
| 10Web | https://10web.io/careers/ | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Renderforest | https://www.renderforest.com/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| EasyDMARC | https://easydmarc.com/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Digitain | https://www.digitain.com/career | Own site | none | not checked | not checked | not checked | Careers page returned 429. |
| SoftConstruct | https://www.softconstruct.com/careers/ | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| BetConstruct | https://www.betconstruct.com/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Hexact | https://hexact.io/careers | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Plat.AI | https://plat.ai/careers/ | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Volo | https://volo.global/careers/ | unknown | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Instigate Mobile | https://instigatemobile.com/careers/ | unknown | none | not checked | not checked | not checked | Careers page returned 404. |
| Cognaize | https://www.cognaize.com/careers | unknown | none | not checked | not checked | not checked | Careers page returned 404. |
| Yandex | https://yandex.com/jobs/ | Own site | none | not checked | not checked | not checked | Careers page disallowed by robots.txt. |
| Siemens EDA | https://jobs.siemens.com/careers | Own site | none | not checked | not checked | not checked | TLS certificate check failed from our client. |
| Andersen | https://people-andersenlab.com/ | Own site | none | not checked | not checked | not checked | No ATS links found on the page. |

Checked APIs total: 49 jobs in Armenia (Workable 20, Lever 10, Ashby 9, Greenhouse 9,
Recruitee 1), of them 4 junior-titled (Sperasoft 2, CloudLinux 1, Teza 1).

robots.txt of the ATS API hosts (2026-12-06):
- `boards-api.greenhouse.io`: only `/embed/` disallowed.
- `api.lever.co`: `Allow: /`, `Crawl-delay: 1`.
- `api.ashbyhq.com`: robots.txt returns 401 (no restrictions per RFC 9309). The Posting API is
  documented as public.
- `www.workable.com` / `apply.workable.com`: `/api/` allowed; `ai-train=no`. The endpoint
  `www.workable.com/api/accounts/{subdomain}` is documented in Workable's help center.
- `api.smartrecruiters.com`: `Disallow: /` for everyone except LinkedInBot. **Do not use.**
- `*.recruitee.com`: only `/v/` disallowed.
- `api.gem.com`: robots.txt returns 403 (no restrictions per RFC 9309). The Job Board API is
  documented as public.

## 2. Remote job aggregators

| Aggregator | API | Terms summary | Country/level filters | Entry-level open to Armenia today | Notes |
|---|---|---|---|---|---|
| Himalayas | `himalayas.app/jobs/api/search` (also `/jobs/api` browse). robots.txt allows. | May show jobs on sites and apps you operate without asking. Must name Himalayas as the source with a visible link. Apply button must use `applicationLink` unchanged (no direct employer/ATS link). Do not pass jobs to other job boards, aggregators, Google Jobs or LinkedIn. Remove expired jobs. 60 req/min and 10,000/day with a key, lower without. | `country` (includes worldwide roles open to that country), `seniority=Entry-level`, `employment_type`, `q`. | 245 (`country=Armenia&seniority=Entry-level`, all job categories; IT share not checked) | Republishing to a Telegram channel is not mentioned explicitly: confirm by email before launch. Posts must link to Himalayas, not to the employer. |
| Remotive | `remotive.com/api/remote-jobs` | README: link back to the Remotive URL and mention Remotive as the source; max ~4 requests/day; jobs delayed 24h; do not submit to third-party job boards (Jooble, Google Jobs, LinkedIn); do not use jobs to collect signups/emails. | `category`, `search`, `company_name`, `limit`; no country or level filter (`candidate_required_location` field only). | not checked | robots.txt has `Disallow: /api/*`, so the API was not called. The README invites sharing jobs, robots.txt forbids it: ask Remotive before use. |
| Jobicy | `jobicy.com/api/jobs`. robots.txt allows `/api/`. | Use without asking. Credit Jobicy as the source with a clickable link; free-API apply links must point to the Jobicy job page. Storing and redistributing allowed; closed jobs must be removed. No spam networks or misleading job databases. 30 req/s per IP. | `geo` (regions incl. EMEA; Armenia not listed), `level` (`entry-level`, `junior`, ...), `industry`, `tag`. | 2 (`level=entry-level`: 18 jobs, 2 with geo Anywhere/EMEA; `level=junior` returned the same 18, so the filter may not work) | Small volume. |
| RemoteOK | `remoteok.com/api`. robots.txt allows; Content-Signal `ai-train=no, use=reference`. | Terms in the API response: link back (dofollow) to the Remote OK job URL and mention Remote OK as the source, or access is suspended. Logo only with written permission. | none (single feed). | 0 (99 jobs, 1 junior-titled, not worldwide) | |
| Arbeitnow | `arbeitnow.com/api/job-board-api`. robots.txt allows. | Free public API, "please do not abuse", linking back appreciated, ToS of arbeitnow.com apply; commercial use needs a paid agreement. | `visa_sponsorship`; `remote` is a field, not a filter. | 0 (page 1: 300 jobs, 19 remote, 0 junior remote) | Mostly Germany-based jobs. |

## 3. Summary

Top 5 sources by jobs for our channel (2026-12-06):
1. **Himalayas**: 245 entry-level jobs open to Armenia (all categories), with country and seniority
   filters on the server side.
2. **Workable** (Sperasoft, CloudLinux, Emerging Travel Group): 20 jobs in Armenia, 3 junior-titled.
3. **Lever** (Provectus, Planner5D): 10 jobs in Armenia, 0 junior-titled.
4. **Ashby** (Teza, Alan, npv labs): 9 jobs in Armenia, 1 internship.
5. **Greenhouse** (WorldQuant, Lineate, Picsart): 9 jobs in Armenia, 0 junior-titled.

Most Yerevan companies either publish on local job boards (no permission yet) or use systems
without a documented public API (Workday, own sites, Teamtailor, BambooHR). SmartRecruiters is
blocked by robots.txt.

Recommendation for step 5:
- **Himalayas adapter** first: largest volume and built-in Armenia + Entry-level filter. Before
  publishing, confirm with Himalayas that a Telegram channel counts as "a site or app you operate";
  posts must link to the Himalayas job page.
- **Workable adapter** second: documented public endpoint, allowed by robots.txt, and it already
  finds real junior roles in Yerevan (Sperasoft, CloudLinux).
