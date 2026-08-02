# Final submission audit of the pre-final source

> **Subsequent repair notice.** Source-only issues identified here were repaired
> after this independent audit.  See `FINAL_SUBMISSION_RESPONSE.md` for the
> controlling response.  The human-verification and author-city items remain
> unresolved and cannot be completed autonomously.

**Audit date:** 2026-08-02  
**Target:** *Journal of Mathematical Chemistry*  
**Technical-editor verdict:** **REVISE BEFORE SUBMISSION**

The manuscript and minimal source archive are technically sound and
self-contained.  The paper should not yet be submitted because the human
accountability statement does not satisfy the target publisher's stated
fact-checking standard, the title page lacks the author's city, and the data/code
statement still contains an unresolved archival-URL promise.  These are concrete
pre-submission repairs, not hidden mathematical dependencies.

## 1. Submission blockers

- [ ] **Human verification and accountability — FAIL.** Springer Nature's
  current policy says that the human author is responsible for accuracy,
  originality, and integrity and must edit and fact-check AI-assisted work.  The
  manuscript instead says that the author does not claim to have personally
  verified every intermediate calculation and assumes responsibility only for
  the decision to publish.  The author must actually review the final work (and
  preferably obtain an independent specialist review) before replacing this
  language with a truthful statement of full responsibility.  If that review
  cannot be completed, do not submit.  Official policy checked at
  <https://group.springernature.com/gp/group/ai/ai-guidance-for-our-researchers-and-communities>.
- [ ] **Title-page location — FAIL.** The journal requests institution,
  city, state, and country; for an unaffiliated author it records city and
  country of residence.  `Independent Researcher, Colorado, USA` has no city.
  Add the author's actual city without inventing one.  ORCID is optional.
- [ ] **Archival URL — FAIL.** The data/code statement and cover letter promise
  that an archival public URL will be supplied later.  Supply a real immutable
  URL before submission (preferably a tagged public repository plus a Zenodo or
  OSF DOI), or truthfully state that all article data are included in the paper
  and code is available from the corresponding author on reasonable request.
  A local ZIP is not a public archive.
- [ ] **Preprint-only reference — REPAIR OR CONFIRM WITH EDITOR.** The target
  instructions say that the reference list should contain published or accepted
  works.  Cohen--Fausti is presently cited as an arXiv preprint and no journal
  publication was located.  It is nonessential because Reeb--Kastoryano--Wolf
  supplies the established coarse result.  Remove it, mention it only in text,
  or obtain confirmation that the editor permits preprint references.

## 2. Manuscript-content checklist

- [x] **Title and claim boundary — PASS.** The title identifies the finite-state
  exponential-tilt model.  The manuscript repeatedly disclaims material
  discovery, experimental validation, record performance, and general kinetic
  applicability.
- [x] **Principal theorem — PASS, subject to external priority review.** The
  payload-aligned identity, two-state optimizer, full-support caveat, and closed
  simplex quantifier are visible.  The novelty claim is limited to
  `PROVISIONALLY NOVEL`.
- [x] **Supporting results — PASS.** The baseline-neighborhood bound,
  polytopal one-skeleton reduction, protocol-set exclusion formula, inverse
  condition, counterexample, and scalar finite-cycle result are stated with
  explicit hypotheses and limitations.
- [x] **Proof self-containment — PASS.** Every principal proof is in
  `main.tex`; no companion manuscript or hidden computation is logically
  necessary.
- [x] **Chemical interpretation — PASS WITH EDITORIAL RISK.** The mapping to
  adsorption is deliberately model-relative.  The six N5 observations motivate
  rather than validate the theorem.  The absence of a source-grounded real
  multistate application remains the largest scope/impact risk for the target
  journal, but it is not concealed.
- [x] **Counterexample/limitation language — PASS.** Upper envelopes are not
  called positive material certificates; protocol-set suprema are not called
  worst-case guarantees; equilibrium and cyclic capacity are separated.
- [ ] **Unpublished exploratory sentence — MINOR REVISION.** Section 9 mentions
  that unspecified exploratory cluster products changed connectivity, while
  supplying neither methods nor data.  It is outside the evidentiary chain and
  should be removed; the general warning about isolated-molecule energetics can
  remain.

