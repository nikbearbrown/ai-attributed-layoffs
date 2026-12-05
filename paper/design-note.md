# AI-Attributed Layoffs: Paper Design and Data Map

*The founding design note for this paper, written by Nik Bear Brown on 2026-12-05. It is kept as the source the [draft](draft.md) works from. Sources were checked on 2026-12-05; corrections are made in place and listed in the [evidence ledger](evidence.md). Where this note and the draft disagree, the draft records why.*

## 1. The core problem

A layoff "linked to AI" means the company mentioned AI. Every major tracker (Challenger, Gray & Christmas; Layoffs.fyi; Intellizence; news running lists) records the employer's stated reason. Nobody verifies it, and the employer has an incentive to say it.

Announcements also almost never say which occupations were cut. Challenger publishes reason-coded counts with no roles. The federal WARN Act requires no reason at all. New York added an AI/automation disclosure to its WARN filing system in March 2025, and in the first year more than 160 companies filed and none attributed their layoffs to AI or automation, Amazon and Goldman Sachs included. That was a year when AI was among the most-cited reasons in press announcements.

So the question "which jobs have a reasonable association with an AI-attributed layoff" can't be answered from the announcements. It has to be inferred by linking each announcement to the people who actually left the firm.

**Reframed central question:** Does a firm's stated AI attribution predict the occupational makeup of the workers who leave?

The gap between press-release AI (cheap to say, often rewarded) and WARN AI (legally binding, with penalties) is evidence in itself. It sets up a disclosure-venue gradient (Section 2, RQ3).

## 2. Research questions

1. **RQ1, attribution validity.** In layoffs a firm attributes to AI, are departures concentrated in occupations with high AI *automation* exposure, compared with matched layoffs attributed to something else?
2. **RQ2, mechanism.** Which of the five explanations in Section 3 best fits each event, and in what proportions?
3. **RQ3, disclosure gradient.** Does the AI attribution survive as you move from press release, to earnings call, to 10-K risk factors or an 8-K Item 2.05 filing, to a WARN notice?
4. **RQ4, reshaping.** In the occupations that survive, how do posted duties and seniority requirements change? This is the hiring side of the story, which layoff counts miss entirely.

## 3. The competing explanations and how each would show up in the data

| Explanation | What it means | Who leaves, by occupation | Firm financials | Hiring afterward | Headcount before the cut |
| --- | --- | --- | --- | --- | --- |
| Substitution | AI does the tasks | Skewed toward high-automation-exposure occupations, junior-heavy | Output or revenue per employee rises | The cut job titles are not re-posted | Any |
| Capex reallocation | Payroll is cut to fund AI spending | Broad, not skewed by exposure | Capital spending jumps in the same window | AI and infrastructure roles posted | Any |
| Anticipatory | Cutting for AI not yet deployed | Mixed | Weak signs of AI adoption | Re-posting or rehiring later | Any |
| Overhiring correction | Unwinding past growth | Skewed toward recent hires (short tenure) | Nothing distinctive | Flat | Large growth over the prior two years, or 2019–22 |
| Narrative cover | AI as a label for an ordinary cut | Looks the same as non-AI layoffs | Financial distress, falling margins | Nothing distinctive | Shrinking |

These explanations combine. Block shows it: past overhiring created slack, AI supplied the reason to cut deeply, and the market rewarded the framing. Estimate how much of each is present rather than forcing one label per event.

## 4. Prior evidence on which occupations

Treat these as priors to test, not findings.

- **Early-career software developers and customer service reps.** In the Canaries paper (ADP payroll data through June 2026), employment of workers aged 22–25 in AI-exposed occupations stands 19% below where it would be had it kept pace with less-exposed peers. The declines concentrate where AI substitutes for workers; where it complements them, employment is flat or rising. The authors call these descriptive indicators, not causal estimates.
- **Data entry keyers.** The Anthropic Economic Index (January 15, 2026 report) found Claude proficient across large parts of this job.
- **Insurance operations.** Insurers set a monthly record for announced cuts in November 2026 (5,711). Challenger reports that Allstate's announcement is "reportedly" tied to automation and AI; the link is from press reports, not Challenger's own coding.
- **Supply chain and product supply.** Procter & Gamble's November plan cuts product-supply staff 20–30% by 2030 and is reportedly tied to automation, not necessarily generative AI. Challenger's "AI" category may absorb classic automation and robotics, so code generative AI separately from other automation.
- **The null at the aggregate level.** In the NBER "Firm Data on AI" survey (w34836, revised October 2026) of nearly 9,000 executives in seven countries, respondents reported essentially no net effect on firm employment over the last three years. The Yale Budget Lab found no change in how long workers in high-exposure jobs stay unemployed.

