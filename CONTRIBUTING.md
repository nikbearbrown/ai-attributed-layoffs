# Help write AI-Attributed Layoffs

We have a [rough protocol draft](paper/draft.md), built from a [design note](paper/design-note.md). No events are coded, no workforce data has been pulled and no test has been run. We're looking for collaborators who can code announcements, check the literature, challenge the design or build the data. You don't need to review the whole draft to help.

**If you have an hour:** check one citation in the draft against its source, or read one section and [open an issue](https://github.com/nikbearbrown/ai-attributed-layoffs/issues/new) with one claim you would keep, change, or qualify. Name the part, explain why, and include a source if you have one.

## Getting started

Follow these steps in order. Steps 1 to 3 get you access. Steps 4 to 9 take one contribution from start to finish.

1. **Read first.** Read the [README](README.md), then the [draft](paper/draft.md). Allow about an hour. You don't need to follow every detail, but you should know what the paper plans to claim and what it cannot claim (section 8 of the draft).
2. **Choose one thing to do.** Pick one row from the table under [Pick a way to help](#pick-a-way-to-help), and narrow it to one section, one source, one set of announcements or one test. If you can't decide, check five citations.
3. **Email Nik** at bear@bearbrown.co with the subject "AI-Attributed Layoffs: contributor". Include:
   - your name and your GitHub username;
   - the contribution you chose and what exactly you will look at;
   - whether you hope to become an author or want to help without authorship.

   Nik will add you to the repository as a collaborator. GitHub then emails you an invitation, which you must accept within seven days.
4. **Claim the work.** Check the [open issues](https://github.com/nikbearbrown/ai-attributed-layoffs/issues) to make sure nobody is already doing it. Then [open an issue](https://github.com/nikbearbrown/ai-attributed-layoffs/issues/new) that says what you are taking on, and assign it to yourself.
5. **Make a branch.** Clone the repository and create a branch named `your-name/short-description`, for example `priya/code-q1-2026-announcements`. Do not commit to `main`. If you don't use git, edit the file on GitHub with the pencil button and choose "Create a new branch" when you save.
6. **Do the work.** Follow what the table asks you to send for the row you chose. Keep one branch to one piece of work.
7. **Open a pull request.** Say what you changed, how you checked it, and where you used an AI tool. Write "Closes #" and your issue's number so the two are linked, and request a review from `nikbearbrown`.
8. **Respond to the review.** Nik or another author will comment. Revise on the same branch until it is agreed, and it will be merged.
9. **Present your work.** Come to Nik's Tuesday meeting or his office hours with a short, clear presentation of what you have done. Cover what you set out to do, what you did, what you found and the evidence for it, and what you will do next or need help with. Do this each time you attend, even when the work is unfinished. Nik will send the meeting details when he adds you.
10. **Keep your record.** Your issues and pull requests are the record of what you did. If you hope to be an author, keep a list of them, because the paper's contribution statement is drawn from it.
11. **Take the next step.** Pick another piece of work. If you want to be an author, tell Nik early and read [Credit and what we expect from authors](#credit-and-what-we-expect-from-authors).

You can also help without access. Anyone can open an issue on this repository without emailing first.

## Pick a way to help

| Contribution | Where to start | What to send |
|---|---|---|
| **Code announcements** | [Draft §4.2](paper/draft.md#42-attribution-coding-unit-event--venue) | Pick ten layoff events. For each, find the press statement, earnings-call remark, SEC filing and WARN notice, and score each venue on the scale. Send the links, your scores and any case the scale doesn't fit. Don't copy the full announcement text into the repository. |
| **Check a citation** | The [evidence ledger](paper/evidence.md) | Take a source marked partial or unverified, read it in full and say whether the draft describes it fairly, with the page, table or paragraph. |
| **Test the gap claim** | [Draft §2](paper/draft.md#2-background-and-related-work) | Search for any study that links stated AI layoff reasons to the occupations of the workers who left. Send what you searched, when, and each close paper with how it differs. |
| **Challenge the design** | [Draft §5](paper/draft.md#5-design) and the [self-review](paper/review.md) | Name one identification problem, missing control or placebo that wouldn't show what it claims. Propose a fix or say why there is none. |
| **Find WARN job titles** | [Data plan](docs/DATA.md) | For one state, find out whether its WARN notices list job titles or positions, the years covered and how to download them. |
| **Build the exposure crosswalk** | [Draft §4.4](paper/draft.md#44-exposure-unit-occupation-onet-soc) | Occupation-level automation exposure from the Anthropic Economic Index, rolled up with O\*NET 31.0, with the file versions pinned and the code. |
| **Write a section** | The [README's task list](README.md#what-needs-to-be-done) | Open an issue first with a short outline so people can coordinate. Design and placebos are fixed before any result is run. |
| **Recommend a journal Northeastern covers in full** | [Recommend a journal](#recommend-a-journal-northeastern-covers-in-full), below | One recommended journal and a runner-up, with the evidence that section asks for. Every contributor does this once. |

## What makes a review useful

- **Start with a specific claim, section or reference.** Show the evidence and say what you would change. A short issue is enough.
- **Keep association and cause apart.** The design tests whether what firms say predicts who leaves. It cannot show that AI caused a layoff.
- **Don't report a result before the design is fixed.** The tests and placebos are written first, then run.
- **Protect the source material.** Never commit licensed data (Revelio, Compustat, CRSP extracts) or individual workers' records. Commit code and public event coding, and say where the inputs come from.

## Recommend a journal Northeastern covers in full

Every contributor is asked to do this once. Northeastern's library has agreements with publishers that pay the open-access publishing fee for its authors. The library's page says the agreements are "open to all current Northeastern faculty, students and staff who are corresponding authors." Nik is the corresponding author on this paper, so they apply. Your job is to find a journal that is a good fit for this paper and whose fee is covered in full.

1. **Know the paper.** Read the working abstract and the draft. Note the field, the method, the kind of article (research, review, tool, dataset) and its likely length.
2. **Open the library's list.** Read [Open access publishing at Northeastern](https://library.northeastern.edu/resource_discovery/open-access-publishing/) and use its journal search, [SciFree for Northeastern](https://search.scifree.se/northeastern).
3. **Keep only full coverage.** Some agreements pay 100% of the fee and some only give a discount. A discount does not count. Some publishers also cap the number of articles they cover in a year, so note any cap the page states.
4. **Shortlist three journals** and check each one on the publisher's own site:
   - **Scope:** does the journal's aims and scope cover this paper's question and method?
   - **Article type:** does the journal accept this kind of article, and does the agreement cover that type?
   - **Precedent:** two or three recent papers in the journal that are close to this one, with links.
   - **Preprints and public drafts:** this paper's draft is in a public repository. Does the journal allow that, and is its review double-blind?
   - **Practical limits:** length limit, typical time to a first decision, and any data or code requirements.
5. **Recommend one journal and a runner-up.** [Open an issue](https://github.com/nikbearbrown/ai-attributed-layoffs/issues/new) titled "Venue recommendation: " and the journal's name. Give your reasons, the links you used and the date you checked each fact.

Confirm coverage on the library's page or the publisher's page yourself. Do not rely on memory or on an AI tool's answer, because the agreements and their caps change.

## How to submit

For a discussion, open an issue with the part or claim, your evidence, and a proposed next step. For an edit, open a focused pull request from a branch (collaborators) or from a fork (everyone else). Say what you changed and how you checked it. Keep writing, data and code changes separate when they can be reviewed independently. If you use an AI-generated answer, verify the citations and claims before submitting it.

If you want to collaborate on the paper beyond a single contribution, open an issue describing what you'd like to take on, and read [Credit and what we expect from authors](#credit-and-what-we-expect-from-authors) first.

## Credit and what we expect from authors

The author list isn't decided yet. We follow [Yale's guidance on authorship](https://provost.yale.edu/policies/academic-integrity/guidance-authorship-scholarly-or-scientific-publications). Under it, an author has done **all four** of these:

1. **Contributed to a component of the work:** its conception, design, conduct, analysis, or interpretation of at least part of the results.
2. **Helped write the paper:** drafted part of it, or revised it for substance, not just copy edits.
3. **Approved the final version** before submission.
4. **Agreed to be accountable** for the work, including helping answer questions about its accuracy or integrity.

Some contributions are valuable but don't by themselves make someone an author: a single issue or copy edit, helping collect or assemble data, or reviewing a finished draft to offer suggestions. Everyone who contributes that way is thanked by name in the acknowledgments, unless they ask not to be. To be an author, take on a component, such as building the coded event set, building the departure data, or running and interpreting one of the placebo tests, and then do the writing, approval and accountability steps too. An AI model can't be an author, since it can't approve the paper or answer for it.

If you want to be an author, we expect you to:

- **Read the whole paper,** not just your section. You're putting your name on all of it.
- **Think about it, then give feedback.** Does the method answer the question? Are the comparisons fair? Do the figures show what the text claims, and would a different figure show it better? Do the numbers in the text match the tables, figures and data?
- **Suggest changes when they matter.** Don't make a suggestion just to have made one. If you find nothing to change, say so; that's a useful answer. A real problem, raised clearly with a proposed fix, is the most valuable thing you can give.
- **Disclose AI assistance.** AI tools are fine for code and drafting, but say where you used them. You stay accountable for everything you contribute.
- **Keep a record of what you did:** what, when, and where it lives (issue, pull request, commit, figure). The paper's contribution statement is drawn from it and lists each author's [CRediT roles](https://credit.niso.org/).
- **Sign off only when you can stand behind it.** Before submission, every author confirms in writing that they have read the full paper, agree with it, and accept accountability for it. If something is wrong or unclear, say so before approval, not after publication.

Raise authorship early, and we'll revisit it as roles change. Author order follows contribution. If you think your work merits authorship and it isn't reflected, say so before the final draft. Sending an issue or pull request does not by itself settle authorship.

## Licence

Code is MIT ([LICENSE](LICENSE)); documentation and the paper are CC BY 4.0 ([LICENSE-CC-BY.md](LICENSE-CC-BY.md)). By opening a pull request you agree that your contribution is licensed under the applicable project licence.
