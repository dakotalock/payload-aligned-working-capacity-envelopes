# Data provenance audit

## N5-dGA humidity table

- **Primary article:** Yao Shen et al., “Proton trap engineered electric swing
  adsorption for scalable and cost-effective direct air capture,” *Nature
  Communications* (2026), DOI `10.1038/s41467-026-75916-7`.
- **Status when checked:** published 21 July 2026 as an unedited early version;
  the final edited version must be rechecked before submission.
- **Official source data:** Springer Nature source-data workbook linked from
  the article page:
  `https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-75916-7/MediaObjects/41467_2026_75916_MOESM3_ESM.xlsx`.
- **License:** article and source data are stated on the official page to be
  licensed under CC BY 4.0.
- **Workbook location:** sheet `Figure 3`, cells G4:H9 contain the six raw
  displayed uptake values; cells I4:K5 contain the reported summary values.
- **Values transcribed:** dry: 2.82, 2.86, 3.11 mmol/g; humid: 6.24, 6.66,
  6.81 mmol/g.
- **Recalculation:** arithmetic means 2.93 and 6.57 mmol/g; sample standard
  deviations 0.157 and 0.295 mmol/g, printed to two decimal places as 0.16 and
  0.30.
- **Protocol:** 0.065 g N5-dGA; activation at 80 C under dry Ar at 100 mL/min
  for at least 12 h; adsorption at 25 C with 400 ppm CO2 in N2, 1000 mL/min
  inlet, and 0% or 80% RH. Uptake was integrated from breakthrough data.
- **Permitted claim:** reported DAC uptake under the stated adsorption
  protocol and a humidity-associated difference in these six observations.
- **Prohibited claim:** equilibrium capacity, released working capacity,
  true-air performance, mechanistic identification, or theorem validation.

## TriH scalar values — excluded from the revised manuscript

- **Primary article:** Adrian J. Huang et al., *Journal of the American
  Chemical Society* 147 (2025), 10519–10529, DOI
  `10.1021/jacs.4c18643`.
- **Values used:** source-reported maximum dynamic breakthrough uptake 8.9
  mmol/g and theoretical ceiling 9.14 mmol/g.
- **Protocol attached to 8.9:** 400 ppm CO2 in N2, 20 C, 80% RH, 200 sccm.
- **Use:** one inverse arithmetic illustration only.
- **Critical distinction:** 8.9 mmol/g is not treated as released cyclic
  working capacity. The paper separately reports later-cycle recovered amounts
  of approximately 3.3–4.4 mmol/g.

## TAMM arithmetic — excluded from the revised manuscript

- **Empirical dataset:** none.
- **Inputs:** formula C5H16N4; molar mass 132.211 g/mol; explicitly assumed
  two-CO2-per-molecule dry pairwise-carbamate accounting.
- **Output:** conditional stoichiometric benchmark 15.127 mmol/g.
- **Use:** prospective non-exclusion example only.
- **Prior art:** TAMM has been tested after immobilization on porous silica;
  no checked source reports neat TAMM under humid dilute-air conditions.

## Logical dependence

Theorems and proofs use no empirical values. The revised manuscript uses only
the six N5 observations, and only as motivation plus an identifiability
limitation. Removing that table leaves every mathematical result unchanged.
