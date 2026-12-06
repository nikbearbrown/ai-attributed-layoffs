# AI-Attributed Layoffs

**Who leaves when a firm blames AI? Testing AI attributions in layoff announcements against the workers who depart**

[Read the draft](paper/draft.md) · [Design note](paper/design-note.md) · [Evidence ledger](paper/evidence.md) · [Self-review](paper/review.md) · [Data plan](docs/DATA.md) · [Help with the paper](CONTRIBUTING.md)

Layoff trackers count a cut as "AI-related" when the employer says so. Nobody checks the claim, and announcements rarely say which jobs went. This paper proposes a test: does a firm's stated AI reason predict the occupations of the workers who actually leave? This repository holds a rough protocol draft. No events are coded, no workforce data has been pulled and there are no results.

**We're inviting collaborators.** Code ten layoff announcements, check one citation, challenge one design choice, or find out whether one state's WARN notices list job titles. You don't need to review the whole draft to help.

## Abstract

*Working abstract. It describes a plan. Nothing here has been estimated.*

Layoff trackers count a cut as "AI-related" when the employer says so. No tracker checks the claim, and announcements rarely say which jobs were cut. In 2026 Challenger, Gray & Christmas recorded AI as the second most-cited reason for announced US job cuts. Yet in the first year of New York's WARN disclosure for automation, none of more than 160 filing employers attributed a layoff to AI or automation. This paper proposes a direct test of the attributions. We will build a coded set of 2023–2026 layoff events at US public firms, scoring how strongly each firm attributes the cut to AI in each disclosure venue: press release, earnings call, SEC filing and WARN notice. We will then link each event to the workers who left the firm, using workforce-history data. The main estimand is the change in the AI-automation exposure of departing workers' occupations relative to the firm's own pre-event separations, compared between AI-attributed events and matched non-AI events. If an AI attribution is cheap talk, the two should not differ. Three further analyses follow. A placebo uses the pre-ChatGPT layoffs of firms that later cite AI. A pre-registered set of indicators separates substitution, capital reallocation, anticipatory cuts, overhiring correction and narrative cover. The last analysis traces how the attribution changes as disclosure becomes legally binding. The design measures association between what firms say and who leaves. It cannot show that AI caused any job loss.

## Where the draft is

The draft is [paper/draft.md](paper/draft.md): a rough protocol with a working abstract, outline and draft prose for every section, the estimand, placebos and threats. It was drafted on 2026-12-05 with the Paper Orchestrator workflow from the founding [design note](paper/design-note.md). Each source was checked once by AI agents. Results are in the [evidence ledger](paper/evidence.md), and a self-review with ranked issues is in [paper/review.md](paper/review.md).

## What needs to be done

- **Confirm access to Revelio Individual on WRDS.** Everything that links an announcement to who left depends on it. See the [data plan](docs/DATA.md#decisions-that-change-what-we-collect).
- **Finish the event count.** A [first count](docs/EVENT-COUNT.md) found 134 AI-linked layoffs at 98 US public companies, 92 of them attributed to AI by the employer. That is enough to detect a moderate effect, not a small one. Still to do: the Compustat match, departures per event, and the non-AI comparison pool.
- **Code the announcements.** Pilot the attribution scale on 30 events with two human coders, then revise the codebook.
- **Settle the author decisions** marked `[AUTHOR DECISION]` in the draft. The [self-review](paper/review.md) lists them.
- **Finish the source checks** listed as partial or unverified in the [evidence ledger](paper/evidence.md), and do a real search for prior work that already makes this link.
- **Find WARN job titles.** Check state by state which WARN notices list positions. This is the fallback if Revelio access fails.
- **Pre-register** the tests and placebos before any departure data is pulled.

## How to contribute

Start with [Getting started](CONTRIBUTING.md#getting-started) in the [contributor guide](CONTRIBUTING.md): read the draft, pick one thing to do, and email Nik to be added as a collaborator. The guide lists each kind of contribution with where to start and what to send, how to submit, and how credit and authorship work.

- **A quick contribution:** open an issue about one claim, source or design choice. You don't need to review the whole draft.
- **To become an author:** take on a component of the work, help write the paper, approve the final version and agree to be accountable for it. The guide explains each step.

## What is here

| Path | What it holds |
|---|---|
| [paper/draft.md](paper/draft.md) | The rough protocol draft |
| [paper/design-note.md](paper/design-note.md) | The founding design note and data map, corrected after the source check |
| [paper/evidence.md](paper/evidence.md) | Each source, what was read, and whether it supports the claim |
| [paper/review.md](paper/review.md) | Self-review: ranked issues, repairs made and open decisions |
| [docs/DATA.md](docs/DATA.md) | The data the design needs, where it comes from, and what is confirmed |
| [docs/EVENT-COUNT.md](docs/EVENT-COUNT.md) | How many AI-attributed layoffs the main test can use, and its power |
| [docs/event-count/](docs/event-count) | The dated list of 134 events |
| [code/event-count](code/event-count) | The code that builds the count |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Ways to help code, check, build and write the paper |

## Related papers

- [Treating AI as a Macro Shock](https://github.com/nikbearbrown/treating-ai-as-a-macro-shock) supplies the Compustat panel and WRDS extracts.
- [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work) built the Anthropic Economic Index and O\*NET 31.0 exposure layer reused here.
- [AI Jobs Map](https://github.com/nikbearbrown/ai-jobs-map) has the rater protocol and the LCA records.
- [Reading Work Through Seven Facets](https://github.com/nikbearbrown/irreducibly-human-facets) could code changing duties (RQ4).

## Status and open decisions

- **Stage: rough protocol draft.** Events counted from public trackers (2026-12-05); no events coded by us, no workforce data pulled, no test run.
- **Sources have had one AI-agent pass.** No person has reviewed it.
- **Blocking:** Revelio Individual access is unverified.
- **Authorship and venue are not decided.**
- **Open for collaborators.** See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated.

- **Code:** MIT, in [LICENSE](LICENSE).
- **Documentation and the paper:** CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md).
