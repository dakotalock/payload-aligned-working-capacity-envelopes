# Paper build audit

## Build identity

- Manuscript: `main.tex`
- Output: `main.pdf`
- Final title: *Exact Payload-Aligned Working-Capacity Envelopes for
  Finite-State Exponential-Tilt Adsorption Models*
- Author: Dakota Rain Lock
- Build command:
  `/home/dakot/.local/bin/tectonic --keep-intermediates --keep-logs main.tex`
- Compiler: Tectonic 0.16.9
- Bibliography engine: BibTeX invoked automatically by Tectonic
- Page count: 18
- Figures: 2 vector PDF figures
- Tables: 5, including all six N5 empirical observations
- Fitted parameters: 0
- Cited bibliography entries: 18

## Clean-build status

- Undefined citations: 0
- Undefined references: 0
- Overfull boxes: 0
- Underfull-box warnings: 1 (a non-substantive line-break warning in the
  Gr\"uss bibliography entry)
- Other LaTeX warnings: 0
- Missing source files: 0
- Absolute paths inside manuscript source: 0
- Clean build from `arxiv-source.zip`: passed; 18 pages and no unresolved
  references

## Test status

- Certification tests: 32 passed
- Analysis tests: 3 passed
- Descriptor-screen tests: 3 passed
- Quantum table/accounting tests: 2 passed
- Total: 40 passed

The exploratory quantum calculations are explicitly non-evidentiary and are
not included in the manuscript or arXiv source package.

## Source archive

`arxiv-source.zip` contains exactly:

- `main.tex`
- `main.bbl`
- `references.bib`
- `figures/payload_alignment.pdf`
- `figures/finite_cycle_attenuation.pdf`

The stale exploratory inverse-threshold figure and all dossier notes are
excluded.  Archive SHA-256:
`f4c01282c523994128fcc4a19777dde992325f929a0dfd1dc466fae3023aecb2`.

Final manuscript SHA-256:
`772497cdc91289846deffc4c73a6bdf88012015e6125984ab56a9d3b0e2de572`.

## Logical self-containment

- Every theorem and proof is in `main.tex`.
- Every parameter needed for every figure is printed in the appendices.
- Every empirical observation used in the paper is printed in the N5 table.
- No spreadsheet, hidden script, or unpublished companion paper is required.
- Code is a reproducibility convenience, not a logical dependency.

## Remaining pre-submission actions

1. Obtain human specialist review of the exact finite-state identity and
   prior-art boundary.
2. Recheck the final edited version of Shen et al. because the checked article
   was explicitly marked unedited.
3. Confirm the target journal's current AI policy at the moment of submission.
