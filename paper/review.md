# Self-review of the protocol draft

*Draft reviewed: [draft.md](draft.md), 2026-12-05. This is **self-review** by the same assistant that drafted the paper, following Paper Orchestrator's review guide. It is not independent review. Reading coverage: the whole draft, the design note and the evidence ledger. No data or code exists to check.*

## Findings

| ID | Severity | Location | Problem | Smallest repair | Acceptance check | Status |
|---|---|---|---|---|---|---|
| C1 | Critical | Design note §7 step 4 | Comparing raw exposure shares of departures between AI and non-AI events confounds attribution with each firm's standing occupational mix. Tech firms both cite AI more and employ more exposed workers. | Measure each event against the firm's own baseline separations (Δ*S*), then compare (draft §5.1). | Balance table on baseline *S* reported; τ estimated on Δ*S*. | Repaired in draft |
| C2 | Critical → Major | Draft §6 | Feasibility was unknown. A count on 2026-12-05 found 92 employer-attributed events at 79 US 10-K filers; the minimum detectable τ is about 0.34 SD with 1:3 matching. Departures per event are still unknown. | Count observed departures per event once Revelio access is confirmed; state in the abstract that only a moderate signal is detectable. | Departures-per-event table; abstract states the detectable size. | Partly resolved ([EVENT-COUNT.md](../docs/EVENT-COUNT.md)) |
| C3 | Critical | Design note §7 step 5 | The 2019–21 placebo had no AI attribution to test, so it couldn't show what it claimed. The main comparison with non-AI events already handles "layoffs in general skew to exposed jobs". | Replace with the future-citer placebo, shifted dates and a negative-control outcome (draft §5.4). | Placebo specified before data pull. | Repaired in draft |
| C4 | Critical | Draft §4.3 | The whole worker-level design depends on Revelio Individual, whose access is unverified. | Ask WRDS; specify the fallback (WARN titles, firm-level tests) and say what the paper becomes under it. | Access confirmed in writing, or fallback adopted and abstract rewritten. | Needs action (Bear) |
| M1 | Major | Design note §7 step 6 | "Share of each mechanism" needs a mixture model that the overlapping signatures can't identify. | Report pre-registered indicator profiles instead (draft §5.5). | Rules fixed before data; profiles reported. | Repaired; author decision |
| M2 | Major | Draft §5.6 | The disclosure gradient is observable only where venues exist: AI fields only in New York WARN, and 8-K Item 2.05 is filed for a minority of cuts. Selection into venues may drive the pattern. | Report conditional on venue existing; describe venue coverage. | Coverage table in results. | Repaired in draft; needs data |
| M3 | Major | Draft §7 | Profile data under-represent hourly and frontline workers, where P&G and insurance cuts fall. Results may only speak to white-collar work. | Restrict the main sample to white-collar occupations or reweight; state the scope in the abstract. | Scope in abstract; both versions reported. | Author decision |
| M4 | Major | RQ4 | Reshaping of surviving occupations is a different question, with different data (postings, facets) and an unvalidated coding tool. It dilutes the paper. | Move RQ4 to a companion paper, or keep one descriptive section. | Decision recorded. | Author decision |
| M5 | Major | §2 gap | The novelty claim rests on one AI-agent search; SSRN was not searched; the 243-event register and Hosseini & Lichtinger are close. | Manual SSRN and NBER search; position against the five closest works. | Search log in evidence.md. | Needs research |
| M6 | Major | §4.2 | Coding reliability is planned but untested; the scale's "context" vs. "one of several reasons" boundary will be hard. | Pilot 30 events with two human coders, report α, revise. | α ≥ the threshold set beforehand `[AUTHOR DECISION]`. | Needs research |
| m1 | Minor | §4.4 | Usage-based exposure (AEI, Microsoft) from 2025–26 may reflect the restructuring studied. | Felten–Raj–Seamans robustness, already in draft. | Both reported. | Repaired |
| m2 | Minor | Design note | Seven source descriptions were wrong or overstated (Allstate, Amazon/Goldman source, Canaries wording, Revelio share, NBER paper, Yale "cover", AEI per-task split). | Corrected in place. | See evidence.md. | Repaired and checked by agents |
| m3 | Minor | §4.5 | CRSP ends in 2025, so the market-reaction test is out. | Marked out of scope. | — | Repaired |

## Decisions that remain for the authors

1. Event rules: minimum size, multi-wave programs, repeat events (§4.1).
2. Pre-register, and where (§3).
3. Matching method and ratio (§5.2).
4. Mechanism: indicator profiles or a latent-class model (§5.5).
5. Negative-control outcome measure (§5.4).
6. Microsoft score: user goal or AI action (§4.4).
7. Sample scope: white-collar only or reweighted (M3).
8. RQ4 here or in a companion paper (M4).
9. Minimum cell size for published results, and whether IRB review is needed (§9).

## Readiness

Rough protocol draft for collaboration. Not ready for pre-registration until C4 (Revelio access), the departures-per-event count and the event rules are settled.
