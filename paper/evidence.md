# Evidence ledger

*Checked 2026-12-05 by two AI research agents working from the design note's references. No person has reviewed these checks. Verdicts rest only on the pages that were read. Where the design note was wrong it has been corrected in place, and the correction is listed here.*

Access states: **full** = whole page read; **excerpt** = paywall excerpt only; **abstract** = abstract or metadata only; **shell** = page structure loaded, content not rendered.

## Source ledger

| Source | Identity | Access | Claim in the paper | Verdict | Correction made |
|---|---|---|---|---|---|
| Challenger Nov 2026 | "Challenger Report: November 2026 Job Cut Plans Rise 71%", Challenger, Gray & Christmas, Dec 3, 2026 | full | AI is #2 reason for 2026 cuts; insurance monthly record; Allstate and P&G tied to AI | Partly supported | AI: 142,393 cuts YTD (~21%), #2 behind market conditions. Insurance record 5,711 supported. Allstate and P&G are only "reportedly" tied to automation and AI; Challenger does not code them itself. P&G plan = 20–30% product-supply cut by 2030. |
| Bloomberg Law | Atkinson, "AI-Related Layoffs Test New York's Ability to Track Job Losses", Mar 10, 2026 | excerpt | NY disclosure; Amazon and Goldman Sachs filed without attributing to AI | Partly supported | Source for the Amazon/Goldman names. It does not say "checkbox" or give the start date. |
| National Law Review | Quackenboss, "New York WARN Act: No AI-Related Layoffs Reported in First Year…", May 18, 2026 | full | >160 filers, none attributed to AI; disclosure added 2025 | Supported | Disclosure added March 2025. This article does not name Amazon or Goldman. |
| Canaries paper | Brynjolfsson, Chandar & Chen, "Canaries in the Coal Mine? Six Facts…", rev. Aug 12, 2026 | full (landing page) | 22–25-year-olds in exposed occupations 19% below counterfactual; descriptive | Supported | "AI-exposed", not "highly"; "substitutes vs. complements", not "automates vs. augments". ADP data through June 2026. The PDF itself was not opened. |
| Canaries dashboard | Stanford Digital Economy Lab & ADP Research, updated Oct 21, 2026 | full | Public, monthly, by exposure and age | Supported | Uses Eloundou et al. and AEI exposure. |
| Revelio scapegoat | Lawrence, "Is AI Just a Scapegoat For Layoffs?", Revelio Labs, Aug 25, 2026, updated Nov 12 | full | About half of AI-citing firms show a real AI shift | Partly supported | The article says both "nearly half" and "more than half"; cohort size not stated. Also uses AI share six months after. AI headcount grew *less* at layoff firms (~11% vs ~13%). |
| WRDS Revelio page | WRDS data-vendor page, Revelio Labs | full | Revelio WARN Layoffs, Individual, Workforce Dynamics exist on WRDS | Mostly supported | Product names: `revelio_layoffs`, Revelio Individual (`revelio_individual`), Workforce Dynamics – Geographic (`revelio_workforce_dynamics`). Listing ≠ Northeastern entitlement. |
| AEI March 2026 | Massenkoff et al., "Anthropic Economic Index report: Learning curves", Mar 24, 2026 | full | Automation/augmentation per task; usage skews to coding and higher education | Partly supported | Split reported at platform level only. Skews supported. |
| AEI January 2026 | Appel et al., "Anthropic Economic Index report: Economic primitives", Jan 15, 2026 | full | Data entry keyers: Claude proficient across much of the job | Supported | Per-task split is in the released dataset (`Anthropic/EconomicIndex` on Hugging Face), not in the report text. |
| Microsoft | Tomlinson, Jaffe, Wang, Counts & Suri, "Working with AI: Measuring the Applicability of Generative AI to Occupations", NeurIPS 2026 | abstract | Occupation applicability from Bing Copilot; user goals vs. AI actions | Supported | Title updated. Cite the version used. |
| Layoffs.fyi AI tracker | Roger Lee, Layoffs.fyi | shell | Tracker with source links | Partly supported | Exists with a Source column; rows did not render, so links and coverage are unchecked. |
| Everything-PR | Doglu, "Layoff Statements Study: 100 Statements, 50 Announcements", Oct 25, 2026 | full | 16 of 50 mention AI, 5 link to staffing, 2 deny | Supported | The 5 link AI to "strategy, skills, role sizing or staffing". One coder; 47 of 50 tech or gaming. |
| Yale Budget Lab via Fortune | Rogelberg, *Fortune*, Feb 2, 2026 | full | No change in unemployment duration; AI as cover for rates, tariffs, uncertainty | Partly supported | "AI-washing" is Fortune's word. Cover reasons named: immigration, tariffs, policy uncertainty. Rates named as a cause, not a cover. The Yale report itself was not read. |
| NBER Firm Data on AI | Yotzov, Barrero, Bloom et al., NBER w34836, Feb 2026, rev. Oct 2026 | abstract | ~9,000 executives, essentially no net employment effect over 3 years | Supported (from abstract) | The design note cited it through CFO Brew, which actually cites a **different** paper: Baslandze et al., NBER w34984 (~750 executives, <0.4% expected 2026 job decline). Both now cited directly. |
| Pittsburgh study | Tech Xplore article by Mark Ma, Aug 12, 2026; paper: Ding, Ma, Wu & Yang, "Tracking Artificial Intelligence Sentiment in the U.S. Labor Market", SSRN 6652799 | article full; paper metadata only | Near-zero average returns after AI-linked layoffs; worker sentiment falls | Supported at article level | Lead author is Ding. Whether the return result is in the SSRN paper is unverified. |
| AI Layoff Trap | Hemenway Falk & Tsoukalas, SSRN 6448898; arXiv 2603.20617 v4, Nov 21, 2026 | abstract | Theory: competition drives over-automation | Supported | Cite v4. |

