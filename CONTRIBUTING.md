# Contributing

Global Brain Governance is developed with the BRIDGE community: regional legal scholars, ethics and
technology ambassadors, repository managers and people with lived experience. This file says how to
contribute, how contributions are reviewed, and how reviews are recorded so that anyone can see who
checked what. Editing mechanics (which file holds what) are in [MAINTAINING.md](MAINTAINING.md).

## Ways to contribute

- **Report a legal change or an error.** Use the *Legal content correction* issue form. Name the
  jurisdiction, the instrument and article, the date it took effect, and a source we can read. A
  change in a country's law (a new statute, a new regulator, a court decision) is the most valuable
  contribution we receive.
- **Propose a worked example.** Use the *Worked example* issue form. Real collaborations are welcome;
  we anonymise them.
- **Report a pilot.** Use the *Pilot report* issue form after using the tools on a real collaboration.
- **Edit directly.** Open a pull request (see below). Small fixes need no issue first.

Do not post confidential information, contracts under negotiation, or anything that identifies a
participant.

## Kinds of statement

Every statement on the site is one of four kinds, and must read as such:

| Kind | What it is | How it is marked |
|---|---|---|
| **Law** | What an instrument says, with its citation and the date checked | A citation (instrument, article) |
| **Expert judgement** | How a regional co-author reads the law where the text does not settle it | Attributed to the reviewer in the review record |
| **Interpretation** | Our reading of the MDTAA or of a step, pending its authors | Marked as an interpretation or a question for the authors |
| **Illustration** | Invented details that show how a document is completed | Labelled *illustrative*; people, references and contacts are fictional |

A statement that still needs checking by a regional co-author carries **[verify]** at the point in
question. Never remove a [verify] marker without a reviewer's agreement.

## Review

- **Legal content** (`data/tools.yml`, `data/examples.yml`, `data/agreement_details.yml`,
  `data/tiers.yml`, the legal landscape matrix) needs review by a regional co-author for each
  jurisdiction concerned before it is merged. `.github/CODEOWNERS` routes these files to the
  reviewers.
- **Tool steps and decision rules** must agree with the MDTAA text. Where a worked example is run
  through ezGov's engine, a disagreement is either fixed in the example or reported to the MDTAA
  authors; it is never left silent.
- **Everything else** (design, navigation, news) needs one site maintainer.
- Every pull request is built by the Action; a build or link-check failure must be fixed before merge.
- When a change must go out before review (a correction of something wrong today), say so in the
  pull request, keep or add [verify] markers on everything unreviewed, and request the review anyway.

## Review records

A review is recorded, not assumed.

1. **In `data/reviews.yml`**, one record per worked example once a regional co-author has reviewed it:
   who reviewed it (as they wish to be credited), their role and region, the date, the scope (which
   law, as of when) and the sources. The example then shows *Reviewed by …* instead of *Draft*.
   Add a name only with that person's agreement. The build refuses a *reviewed* record while the
   example still has a [verify] point, or without a reviewer and date.
2. **In `CHANGELOG.md`**, a dated entry for every substantive change: what changed, the jurisdiction
   and the date the content reflects, the sources, and who reviewed it (or that review is pending).
3. **Never silently replace** published legal content. When the law changes, say what changed and
   when in the changelog, and keep the earlier analysis in the history.

## Pull requests

1. Branch, edit, and build locally: `./build.sh` (needs `markdown` and `pyyaml`).
2. Open a pull request and complete its checklist.
3. Request the reviewer(s) the checklist names. A pull request that changes legal content is merged
   only after that review, or with the exception above stated in it.

## Conventions

- Dates of legal content are stated, not implied: when you change a legal statement, update the date it
  reflects (see MAINTAINING.md, section 9).
- Keep the menu at four items; new pages are linked from About, Products or Get involved.

## Credit

Contributors are credited in the changelog entry for their change and, with their agreement, in the
review record of each example they reviewed. Authors of the toolkit are listed in
[CITATION.cff](CITATION.cff) and on the About page. If you would like to be credited differently, or
not at all, say so in your issue or pull request.

## Licence

Content is CC BY 4.0 and code is MIT; by contributing you agree your contribution is released under the
same terms.
