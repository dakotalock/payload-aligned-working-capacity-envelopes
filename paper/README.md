# Manuscript build

## Paper

**Exact Payload-Aligned Working-Capacity Envelopes for Finite-State
Exponential-Tilt Adsorption Models**

Author: Dakota Rain Lock, Independent Researcher, Denver, Colorado, USA.

The manuscript is a theoretical exclusion and inverse-design paper. It does
not report discovery, synthesis, or experimental validation of a carbon-capture
material.

## Build

From this directory:

```bash
/home/dakot/.local/bin/tectonic --keep-intermediates --keep-logs main.tex
```

Portable alternatives are Tectonic on `main.tex`, or a conventional
LaTeX--BibTeX build. Expected output: `main.pdf` and `main.bbl`.

## Reproduce computations

From the project root:

```bash
python3 -m unittest discover -s certification/tests -v
python3 -m unittest discover -s analysis/tests -v
.chem-env/bin/python -m unittest discover -s design/tests -v
.chem-env/bin/python -m unittest discover -s quantum/tests -v
python3 -m certification.run_candidate_certificates
python3 analysis/run_protocol_cases.py
.chem-env/bin/python analysis/make_figures.py
cp figures/payload_alignment.pdf paper/figures/
cp figures/finite_cycle_attenuation.pdf paper/figures/
```

The `.chem-env` path records the local reproducibility environment. Standard
Python with NumPy and Matplotlib is sufficient for the displayed figures; the
certificate code itself uses only the standard library. The wider research
script also creates an exploratory inverse-threshold figure, but that figure
is deliberately excluded from this manuscript and its source archive.

## Submission package

For journal review, upload:

- `main.pdf` as the manuscript;
- `cover_letter.md` after converting or pasting it into the portal;
- `highlights.txt` only if the journal requests highlights;
- `main.tex`, `main.bbl`, `references.bib`, and `figures/*.pdf` if source files
  are requested.

`arxiv-source.zip` contains only the source files required to compile the
paper. The full repository is optional reproducibility material and is not a
logical dependency of the manuscript.

Public repository:
`https://github.com/dakotalock/payload-aligned-working-capacity-envelopes`

## Recommended venues

Primary: *Adsorption* (Journal of the International Adsorption Society).

Fallbacks: *Applied Mathematics and Computation*; *Journal of Mathematical
Chemistry* when the author's existing submission there is no longer active.

## Human review questions

1. Has the exact payload-aligned finite-state identity appeared under a robust
   Bayes, fractional-moment, covariance, or exponential-family terminology not
   found in the audit?
2. Is the adsorption mapping chemically useful enough for the target journal
   without a phase-resolved experimental state table?
3. Are the full-support and exhaustive-state assumptions sufficiently visible?
4. Has the final edited N5 article changed any value or protocol detail from
   the unedited version audited here?

The exploratory TriH and TAMM calculations were removed from the manuscript.
They remain in the wider research dossier but are not part of the paper's
evidentiary chain or source archive.