## 3. Abstract, title page, and declarations

- [x] **Manuscript abstract — PASS.** Approximately 228 words, within the
  journal's 150--250-word range; no citations or undefined abbreviations.
- [ ] **Portal abstract consistency — FAIL MINOR.** `submission_abstract.txt`
  is 185 words and is not identical to the manuscript abstract; notably it omits
  the one-skeleton result and substitutes the baseline-neighborhood result.
  Use one identical abstract in the PDF and portal.
- [x] **Keywords — PASS.** Six keywords, within the requested four to six.
- [x] **MSC — PASS.** Three MSC 2020 codes are supplied.
- [x] **Corresponding email — PASS.** An active mail link is present.
- [x] **Funding, competing interests, contribution, ethics, data, and AI-use
  headings — FORMALLY PRESENT.** The AI wording remains blocked as described
  above.
- [ ] **Cover letter — REVISE.** Replace the future archival-URL promise, make
  human accountability match the final truthful manuscript statement, and have
  the author personally confirm that the manuscript is not under review
  elsewhere before submission.

## 4. Citations and references

- [x] **Citation integrity — PASS.** Nineteen cited keys resolve; there are no
  missing citations or undefined bibliography references.
- [x] **DOI rendering — PASS.** Published references render full DOI URLs.
- [x] **Prior-art boundary — PASS WITH MODERATE/HIGH PRIORITY RISK.** The
  revision now cites robust Bayes, fractional programming, moment-set
  extremality, covariance inequalities, Hilbert-metric bounds, and adsorption
  optimization.  The audit found no exact prior statement, but the proof uses
  classical ingredients and external specialist review remains essential.
- [ ] **Journal-name style — MINOR REVISION.** The target asks for standard
  abbreviated journal titles; the current BibTeX entries render full titles.
  Convert to the journal's preferred abbreviations or use its Springer template
  bibliography style.
- [ ] **Unused BibTeX records — CLEANUP.** `Huang2025` and `Chernikova2025` are
  no longer cited.  They do not render in `main.bbl`, but removing them from the
  submission bibliography reduces dossier residue.
- [ ] **Source-specific theorem pointers — RECOMMENDED.** Where the text invokes
  the sharp projective-metric result, cite the exact Reeb et al. proposition or
  corollary in prose.  This is not needed for compilation but strengthens the
  prior-art boundary.

## 5. Data and numerical reproducibility

- [x] **PDF-only numerical audit — PASS.** Both figures are deterministic
  evaluations of formulas and grids printed in the appendices.  The constrained
  polytope example prints its endpoints and reported outputs.  All six empirical
  observations used in the N5 summary appear in the paper.
- [x] **No spreadsheet dependency — PASS.** The N5 table can be checked from
  the printed observations; the source workbook is provenance, not a logical
  dependency.
- [x] **Statistical transparency — PASS.** The paper labels the means and sample
  standard deviations as recalculated and makes no fit or causal inference.
- [x] **Tests — PASS.** Re-run on 2026-08-02: 32 certification, 3 analysis,
  3 descriptor-screen, and 2 quantum/accounting tests passed (40 total).  Only
  the certification and analysis tests support manuscript software; the other
  suites remain non-evidentiary.
- [ ] **N5 version check — CONDITIONAL.** The official article remained an
  unedited early version when checked on 2026-08-02, and the manuscript labels
  it as such.  Recheck values, protocol wording, and bibliographic metadata if a
  final edited version appears before submission or revision.
- [ ] **CC BY attribution — RECOMMENDED.** Add the CC BY 4.0 license URL and an
  explicit statement that summary statistics were recalculated to make the
  reuse trail maximally clear.

## 6. Figures and accessibility

- [x] **Scientific figure provenance — PASS.** Both cited figures are generated
  from code and printed inputs; no third-party figure is reproduced.
- [x] **Main-PDF fonts — PASS.** All manuscript fonts are embedded.
- [ ] **Standalone figure fonts — TECHNICAL REVISION.** Matplotlib emitted
  Type 3 fonts in both submitted figure PDFs.  They contain embedded glyph
  outlines, but Type 3 fonts commonly trigger publisher preflight warnings.
  Regenerate with `matplotlib.rcParams['pdf.fonttype'] = 42` (or journal-approved
  Type 1/TrueType output), then rebuild and recheck.
