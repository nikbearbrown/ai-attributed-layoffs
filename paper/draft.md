# Who Leaves When a Firm Blames AI? Testing AI Attributions in Layoff Announcements Against the Workers Who Depart

*Rough protocol draft for collaboration, 2026-12-05. It describes a planned study. No events have been coded, no workforce data has been pulled and no test has been run. Every number below comes from a cited source, not from this study. Drafted with Paper Orchestrator from the [design note](design-note.md). The source checks are in [evidence.md](evidence.md) and the self-review is in [review.md](review.md).*

Markers: `[CITATION NEEDED: …]`, `[DATA NEEDED: …]` and `[AUTHOR DECISION: …]` show where something is missing.

---

## Working abstract

Layoff trackers count a cut as "AI-related" when the employer says so. No tracker checks that claim, and announcements rarely say which jobs were cut. In 2026 Challenger, Gray & Christmas recorded AI as the second most-cited reason for announced US job cuts. Yet in the first year of New York's WARN disclosure for automation, none of more than 160 filing employers attributed a layoff to AI or automation. This paper proposes a direct test of the attributions. We will build a coded set of 2023–2026 layoff events at US public firms, scoring how strongly each firm attributes the cut to AI in each disclosure venue: press release, earnings call, SEC filing and WARN notice. We will then link each event to the workers who left the firm, using workforce-history data. The main estimand is the change in the AI-automation exposure of departing workers' occupations relative to the firm's own pre-event separations, compared between AI-attributed events and matched non-AI events. If an AI attribution is cheap talk, the two should not differ. Three further analyses follow. A placebo uses the pre-ChatGPT layoffs of firms that later cite AI. A pre-registered set of indicators separates substitution, capital reallocation, anticipatory cuts, overhiring correction and narrative cover. The last analysis traces how the attribution changes as disclosure becomes legally binding. The design measures association between what firms say and who leaves. It cannot show that AI caused any job loss. Its validity depends on access to workforce-history data that is still unconfirmed. `[DATA NEEDED: Revelio Individual access]`

---

## 1. Introduction

**Reader question:** why can't existing data answer "which jobs are lost to AI"?
**Intended answer:** trackers record a firm's unverified stated reason, with no occupations, and the one legally binding venue records no AI at all. The question needs a link from announcements to the workers who left.
**Evidence needed:** tracker methods (Challenger, Layoffs.fyi); the New York WARN first-year record; the Revelio cohort analysis; the Canaries occupational results.

Draft prose:

> In 2026, employers cited artificial intelligence for about one in five announced US job cuts, second only to market and economic conditions (Challenger, Gray & Christmas, 2026). These counts record what employers say. No tracker checks the attribution, and announcements seldom name the occupations cut. The one venue where a false attribution carries legal weight tells a different story. New York added an automation disclosure to its WARN filing system in March 2025. In the first year, more than 160 employers filed and none attributed their layoffs to AI or automation (Quackenboss, 2026), including Amazon and Goldman Sachs (Atkinson, 2026).
>
> The gap between the press release and the legal filing is the paper's starting point. A firm can say "AI" at little cost. Saying it may even pay, if investors reward the framing. So the attribution alone tells us little about which jobs AI is changing. We ask a narrower and testable question: **does a firm's stated AI attribution predict the occupations of the workers who actually leave?** If AI is doing the work, departures after an AI-attributed layoff should shift toward occupations whose tasks AI automates, more than departures after comparable layoffs given other reasons. If "AI" is a label, the two should look the same.

Contributions, stated at the narrowest the design supports:
1. A public, coded event set of AI attributions across four disclosure venues, with a reliability-checked coding scale. This stands even if the workforce link fails.
2. A test of attribution validity against observed departures, with a pre-ChatGPT placebo.
3. A description of how the attribution changes as disclosure becomes legally binding.

## 2. Background and related work

**Reader question:** what is already known, and what is the gap?
**Intended answer:** occupational evidence (Canaries) is not tied to announcements. Announcement evidence (Revelio, Everything-PR, Pittsburgh) is not tied to who left. The executive-survey and unemployment-duration nulls make the attribution question sharper.

Organize by dispute, not by author:

