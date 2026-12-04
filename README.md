# Record Carbon-Capture Material Discovery

This project is a proof, screening, and falsification program. It does **not**
currently claim discovery of a record material.

The phrase "captures more carbon than any known material" is not meaningful
until temperature, pressure, feed composition, humidity, reversibility,
regeneration, cycle count, and the mass denominator are fixed. This project
therefore separates three leaderboards:

1. direct-air-capture (DAC) cyclic working capacity;
2. equilibrium high-pressure storage capacity; and
3. permanent consumptive fixation normalized by every net-consumed non-CO2
   input.

The primary target is a durable humid-DAC material at 400 ppm CO2. A material
is only a **computational candidate** until synthesized and independently
measured under the preregistered protocol in `METRIC_DESIGN_MEMO.md`.


## Research credit

**GPT-5.6 Sol (OpenAI)** was the model behind the original research and manuscript development, as recorded by project lead Dakota Rain Lock. Dakota conceived and directed the project and is the named author. This model credit supplements the manuscript’s existing ChatGPT and Codex disclosure; it does not change the author byline or archived manuscript.

## Reproduce the initial screen

```bash
python3 -m unittest discover -s screening/tests -v
python3 screening/run_screen.py
```

The screen is stoichiometric and accounting-based. It cannot establish
kinetics, equilibrium at 400 ppm, regenerability, safety, or synthesis.

## Journal manuscript

The strongest paper-ready result is in `paper/`:

> *Exact Payload-Aligned Working-Capacity Envelopes for Finite-State
> Exponential-Tilt Adsorption Models*

It proves an exact payload-resolved upper envelope for finite exponential-tilt
state models, an exact one-skeleton reduction for polytopally constrained
baselines, a measured-baseline uncertainty bound, a protocol-set exclusion
formula, and a restricted scalar cycle corollary. It does **not** claim a new
material or experimental record. See `paper/README.md` for build and submission
instructions. The current journal target is *Adsorption*.