- [ ] **Color-independent distinction — TECHNICAL REVISION.** In the payload
  alignment plot, the two payload-aware curves are distinguished mainly by
  color.  Give them distinct line styles and/or markers so the result remains
  unambiguous in grayscale and for color-vision deficiency.
- [x] **Captions — PASS.** Captions identify the plotted quantities and state
  that the examples are not material fits.

## 7. Build and archive

- [x] **Current source/PDF synchronization — PASS.** `main.pdf` was rebuilt
  after the final source edits.
- [x] **Clean LaTeX build — PASS.** Tectonic 0.16.9 produces an 18-page PDF
  with no undefined citations, unresolved references, overfull boxes, or
  substantive warnings.
- [x] **Minimal arXiv archive — PASS.** `arxiv-source.zip` contains exactly
  `main.tex`, `main.bbl`, `references.bib`, and the two cited figure PDFs.  ZIP
  integrity passes, and a clean extraction recompiles to 18 pages.
- [x] **No stale evidence in archive — PASS.** The removed inverse-threshold
  figure, TriH/TAMM files, auxiliary files, and dossier notes are excluded.
- [ ] **Paper-directory residue — CLEANUP.**
  `paper/figures/inverse_threshold.pdf` remains beside the cited figures even
  though it is not used.  Remove or move it to prevent accidental manual upload.
- [ ] **Paper-specific reproduction command — CLEANUP.** The README command
  `cp figures/*.pdf paper/figures/` also copies the excluded inverse figure, and
  `analysis/make_figures.py` still regenerates it from TriH/TAMM dossier inputs.
  Replace the wildcard with the two cited filenames or add a paper-only figure
  target.
- [ ] **Public code package — NOT READY.** The project directory is not yet a
  Git repository and has no software license, `CITATION.cff`, or dependency
  specification.  These are not required to verify the PDF, but they are needed
  if the paper advertises an associated reusable code repository.  Add a license,
  a minimal requirements/environment file, a tagged commit, and an immutable
  archive DOI.

## 8. Stale audit-language check

- [x] `README.md` now states that TriH/TAMM calculations are outside the
  manuscript's evidentiary chain.
- [x] `PAPER_BUILD_AUDIT.md` now records 18 pages, 19 citations, 40 passing
  tests, the minimal archive contents, hashes, and a clean archive build.
- [ ] `HOSTILE_REFEREE_REPORT.md` and `PRE_DRAFT_REFEREE.md` contain historical
  language describing older 15/16-page drafts as “current” and discuss removed
  TriH/TAMM content.  Mark them clearly as superseded historical reports or add
  a final author-response header.  Do not upload them to the journal.
- [x] The journal/arXiv package excludes all internal audit files, as it should.

## 9. What must be uploaded

The full research directory is **not** logically required for journal review.
The target journal does require editable manuscript sources at initial
submission.  Upload:

1. `main.pdf`;
2. `main.tex`;
3. `main.bbl` and `references.bib`;
4. `figures/payload_alignment.pdf` and
   `figures/finite_cycle_attenuation.pdf` (after font/accessibility repair);
5. the revised cover letter;
6. any portal declarations, abstract, keywords, MSC codes, and author metadata.

The repository/code archive may be linked as optional reproducibility material.
If linked, it must be public, licensed, versioned, and immutable enough to match
the submitted manuscript.

## 10. Final recommendation

**REVISE, then submit.** The theorem paper is technically buildable,
self-contained, modestly framed, and appropriate for external review.  Do not
submit until the author has completed genuine human verification, supplied the
missing city, resolved the archival URL/data statement, and addressed the
preprint-reference issue.  Regenerating the two figures without Type 3 fonts,
synchronizing the portal abstract, and cleaning stale files should be completed
in the same pre-submission pass.

Even after these repairs, acceptance risk remains material: the exact identity
may be judged an elementary corollary of classical moment-set theory, and the
paper has no source-grounded real multistate chemical application.  Those are
honest editorial risks, not reasons to inflate the claims or force a material
validation that the available data do not support.