- **2.1 Is there an occupational signal at all?** Brynjolfsson, Chandar and Chen (rev. 2026) find that employment of workers aged 22–25 in AI-exposed occupations is 19% below a less-exposed counterfactual, concentrated where AI substitutes rather than complements. They call this descriptive. The Canaries dashboard extends it monthly. The Anthropic Economic Index reports Claude proficient across large parts of jobs such as data entry keying (Appel et al., 2026); its released dataset gives an automation/augmentation split per task.
- **2.2 Is there an aggregate effect?** Nearly 9,000 executives in seven countries report essentially no net effect of AI on firm employment over three years (Yotzov et al., NBER w34836, rev. 2026). A separate survey of about 750 executives expects less than 0.4% job decline from AI in 2026 (Baslandze et al., NBER w34984). The Yale Budget Lab finds no change in unemployment duration for high-exposure jobs (reported in Rogelberg, 2026). At the occupation level, Hartley et al. (2026) find no significant layoff response to AI diffusion `[read full paper]`.
- **2.3 Do announcements reflect real AI restructuring?** Revelio Labs (Lawrence, 2026) compares AI and non-AI headcount at AI-citing firms with peers. The article reports both "nearly half" and "more than half" of the cohort showed a real shift, and does not give the cohort size. Layoff firms grew AI headcount *less* than peers; their higher AI share comes mostly from cutting non-AI roles. This is the closest prior work, and it comes from the data vendor we propose to use. Everything-PR coded 50 announcements: 16 mention AI, 5 tie it to strategy, skills, role sizing or staffing, 2 deny it (Doglu, 2026; one coder, tech-heavy sample). A source-cited register of 243 AI-linked events assigns coarse job families from press reports (AI Layoffs, 2026; AI-written, not peer reviewed). Hosseini and Lichtinger (2026) use résumé data and find that firms adopting generative AI cut junior employment, with adoption measured from postings, not announcements.
- **2.4 Do investors and workers reward the framing?** Press coverage of Ding, Ma, Wu and Yang (2026) reports near-zero average stock returns after AI-linked layoffs and falling worker sentiment about AI. `[Confirm the return result is in the SSRN paper]`
- **2.5 Theory.** Hemenway Falk and Tsoukalas (2026) show that competing firms keep the full cost saving of automation but bear only part of the lost demand, so they displace workers beyond the collective optimum. Our test asks whether observed AI-attributed cuts involve automatable work at all.
- **2.6 Disclosure and cheap talk.** `[CITATION NEEDED: voluntary disclosure / cheap-talk literature in accounting (e.g., restructuring-charge disclosure, MD&A tone) to ground RQ3]`.
- **2.7 Measuring AI exposure.** Felten, Raj and Seamans; Eloundou et al.; Microsoft "Working with AI"; AEI. Their vintages matter for the design (§5.5).

**Gap statement (to be tested by a proper search, not asserted):** no published study links firms' stated AI attributions to the occupations, seniority and tenure of the workers who left. A first search (2026-12-05) found no such study; the five closest are listed in [evidence.md](evidence.md#gap-search). SSRN could not be searched automatically, so a manual SSRN search comes before any novelty claim.

## 3. Research questions and pre-specified hypotheses

| RQ | Question | Hypothesis if attributions are informative | Null (cheap talk) |
|---|---|---|---|
| RQ1 | Do AI-attributed events shift departures toward high-automation-exposure occupations, relative to matched non-AI events? | τ > 0 (§5.3) | τ = 0 |
| RQ1b | Is the shift concentrated among junior or short-tenure workers? | Larger for early-career workers | No difference by seniority |
| RQ2 | Which mechanism profile fits each event? | Substitution indicators dominate among strongly attributed events | Narrative-cover or overhiring profiles dominate |
| RQ3 | Does the attribution hold up as disclosure becomes binding? | Attribution strength falls between press release and filing, more so where departures show no exposure shift | — (descriptive) |
| RQ4 | In occupations that survive, do posted duties and seniority change? | `[AUTHOR DECISION: keep RQ4 here as a short descriptive section, or move it to a companion paper; see review M4]` | |

The hypotheses and the decision rules in §5 are written before any data are pulled. `[AUTHOR DECISION: pre-register on OSF or AsPredicted before the workforce pull?]`

## 4. Data

**Reader question:** what is each unit, and where does it come from?

### 4.1 Layoff events (unit: event = firm × announcement date)

