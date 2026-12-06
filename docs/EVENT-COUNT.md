# How many AI-attributed layoffs can the main test use?

*Counted 2026-12-05 from public sources. This is the feasibility count the [self-review](../paper/review.md) asked for (finding C2). No workforce data was used. "Firm" means an SEC registrant. Being an SEC 10-K filer is used as a stand-in for being in Compustat North America; the actual Compustat match has not been run.*

## Summary

There are **134 AI-linked layoff events at 98 US public companies** (10-K filers with a US business address), dated January 2023 to September 2026. In **92 events at 79 firms** the employer itself named AI as a reason. In 61 of those the employer stated at least 100 roles. Six in ten events fall in 2026.

That is enough for the main test to detect a **moderate difference, not a small one**. With three matched non-AI events per AI event, the 92 employer-attributed events can detect a difference of about **0.34 standard deviations** in the shift of departing workers' exposure (80% power, 5% two-sided). Clustered by firm, it is about 0.36. A small effect (0.2 SD) would need roughly 260 AI events at the same matching ratio. The design is feasible as a test of whether attributions carry a moderate or large signal, provided Revelio observes enough departures per event. That part is still unknown.

## Sources

| Source | What it is | Version used |
|---|---|---|
| AI Layoffs register ([ailayoffs.org](https://ailayoffs.org)) | Source-cited register of AI-linked cuts, coded by who made the AI link (`explicit`, `mixed` = the employer named AI; `blamed` = only press or analysts did), with tickers | Live CSV, 418 rows, read 2026-12-05. Archived version: Zenodo v1.36 (2026-10-23), [doi:10.5281/zenodo.22759361](https://doi.org/10.5281/zenodo.22759361). Attribution: AI Layoffs Index. |
| Layoffs.fyi AI tracker | Tech layoffs tagged as AI-related, with source links | Tracker API, updated 2026-12-05: 185 AI events in 2024–2026, out of 1,424 tech layoff events in those years |
| SEC | `company_tickers_exchange.json` and each matched firm's submissions record (business address, annual report form) | Read 2026-12-05 |

The register is maintained by an AI-run project, and its own paper says it is not peer reviewed. Its attribution codes are a starting point for our coding, not a substitute for it.

## The funnel

| Step | Events | Firms |
|---|---:|---:|
| Register rows | 418 | 336 |
| Layoffs only (drop 31 "workforce statements" that were not cuts) | 387 | 321 |
| Not reversed | 384 | 319 |
| Dated 2023-01-01 to 2026-09-30 (the Compustat quarterly cutoff) | 319 | 266 |
| Listed on a US exchange and in the SEC ticker list | 134 | 103 |
| 10-K filer with a US business address | 124 | 94 |
| Add Layoffs.fyi events at US 10-K filers that the register lacks (same firm within 45 days = same event) | **134** | **98** |

Of the 134 merged events:

| Who linked the cut to AI | Events |
|---|---:|
| The employer named AI (register `explicit` or `mixed`) | 92 (79 firms) |
| Only press or analysts (register `blamed`) | 32 |
| Layoffs.fyi only, not yet coded | 10 |

In the register, 6 of the US 10-K events are explicit or partial denials of the AI link, and 2 are reductions through attrition, not layoffs. Both groups are worth keeping: the denials are the scale's −1 code.

**By year:** 2023: 4 · 2024: 15 · 2025: 35 · 2026 (to September): 80. Another 14 events at US public firms were announced after September 30, 2026. They become usable when Compustat adds 2026 Q4.

**Repeat events:** 76 firms have one event, 12 have two, and 6 have three to six. Firm-clustered inference is needed, and the event rules (merge waves or not) change the count.

**Size:** 94 of the register's 124 US 10-K events state a number of roles. The median is 514, the middle half runs from 200 to 2,000, and 8 are under 100.

**Industry:** 66 of the 124 are SIC 73 (software and business services). The sample is tech-heavy, as both sources are. Insurance, banking and retail cuts are present but few.

**Job families the register assigns** (from press, not worker data; an event can have several): software engineering and IT 39, not specified 31, corporate functions 30, sales and marketing 28, management layers 23, product and design 14, operations and back office 9, customer service 8.

The merged list is [event-count/events-2026-12-05.csv](event-count/events-2026-12-05.csv). The code is in [code/event-count](../code/event-count).

## Power for the main test

This is a planning calculation, not a result. τ is the difference in the mean shift of departing workers' exposure (Δ*S*, draft §5.1) between AI-attributed and matched non-AI events. It is expressed in standard deviations of Δ*S* across events. The real standard deviation is unknown until departures are observed. α = 0.05 two-sided, power 80%.

| AI events used | Events (firms) | Minimum detectable τ, 1:1 matching | 1:3 | 1:5 | 1:3, firm as unit |
|---|---|---:|---:|---:|---:|
| All merged | 134 (98) | 0.34 | 0.28 | 0.26 | 0.33 |
| Employer named AI | 92 (79) | 0.41 | 0.34 | 0.32 | 0.36 |
| Employer named AI, ≥100 roles stated | 61 (53) | 0.51 | 0.41 | 0.39 | 0.44 |

Two things this calculation does not include:

- **Departures per event.** If Revelio sees few departures at a firm, Δ*S* is noisy and its standard deviation is large, so the detectable effect in exposure units grows. Before the full pull, count observed departures per event in the [−1, +6] window.
- **Matched controls.** The non-AI pool has not been counted. Layoffs.fyi alone lists about 1,240 non-AI tech events in 2024–2026, and Revelio WARN Layoffs adds non-tech events, so 1:3 matching looks reachable for tech firms. It is less certain for the few banking and insurance events.

## What this means for the paper

1. **RQ1 is feasible for a moderate effect,** on about 90 employer-attributed events. The abstract should say the test can detect a moderate signal, not rule out a small one.
2. **The press-only events are a useful contrast.** 32 events where only the press made the link are a natural middle group between "the employer said AI" and "nobody did".
3. **The sample is mostly tech and mostly 2026.** Results will speak mainly to software and business-services firms. The pre-ChatGPT placebo (draft §5.4) can use these same 98 firms' earlier layoffs.
4. **The disclosure gradient (RQ3) is small at the binding end.** New York WARN coverage of these events has not been counted.
5. **Still needed:** the actual Compustat gvkey match, observed departures per event in Revelio, and a count of the non-AI comparison pool.

## Limits of this count

- Two sources, both press-driven and tech-heavy. AI-linked cuts that neither source caught are missing, and the register's inclusion rule excludes non-AI automation.
- Firm matching used tickers (register) and normalized names (Layoffs.fyi), with subsidiaries mapped to parents (LinkedIn → Microsoft, Credit Karma → Intuit). One false name match (Dutch Bros) was found and removed; the others were checked by eye, not by a second person.
- The live register and Layoffs.fyi change daily. The archived Zenodo version and this dated event list are the reproducible record.
