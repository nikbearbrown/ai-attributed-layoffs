# Data plan

What the [draft](../paper/draft.md) needs, where each piece comes from, and what is confirmed. Dataset descriptions follow the [Humanitarians AI dataset catalog](https://github.com/nikbearbrown/hai-research/blob/main/datasets/README.md). Only the public event lists used in the [event count](EVENT-COUNT.md) have been downloaded so far.

## What the paper needs

| Piece | Unit | Source | Status |
|---|---|---|---|
| Layoff events | firm × announcement date | AI Layoffs register ([ailayoffs.org](https://ailayoffs.org), Zenodo v1.36); Layoffs.fyi and its AI tracker; Revelio WARN Layoffs (`revelio_layoffs`); state WARN databases; SEC 8-K Item 2.05 (EDGAR submissions index); news | **First count done:** 134 events at 98 US 10-K filers ([EVENT-COUNT.md](EVENT-COUNT.md)). Event rules are still an open decision (draft §4.1). |
| Attribution codes | event × venue | Press statements, earnings calls, 10-K/10-Q text, 8-K, New York WARN | To build. Codebook in draft §4.2. Earnings-call transcripts (Capital IQ on WRDS) access unverified. |
| Departures | worker spell | Revelio Individual (`revelio_individual`) on WRDS | **Blocking. Access unverified.** The WRDS catalog note lists Revelio as "sample visible, full access unverified". |
| Occupation exposure | O\*NET-SOC occupation | Anthropic Economic Index (automation share), Microsoft "Working with AI", Felten–Raj–Seamans; O\*NET 31.0 | Public. AEI and O\*NET 31.0 already used in *A New Shape for Work*; pin the same files. |
| Firm financials | firm-year / firm-quarter | Compustat (licensed, collected for *Treating AI as a Macro Shock*, through 2026 Q3); annual EMP is a separate pull | Quarterly collected; annual EMP to pull. |
| Stock returns | firm-day | CRSP daily | Collected through 2025 only. Market-reaction test out of scope unless newer data come. |
| Hiring after the event | posting / filing | Revelio job postings; DOL LCA; Humanitarians AI employer-board snapshots | Postings access unverified; LCA and snapshots available. |
| Benchmarks | occupation × age × month | Stanford Canaries dashboard; BLS CPS, OEWS, JOLTS | Public. |

## Decisions that change what we collect

1. **Revelio Individual access.** Ask the Northeastern WRDS representative whether the subscription includes `revelio_individual` and `revelio_postings`, not only `revelio_samp`. If not, the paper falls back to WARN job titles and firm-level tests (draft §4.3).
2. **Event rules:** minimum size, multi-wave programs, repeat events at one firm.
3. **Which Microsoft score** (user goal or AI action).

## Never in the repository

Licensed extracts (Revelio, Compustat, CRSP, Capital IQ), individual worker records, and full copies of announcement or transcript text. The repository holds code, the codebook, the public event coding with source links, and aggregate results above a minimum cell size.