- **Sources for discovery:** Challenger monthly reports (counts only, no firm list; used for context). Layoffs.fyi and its AI tracker (firm, date, source link; tech-skewed). Revelio WARN Layoffs on WRDS (`revelio_layoffs`). State WARN databases. SEC 8-K Item 2.05 filings from the EDGAR submissions index. News search.
- **Sample:** US firms in Compustat, announcement dates 2023-01-01 to 2026-09-30 (the Compustat quarterly cutoff is 2026 Q3). A placebo set of 2019–2021 layoff events at the same firms.
- **Event rules:** `[AUTHOR DECISION: minimum size (e.g., ≥100 workers or ≥1% of headcount); how to merge a multi-wave program into one event; how to treat firms with several events]`.
- **First count (2026-12-05, [docs/EVENT-COUNT.md](../docs/EVENT-COUNT.md)):** two public trackers (the AI Layoffs register and Layoffs.fyi) give 134 AI-linked events at 98 US 10-K filers, January 2023 to September 2026. In 92 of these events, at 79 firms, the employer itself named AI; in 32 only the press did. Six in ten fall in 2026, and about half are at software and business-services firms. The register's attribution codes are a starting point for §4.2, not a substitute.
- `[DATA NEEDED: Compustat gvkey match; size of the non-AI comparison pool]`

### 4.2 Attribution coding (unit: event × venue)

Venues: press release or news statement; earnings call; 10-K/10-Q text (risk factors, MD&A) or 8-K Item 2.05; WARN notice (an AI field exists only in New York).

Scale for each venue: 0 not mentioned · 1 mentioned as context · 2 one of several reasons · 3 named as the reason · −1 explicitly denied · NA venue does not exist for this event. A separate flag records **generative AI vs. other automation or robotics**.