Hypothesized occupations for the paper: software development (junior), customer support, data entry and back office, content and marketing operations, recruiting and HR operations, claims processing.

## 5. The Humanitarians AI dataset catalog, ranked for this paper

The catalog is in [hai-research/datasets](https://github.com/nikbearbrown/hai-research/blob/main/datasets/README.md).

### Core: the paper can't run without these

| Dataset | Role in this paper | Caveat |
| --- | --- | --- |
| Anthropic Economic Index | Exposure measure. Pull the automation vs. augmentation split per task from the released dataset (Hugging Face `Anthropic/EconomicIndex`), not only penetration; the reports give the split only at platform or major-group level. Canaries finds declines where AI substitutes rather than complements. | Claude usage skews toward coding and higher-education tasks, so pair it with the Microsoft scores. |
| O*NET 31.0 | Rolls tasks up to occupations. Bridges to Revelio role codes and to the SOC codes in LCA filings. | Different releases across our projects; pin one. |
| Microsoft Working with AI | Move from Planned to Core as a second, independent exposure measure. A result that holds on only one platform's usage data is fragile. | Measures user goals and AI actions separately; choose one deliberately. |
| Compustat | Capital spending and SG&A test the capex-reallocation explanation. Pull annual EMP (headcount), currently listed as a separate candidate. It's the cheapest direct test of overhiring. | Quarterly data runs through 2026 Q3. |
| SEC EDGAR bulk | The submissions index finds 8-K Item 2.05 restructuring filings. 10-K risk-factor and MD&A text shows how firms describe AI. Restructuring-charge tags in XBRL. This is the legally binding level of the disclosure gradient. | The financial-statement data sets alone don't carry the text. You need the filings. |

### Useful once a problem is fixed

| Dataset | Role in this paper | Fix or caveat |
| --- | --- | --- |
| CRSP daily + CRSP–Compustat Merged links | Stock reaction to announcements tests the "investors reward AI framing" motive. | **Blocking.** Verified coverage ends in 2025, and most AI-cited cuts are in 2026. Get the newer release or drop this test. A Pittsburgh team already reports near-zero average returns, so this test isn't the main contribution anyway. |
| FRED, policy-uncertainty index, monetary-policy surprises | Controls for the alternative explanations: AI as cover for tariffs, immigration or policy uncertainty (raised by the Yale Budget Lab's Martha Gimbel in Fortune), and interest rates as a cause of the slow market. | Industry tariff exposure isn't in the catalog. Add it if you test that directly. |
| Felten–Raj–Seamans 2019 measure with May 2018 BLS weights | Pre-generative-AI exposure measure for robustness checks. | Keep vintages labeled, as the catalog already notes. |
| Eisfeldt et al. firm scores | Tests whether firms citing AI really are more exposed firms. | Later vintage. Fine for comparing firms, not for timing. |
| Babina et al. AI investment data | Proxy for how much a firm invests in AI. | Dated. Robustness checks only. |
| DOL LCA (H-1B) records | Occupation-matched test. A firm that cuts software developers "because of AI" while filing LCAs for the same occupation code in the same window weakens the substitution story for that occupation. | An LCA filing is not a hire, as the catalog notes. Treat it as a signal of hiring intent. |
| Humanitarians AI employer-board snapshots | Backfill and offshoring test: do the cut job titles reappear on the firm's board, and in what location? Also shows duties changing within a title (RQ4). | Limited to the firms and dates captured. Description text isn't a daily series. |
| LinkedIn job-ad snapshot, January 2024 | Pre-period baseline for the mix of posted jobs. | One snapshot only, so no change within a firm over time. |

### Reshaping question only

| Dataset | Role in this paper | Caveat |
| --- | --- | --- |
| Seven-facet map and Work Lexicon | Code which duties persist in postings for occupations hit by AI-attributed cuts (RQ4). | Needs the independently human-validated gold set first. |

### Not useful for this paper

SEC Form D, the IRS exempt-organization master file, the SEIS syllabus corpus, NanoLex, and the clinical, disease, and drug lexicons. The syllabus corpus would matter only if we add the "is reskilling through courses a remedy?" angle, which is the Coursera claim in the post that started this. That's a separate paper.

## 6. What's missing

| Need | Source | Status |
| --- | --- | --- |
| A list of layoff events with each firm's stated reason | Build it: Layoffs.fyi AI tracker (tech, with source links); Revelio WARN Layoffs on WRDS (`revelio_layoffs`); state WARN sites; New York WARN checkbox data; 8-K Item 2.05 filings; earnings-call transcripts (Capital IQ on WRDS, access unverified). | Construct it ourselves. Coding the attributions is itself a contribution. |
| A coding scale for how each firm attributes the cut to AI | Not mentioned / mentioned as context / one of several reasons / named as the reason / explicitly denied. An Everything-PR analysis of 50 announcements used a similar scale: 16 mentioned AI, 5 linked it to strategy, skills, role sizing or staffing, and 2 explicitly denied it (one coder, mostly tech and gaming employers). | The job-map protocol (language-model coding checked against multiple human raters) transfers directly to coding announcement text. |
| Who left, by role, seniority, and tenure | Revelio Individual (`revelio_individual`) and Revelio Workforce Dynamics (`revelio_workforce_dynamics`) on WRDS, linked to Compustat and CRSP identifiers. | **This is what everything else depends on.** Northeastern access is unconfirmed. Verify first. |
| An outside benchmark | Stanford Canaries dashboard (ADP data, monthly, by AI exposure and age). | Public. |
| Economy-wide checks | BLS Current Population Survey, occupational employment statistics, and job openings and turnover data. | Public. |

If Revelio access falls through, the paper gets much weaker. Some state WARN filings include job titles or position lists; check state by state. Otherwise we're limited to firm-level tests (headcount, capital spending, the disclosure gradient) with no data on which occupations were cut.

## 7. How the main test would work

1. **Events.** AI-attributed layoff events from 2023 to 2026 at US firms that appear in Compustat.
2. **Comparison group.** Layoffs attributed to other reasons, matched on industry (NAICS), firm size, quarter, and headcount growth in the prior period.
3. **Outcome.** The occupational makeup of departures in a window around each event (for example, one month before to six months after), weighted by automation exposure (AEI automation ratio, Microsoft applicability), seniority, and tenure.
4. **Test.** Compare the exposure-weighted share of departures in AI-attributed events against the comparison group. If AI attribution is cheap talk, there should be no difference.
5. **Placebo.** Run the same test on layoffs from 2019 to 2021, before ChatGPT. If departures skew toward high-exposure occupations there too, the skew reflects which jobs get cut in any layoff, not AI.
6. **Explanations.** Classify each event using the signatures in Section 3 and report the share of each.
7. **Disclosure gradient.** For each event, record whether the AI attribution appears in the press release, the earnings call, the 10-K or 8-K, and the WARN notice.

### Threats to validity

- Revelio is built from LinkedIn profiles, so it skews toward white-collar, tech, and younger workers. Frontline and hourly workers, exactly the roles in the P&G and insurance cuts, are underrepresented. Reweight or limit the scope.
- People update their profiles late, and layoffs play out over months, so departure timing is fuzzy.
- An announcement is not the same as a completed layoff.
- Exposure measures built from 2025–26 usage could be shaped by the same restructuring we're studying. Use the pre-period exposure measure as a robustness check.
- Firms choose whether to cite AI. That choice is what we're studying, not a nuisance, so don't control it away.
- Challenger's "AI" category may include automation that isn't generative AI.

## 8. Positioning against existing work

- **Revelio Labs, "Is AI Just a Scapegoat for Layoffs?" (Aug 2026, updated Nov 2026).** Compared AI and non-AI headcount at AI-citing firms against size-matched industry peers over the prior 24 months, plus AI share of headcount six months after. The article says both "nearly half" and "more than half" of the cohort showed a real shift toward AI, and does not state the cohort size. Median AI headcount grew less at layoff firms than at peers (about 11% vs 13%); their higher AI share came mainly from cutting non-AI roles. Our step beyond: who actually departed, by exposure and seniority, compared with matched non-AI layoffs, plus the disclosure gradient and the pre-ChatGPT placebo. Note that this is the data vendor's own analysis.
- **Brynjolfsson, Chandar & Chen, "Canaries in the Coal Mine?"** Tracks employment by occupation and age, but doesn't tie changes to what firms announced.
- **Ding, Ma, Wu & Yang, "Tracking Artificial Intelligence Sentiment in the U.S. Labor Market" (SSRN 6652799).** Worker sentiment about AI; the press coverage (Ma, University of Pittsburgh) also reports near-zero average stock returns after AI-linked layoffs, not yet confirmed in the paper.
- **AI Layoffs register (ailayoffs.org, Zenodo, Oct 2026).** 243 source-cited events with who made the AI link and a coarse job family from press reports. Not peer reviewed; written by an AI system.
- **Hosseini & Lichtinger, "Generative AI as Seniority-Biased Technological Change".** Résumé data; firms adopting AI cut junior employment. Adoption from postings, not announcements.
- **NBER, "Firm Data on AI" (w34836).** Executive surveys. CFO Brew's article cites a different NBER survey, w34984 (about 750 executives, 2026 expectations).
- **Hemenway Falk & Tsoukalas, "The AI Layoff Trap."** A theory paper arguing competition pushes firms to automate past the socially optimal level. Our evidence can test whether observed cuts reflect real automation at all.

## References and further reading

- Challenger, Gray & Christmas, November 2026 Job Cut Report: https://www.challengergray.com/blog/challenger-report-november-2026
- Bloomberg Law, "AI-Related Layoffs Test New York's Ability to Track Job Losses": https://news.bloomberglaw.com/payroll/ai-related-layoffs-test-new-yorks-ability-to-track-job-losses
- National Law Review, "New York WARN Act: No AI-Related Layoffs Reported in First Year": https://natlawreview.com/article/new-york-warn-act-no-ai-related-layoffs-reported-first-year-adding-ai-related
- Brynjolfsson, Chandar & Chen, "Canaries in the Coal Mine?" (revised Aug 2026): https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/
- Stanford Canaries dashboard (last updated Oct 21, 2026): https://digitaleconomy.stanford.edu/project/canaries-dashboard/
- Revelio Labs, "Is AI Just a Scapegoat for Layoffs?": https://www.reveliolabs.com/news/ai-and-work/is-ai-just-a-scapegoat-for-layoffs
- Revelio Labs on WRDS: https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/revelio-labs/
- Anthropic Economic Index, March 2026 report: https://www.anthropic.com/research/economic-index-march-2026-report
- Anthropic Economic Index, January 2026 report: https://www.anthropic.com/research/anthropic-economic-index-january-2026-report
- Microsoft Research, "Working with AI: Measuring the Applicability of Generative AI to Occupations" (NeurIPS 2026): https://www.microsoft.com/en-us/research/publication/working-with-ai-measuring-the-occupational-implications-of-generative-ai/
- Layoffs.fyi AI Layoffs Tracker: https://layoffs.fyi/ai-layoffs/
- Everything-PR, layoff announcement analysis (50 announcements): https://everything-pr.com/layoff-announcements-exit-pay
- Fortune, Yale Budget Lab on AI-washing: https://fortune.com/2026/02/02/ai-labor-market-yale-budget-lab-ai-washing/
- NBER w34836, "Firm Data on AI": https://www.nber.org/papers/w34836
- NBER w34984, "Artificial Intelligence, Productivity, and the Workforce": https://www.nber.org/papers/w34984
- Anthropic Economic Index dataset: https://huggingface.co/datasets/Anthropic/EconomicIndex
- AI Layoffs register (Zenodo): https://doi.org/10.5281/zenodo.23148082
- CFO Brew, "'AI-related' layoffs may not be all they appear" (cites w34984): https://www.cfobrew.com/stories/ai-related-layoffs-may-not-be-all-they-appear
- TechXplore, Pittsburgh study on AI layoffs and market reactions: https://techxplore.com/news/2026-08-layoffs-ai-worker-productivity.html
- Hemenway Falk & Tsoukalas, "The AI Layoff Trap" (SSRN; arXiv 2603.20617 v4): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6448898
