# Changelog

Dated entries, newest first. Legal content changes name the jurisdiction and the date the content reflects.

## 2026-12-06 — Example 20: coded EEG and a model on one pathway

- New example 20, the same case as ezGov AI's walkthrough *Coded EEG and a trained model on one pathway*, with the same answers step by step. A coded copy of Nigerian EEG and a model trained on it go to a German group on one pathway. The EEG is Tier 2 and the untested model provisionally Tier 5. They aren't kept apart, so the pathway is assessed at Tier 5 (Annexure 2 §4.4A), and Tool 3's specialist review sends Tool 2 to Outcome 4. Tool 3 is answered for the model, and the EEG gets the same answers because its derivative is that model (maintainer decision, 2026-12-06). Built from the toolkit authors' own test run of the tools (20 October 2026). Legal points marked [verify].
- It links to its ezGov AI walkthrough, so six examples now do. Counts updated to twenty.

## 2026-12-06 — ezGov AI is open for trial

- ezGov AI is live at [brainlife.io/ezgov](https://brainlife.io/ezgov/). The home page links to it, it has a news item, and its product entry now says what the trial does (status *Trial · December 2026*).
- Examples 1, 2, 5, 17 and 18 have a **Try it in ezGov AI** link next to *Walk through this example*. It opens the same case as a guided walkthrough in the app (`ezgov` field in `data/examples.yml`; the address is `ezgov_url` in `data/site.yml`).
- The example count now says nineteen (the heading counts the examples). No legal content changes.

## 2026-11-30 — Evidence on identifiability

- The identifiability steps (Tool 1 Steps 5 and 8, Tool 3 Step 4) and every worked example now link to the [Brain Imaging Privacy](https://brainimagingprivacy.github.io/consensus.html) expert consensus (Pernet et al., arXiv:2611.32330). Each example matches its data to the nearest consensus entries, shows the consensus's classification (Identifiable, Distinctive or Low likelihood) and says where the consensus does not reach: intracranial and consumer EEG, models, genomic linkage, and people with visible brain abnormalities. Its 1–5 ratings are not MDTAA tiers, and every link says so. No legal content changes; the matches are in `data/evidence.yml`.

## 2026-11-30 — Walk through each worked example

- Every worked example has a **Walk through this example** button. The walkthrough hides the answers and reveals them one step at a time, with the step highlighted and a card giving the tool's question, the example's answer and the note explaining it. Each tool closes with its result, and the example with its determination, the legal points and the agreement. Back, the arrow keys and Esc work; leaving shows the whole example again. No content changes: the questions come from the tool tables, the answers and notes from the examples.

## 2026-11-30 — Example 19: a project in two stages

- New example 19: hospitals in several countries contribute de-identified MRI to a curating hospital, which publishes them in an online teaching atlas. Each stage is assessed as its own object and pathway: the contribution under an MDTAA (nine modules), the publication under the atlas's terms of use (Tool 4 Step 1A). It shows why defacing at the source hospital matters (Tier 2 instead of Tier 3 transfers) and how rare conditions keep a residual disclosure risk. Built from a researcher's question (details withheld) and answered step by step in ezGov AI; its Tool 1 and Tool 2 cards match ezGov's engine. Legal points marked [verify] (issue #14).

## 2026-11-30 — Where each tool ends

- Each tool's table, on the site and in the PDFs, now opens with a short line on answering only the rows on your path, and marks the Required action of every row that leaves the questions: **End of this tool**, **Go to the Final Decision** or **Pause until resolved**. The markers are read from the authors' own wording, which is unchanged (issue #15).

## 2026-11-30 — Remote access from abroad is an international transfer

- Tool 2 Step 1 now records an international transfer wherever data are accessed remotely from another country, as decided by the maintainer: examples 2 (training pass: federated training from Germany on data that stay in Lagos), 4 (redesigned remote-access pass), 7 and 8. Examples 17 and 18 already did. No outcome changes: Step 1 records the pathways, and the walk continues as before. Federated training is treated as remote access; say so if a regional co-author reads it otherwise.

## 2026-11-30 — Review records and contribution process

- Each worked example shows its review status. An example is a **draft awaiting review by a regional co-author**, with its count of open [verify] points, until a review is recorded in `data/reviews.yml` (reviewer as they wish to be credited, role, date, scope and sources). The build refuses a *reviewed* record while the example still has a [verify] point. No reviews are recorded yet, so all 18 examples show as drafts.
- `CONTRIBUTING.md` sets out the four kinds of statement (law, expert judgement, interpretation, illustration), who reviews what, how reviews are recorded here and in `data/reviews.yml`, and how contributors are credited.
- The issue forms ask for a readable source, the date a legal change took effect, and whether the contributor may be credited by name. The pull-request checklist asks for the review record.
- `CITATION.cff` added, with the authors as listed under *How to cite*.

## 2026-11-30 — Example 4 consistent with the MDTAA's decision rules

- First pass (downloadable copy): when no lawful pathway can be established at Tool 2 Step 7, the MDTAA routes to Outcome 4 (do not proceed), not Outcome 3; the card now says so, and the remote-access pass is a new assessment.
- Tool 3: the redesign sets what may leave the environment (reviewed aggregate results; the model stays), so Step 9A is answered Yes and Tool 3 retains the tier. With 9A unanswered, Tool 2 Step 10A would require Outcome 4 for the sharing as well, which the card's Outcome 2 contradicted.
- Tool 4 Step 7A now answers No, as Tool 2 Step 7A does; the CEP approval's conditions are recorded under Step 19.

## 2026-11-30 — Brazil's new research-ethics system; two complex examples

- Example 4 (Brazil → United States) follows Brazil's research-ethics system under Law 14.874/2024 and Decree 12.651 of 7 October 2025. The national system (SINEP) has INAEP as its national authority, and ethical review is done by INAEP-credentialed research ethics committees (CEPs), accredited ones for high-risk research. Projects that send data abroad no longer go to CONEP. That last point is from the regional co-author and is marked [verify], because the ClinRegs summary (updated November 2026) says CONEP's responsibilities were redistributed without naming what remains. The redesigned pathway's Outcome 2 now rests on safeguards still to be implemented, not on an approval still pending.
- New example 17 (United States → Germany and Kenya): paediatric epilepsy EEG and MRI in a controlled-access workspace, with remote access, model training, clinical linkage and a sub-processor. Sixteen modules; the model is Tier 5 until tested.
- New example 18 (Brazil → United States): remote analysis of hospital EEG under LGPD art. 13 and the SINEP ethics system, with the ANPD standard clauses for what crosses the border. Fifteen modules; the classifier is Tier 5 until tested.
- Examples 17 and 18 are illustrative cases answered step by step in ezGov AI, with every Tool 4 step listed. Their legal points are marked [verify] for the regional co-authors (United States, Germany, Kenya, Brazil).

## 2026-11-30 — Examples 2 and 5 answer every agreement question

- Example 2 (Nigeria → Germany, federated training): the NDPA transfer basis and NHREC clearance are now documented before training starts (Tool 2 Step 7 “Yes”, previously “Pending”). Under the current MDTAA text (17 November) pending approvals do not qualify for Outcome 2, so the card's Outcome 2 now rests on the outstanding cloud safeguards only. The legal route stays marked [verify] (Nigeria).
- Examples 2 and 5: the Tool 4 cards list every step asked, with No answers and short reasons, where they listed only the Yes steps. Example 5's result now names the nine modules its answers select. New answers that depend on judgment are marked [verify] (Germany, United States).

## 2026-11-30 — Agreement details for the worked examples

- Examples 1, 2 and 5 now carry illustrative agreement details (`data/agreement_details.yml`): project, parties and contacts, dates, approvals, data-protection roles, transfer, repository, access, AI conditions, safeguards with owners, oversight, retention, reassessment and signatories, grouped by the MDTAA Schedules A–D they complete. Every person, reference, date and contact is invented (example.org, EX- references); institutions the examples name keep their names, with nobody invented as working there. Shown under each example as a collapsed “Agreement details (illustrative)” panel. Statements of law follow each example's own analysis; open points are marked [verify] for the regional co-authors (Germany, Nigeria, United States).

## 2026-10-29 — v1.1

- Visual segmentation inside the tables: answers shown as coloured pills (Yes, No, conditional No, Unknown/Unsure, checkpoint completed, multi-option), tiers as badges in the tier palette, “Continue to Step n” / “Outcome n” / “Final Decision” references as chips, Tool 2 steps tagged controlled access or public release, each tool carrying its own colour (overview cards, tool tabs, step panels, example tool cards), and the determination of each example shown as a badge.
- Tables updated to the authors’ second revision of 29 October: Tool 1 Step 7 “No” now shows Tier 2 in the Risk-tier column; Tool 2 Step 8B accepts documented release-specific safeguards for public release and sets out what must be documented for Tier 2 participant-level data. Tier 2 renamed “Pseudonymised or participant-level neurodata without direct identifiers” and its description aligned with Annexure 1 §3.2, which now distinguishes controlled-access minimum measures from an approved public-release pathway. Example 1 (open deposit) notes updated accordingly.
- Toolkit pages rebalanced: steps of each tool sit in one panel with an open step tinted; each worked example shows its facts in one tinted panel, one card per tool for the step tables, and a panel for the legal points and counsel questions; example and tool-overview cards are back as compact bordered cards. (Earlier the same day the boxed cards (tool overview, downloads, step accordions, example cards, party and fact panels, path chips, layer buttons, region corridors, side notes) replaced by plain text with hairline separators; download buttons became text links; that version proved too plain.) No content or interaction removed. Corridor bars on the Legal landscape page now render.
- Tables updated to the 29 October revision: Tool 1 Step 7 “No” assigns Tier 2 (the Tier 2A/2B labels are withdrawn).
- Worked examples revised on the authors’ review: open deposit (Tier 2 with the linkage route and disclosure risk recorded as assessment factors); Nigeria (controller-of-major-importance status to be verified against the NDPC criteria); South Africa and Kenya (the transfer route assumed for the scenario is one of several, to be confirmed by counsel; Kenya’s serving-copy, transfer and research-permit requirements distinguished); Libya (video is directly identifying; its biometric status is regime-specific); Egypt (Executive Regulations under Decree 816/2025 cited; the scenario stipulates that the licence is unavailable).

- Tables updated to the 27 October revision: Tool 1 Step 7 “No” now assigns Tier 2A (de-identified, no linkage mechanism) or Tier 2B (key retained) instead of ending in specialist review; Example 1 (open deposit) returns to “Proceed”. Typographical fixes adopted by the authors removed from the local-corrections list.

- Tools 1–4 updated to the authors' revised Supplementary Tables 6–9 (26 October 2026): applicability checkpoint and tier-confirmation rule in Tool 1; controlled-access (A) and public-release (B) pathways and the statutory-authorisation step 7A in Tool 2; the Annexure 1 §7.2 exception reproduced in Tool 3; public-release applicability (Step 1A) in Tool 4. The sub-tier 1b, the participant-status step, the matrix-class step and the split lawful-basis step proposed in the review draft are withdrawn.
- Tier framework aligned with MDTAA Annexure 1 §3 (five tiers).
- Workflow figure, PDFs and all sixteen worked examples rebuilt on the revised steps; Example 1 (open deposit) now ends in "specialist review required" because Tool 1 assigns no tier to de-identified, non-linkable participant-level data.
- Typographical corrections applied to the site copy of the tables and reported to the authors (stray "? ?", "inNeurodata", a stray closing quote at Tool 2 Step 9B and Tool 4 Step 12, "9," and "4," list labels, "SupplementaryTables", duplicated clause in Tool 1 Step 4, text held in empty nested tables at Tool 2 Steps 8A, 9A, 11A and 13 and Tool 3 Step 4).

## 2026-10 — v1.0

- Site launched at braindatagovernance.org.
- Neurodata Governance Toolkit v1.0: four tools, the MDTAA, interactive explorer, PDFs, sixteen worked examples. Legal content as at 31 December 2025.
- Legal landscape explorer: 93-jurisdiction compatibility matrix, network and maps.