## Gap search

Question: has anyone linked firms' stated AI layoff reasons to the occupations of the workers who left? A first search on 2026-12-05 found no such study. SSRN refuses automated fetches, so a manual SSRN search is still needed. The closest work:

| Work | What it does | How it differs |
|---|---|---|
| Lawrence (Revelio Labs, 2026), "Is AI Just a Scapegoat For Layoffs?" | AI vs. non-AI headcount at AI-citing firms vs. peers | Blog analysis by the data vendor; cohort size not given; two role groups, not departures by occupation |
| AI Layoffs (Zenodo, Oct 2026), register of 243 events. https://doi.org/10.5281/zenodo.23148082 | Codes who made the AI link; coarse job family from press | Job family from press, not worker data; AI-written, not peer reviewed. A possible event source to cross-check our coding. |
| Hosseini & Lichtinger (2025; rev. 2026), "Generative AI as Seniority-Biased Technological Change" | Résumé data, ~62M workers; AI adopters cut junior employment | Adoption from postings, not announcements; seniority, not occupation |
| Brynjolfsson, Chandar & Chen (rev. 2026), Canaries | Payroll employment by occupation exposure and age | No link to firm announcements |
| Hartley, Jolevski, Melo & Moore (2026), "Job Loss Fears in the First Years of Generative AI" (SIEPR) | Occupation-level layoffs show no significant response to AI diffusion; fear rises | No firm announcements. Read from snippets only. |

A blog post says California WARN notices list job titles and counts but no cause (unverified). If true, California is the first state to check for the fallback.

## Not yet checked

- The Canaries PDF and the Yale Budget Lab report themselves (only landing pages and press read).
- Full texts of NBER w34836 and w34984, the SSRN papers, and Hartley et al.
- Felten–Raj–Seamans, Eloundou et al., Eisfeldt et al., Babina et al. (cited in the design note, not checked).
- Whether Northeastern's WRDS subscription includes `revelio_individual`.
- Layoffs.fyi row-level source links.