Coding procedure: language-model first pass, then at least two independent human coders on a stratified sample, with agreement reported (Krippendorff's α), following the AI Jobs Map rater protocol. The codebook, the coded set and the source links are published. Announcement text is quoted only briefly; full texts are linked, not copied.

### 4.3 Departures (unit: worker spell ending at the firm)

Revelio Individual (`revelio_individual`): positions with start and end dates, standardized role, SOC/O\*NET mapping, seniority. Linked to Compustat via Revelio's company identifier and the gvkey crosswalk. `[DATA NEEDED: confirm Northeastern WRDS subscription includes revelio_individual, not only the sample]`

Fallback if access fails: WARN filings that list job titles (state by state), and Revelio Workforce Dynamics aggregates if those are licensed. Under the fallback, RQ1 drops to a firm-level test. `[DATA NEEDED: which states publish job titles in WARN notices]`

### 4.4 Exposure (unit: occupation, O\*NET-SOC)

- Primary: Anthropic Economic Index task-level **automation share**, rolled up to occupations with O\*NET 31.0 task weights.
- Second, independent measure: Microsoft "Working with AI" applicability. `[AUTHOR DECISION: user-goal or AI-action score]`
- Pre-generative-AI measure: Felten–Raj–Seamans (2018 BLS weights), for robustness against reverse influence (§7).

### 4.5 Firm characteristics (unit: firm-year or firm-quarter)

Compustat annual EMP (headcount), capital expenditure, SG&A, revenue, margins, from the [Treating AI as a Macro Shock](https://github.com/nikbearbrown/treating-ai-as-a-macro-shock) panel and WRDS extract. CRSP returns end in 2025 (the catalog records no 2026 rows), so the market-reaction test is out of scope unless newer data are obtained.

### 4.6 Hiring after the event

Revelio job postings `[DATA NEEDED: access]`; DOL LCA filings by SOC (hiring intent, not hires); Humanitarians AI employer-board snapshots for the firms and dates captured.

## 5. Design

### 5.1 Estimand

For event *e* at firm *f*, let *X* be a worker's occupational automation exposure. Define:

- *S*<sub>post</sub>(e): mean *X* among workers whose spell at *f* ends within the event window *W* = [−1, +6] months around the announcement.
- *S*<sub>base</sub>(e): mean *X* among workers whose spell at *f* ends in a baseline window [−24, −7] months.
- Δ*S*(e) = *S*<sub>post</sub>(e) − *S*<sub>base</sub>(e): the shift in the exposure of departures, relative to the firm's own normal attrition.

**τ = E[ΔS | AI-attributed] − E[ΔS | matched non-AI].**

This revises step 4 of the design note, which compared raw departure shares. Comparing each firm with its own baseline removes stable differences in occupational mix between firms that cite AI and firms that don't (review C1). τ measures an association between attribution and departure composition. It is not the causal effect of AI, nor of the attribution.

### 5.2 Comparison events

Each AI-attributed event (attribution ≥ 2 in some venue) is matched to non-AI events (0 in every venue) on 2-digit NAICS, size decile, announcement quarter ±1, and prior two-year headcount growth. `[AUTHOR DECISION: exact vs. coarsened exact matching; matching ratio]` Balance on pre-event occupational mix is reported, not assumed.

### 5.3 Estimation

Regress Δ*S* on the attribution score (or an AI indicator) with matched-set fixed effects. Standard errors are clustered by firm. Report the dose-response across the 0–3 scale. Explicit denial (−1) is reported separately. Report three outcomes separately: automation exposure, seniority share and tenure share.

### 5.4 Placebos

1. **Future-citers before ChatGPT.** Compute Δ*S* for the 2019–2021 layoffs of firms that later make AI-attributed cuts, and compare with matched firms that never do. A non-zero gap here means AI-citing firms already shed high-exposure workers before generative AI, and τ would overstate the attribution's information. This replaces the design note's placebo, which had no AI attribution in its pre-period to test (review C3).
2. **Shifted dates.** Move each event date by −12 months within the same firm.
3. **Unexposed outcome.** Use an exposure measure for a capability AI does not plausibly perform, such as physical presence, as a negative-control outcome. `[AUTHOR DECISION: which measure]`

### 5.5 Mechanism indicator profile (RQ2)

For each event, compute pre-registered binary indicators from the design note's table of signatures:

| Indicator | Rule (draft) | Substitution | Capex realloc. | Anticipatory | Overhiring | Narrative cover |
|---|---|---|---|---|---|---|
| Exposure shift | ΔS above the matched-set 75th percentile | + | | | | − |
| Junior/short-tenure skew | Share of departures with tenure under 2 years above baseline | + | | | + | |
| Capex jump | Capex/assets rises by more than 1 sd in the event year | | + | | | |
| Prior overhiring | 2-year headcount growth in the top quartile of its industry | | | | + | |
| Distress | Falling margins and negative revenue growth | | | | | + |
| No re-posting | Cut titles absent from postings 6–12 months after | + | | − | | |
| AI postings rise | AI or infrastructure postings rise after the cut | | + | | | |

Report the distribution of **indicator profiles**, not forced mechanism shares. The design note asked for "the share of each". A share needs a mixture model whose identification is doubtful with these overlapping signatures (review M1). `[AUTHOR DECISION: accept profiles, or specify a latent-class model]`

### 5.6 Disclosure gradient (RQ3)

For each event, compare attribution strength across the venues that exist for it. Report the conditional pattern: of events coded ≥2 in the press release, the share still ≥2 in SEC text, and in New York WARN where the event is in New York. The question for RQ3 is whether a drop in attribution strength predicts a smaller Δ*S*.

## 6. Feasibility and power

The event count ([docs/EVENT-COUNT.md](../docs/EVENT-COUNT.md)) gives about 92 employer-attributed events. With 1:3 matching, the main test can detect τ of about 0.34 standard deviations of Δ*S* (0.36 with the firm as the unit; 80% power, 5% two-sided). A small effect (0.2 SD) would need about 260 events. So the paper can test for a moderate signal in the attributions but cannot rule out a small one. The abstract must say so. `[DATA NEEDED: observed departures per event in Revelio, which set the real standard deviation of ΔS]`

## 7. Threats to validity

- **Coverage of workforce data.** Profile-based data under-represent hourly and frontline workers, the groups cut in the P&G and insurance announcements. Restrict the main sample to white-collar occupations, or reweight to Compustat EMP by occupation group, and report both.
- **Timing.** Profiles are updated late. Use the [−1, +6] window, and test sensitivity at [0, +12].
- **Announcement ≠ completed layoff.** Δ*S* captures realized departures only. Report how event size compares with observed departures.
- **Exposure endogeneity.** Usage-based measures from 2025–26 may reflect the restructuring itself. Use Felten–Raj–Seamans as the pre-period check.
- **Selection into citing AI is the object of study.** Do not control it away. But the pre-ChatGPT placebo is required before reading τ as information content.
- **Generative AI vs. other automation.** Coded separately (§4.2). Challenger's AI category may mix them.
- **Vendor analysis as benchmark.** The closest prior work comes from the data vendor. Our test uses individual departures, not its headcount aggregates. Say so plainly.

## 8. What this paper cannot show

- That AI caused any layoff, or how many jobs AI eliminated in the economy.
- Anything about firms outside Compustat or workers absent from profile data.
- Stock-market reward for AI framing, unless 2026 CRSP data are obtained.

## 9. Data licensing and ethics

Revelio, Compustat and CRSP are licensed through WRDS. No row-level extract is committed. Only code, the public event coding and aggregate results are published. Individual worker records are never published or re-identified, and results are reported only for cells above a minimum size `[AUTHOR DECISION: k]`. `[AUTHOR DECISION: does Northeastern's IRB need to review analysis of licensed, de-identified workforce records?]`

## 10. Planned exhibits (no results plotted until run)

1. Conceptual figure: the attribution-to-departure link and the disclosure venues (illustrative).
2. Table: event counts by year, industry and attribution score.
3. Figure: τ by attribution score (dose-response), with the placebo alongside.
4. Figure: attribution strength by disclosure venue (RQ3).
5. Table: distribution of mechanism indicator profiles.

## References (working; see evidence.md for check status)

- Atkinson, K. (2026, March 10). AI-related layoffs test New York's ability to track job losses. *Bloomberg Law*.
- Brynjolfsson, E., Chandar, B., & Chen, R. (2025; rev. 2026, August 12). Canaries in the coal mine? Six facts about the recent employment effects of artificial intelligence. Stanford Digital Economy Lab.
- Challenger, Gray & Christmas. (2026, December 3). Challenger Report: November 2026 job cut plans rise 71%.
- Lawrence, N. (2026, August 25; updated November 12). Is AI just a scapegoat for layoffs? Revelio Labs.
- Quackenboss, R. T. (2026, May 18). New York WARN Act: No AI-related layoffs reported in first year of adding AI-related disclosure to the system. *National Law Review*.
- Stanford Digital Economy Lab & ADP Research. Canaries dashboard (updated 2026, October 21).
- AI Layoffs. (2026, October 5). Counting AI layoffs from the employer's own words: Evidence from a source-cited register of 243 layoff events. Zenodo. https://doi.org/10.5281/zenodo.23148082
- Appel, R., Massenkoff, M., McCrory, P., McCain, M., Heller, R., Neylon, T., & Tamkin, A. (2026, January 15). Anthropic Economic Index report: Economic primitives. Anthropic. Dataset: https://huggingface.co/datasets/Anthropic/EconomicIndex
- Baslandze, S., et al. (2026, March). Artificial intelligence, productivity, and the workforce: Evidence from corporate executives. NBER Working Paper 34984.
- Ding, Y., Ma, M. S., Wu, J., & Yang, Y. (2026). Tracking artificial intelligence sentiment in the U.S. labor market. SSRN 6652799.
- Doglu, S. (2026, October 25; updated November 1). Layoff statements study: 100 statements, 50 announcements. Everything-PR.
- Hartley, J., Jolevski, F., Melo, V., & Moore, B. (2026). Job loss fears in the first years of generative artificial intelligence. SIEPR working paper.
- Hemenway Falk, B., & Tsoukalas, G. (2026). The AI layoff trap. SSRN 6448898; arXiv 2603.20617 (v4, November 21).
- Hosseini, S. M., & Lichtinger, G. (2025; rev. 2026). Generative AI as seniority-biased technological change: Evidence from U.S. résumé and job posting data.
- Lee, R. AI layoffs tracker. Layoffs.fyi. https://layoffs.fyi/ai-layoffs/
- Rogelberg, S. (2026, February 2). If AI is roiling the job market, the data isn't showing it, Yale Budget Lab report says. *Fortune*.
- Tomlinson, K., Jaffe, S., Wang, W., Counts, S., & Suri, S. (2026). Working with AI: Measuring the applicability of generative AI to occupations. NeurIPS 2026.
- Yotzov, I., Barrero, J. M., Bloom, N., et al. (2026; rev. October). Firm data on AI. NBER Working Paper 34836.
- `[CITATION NEEDED: Felten, Raj & Seamans; Eloundou et al.; Eisfeldt et al.; Babina et al.; voluntary-disclosure literature]`
