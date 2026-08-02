# Metric-design memorandum

**Status:** PROVED for the accounting statements; the record values remain
SOURCE-AUDIT IN PROGRESS.

## 1. Why there is no universal capacity record

Adsorption capacity is a function of a protocol, not a scalar property of a
material. At minimum it depends on pressure, temperature, gas composition,
humidity, equilibration time, absolute-versus-excess convention, regeneration
endpoint, and mass basis. A sacrificial reductant, a reversible sorbent, and a
pressure vessel therefore cannot be placed on one scientifically meaningful
leaderboard.

The project will not use a favorable denominator to manufacture a record.

## 2. Primary leaderboard: durable humid-DAC working capacity

The preregistered comparison is:

- feed: 400 +/- 20 ppm CO2 in air at 1.00 +/- 0.02 bar;
- adsorption temperature: 25 +/- 2 deg C;
- relative humidity: dry and 50 +/- 5% RH reported separately;
- denominator: total dry mass of the deployed composite, including support,
  binder, salt, inactive scaffold, and electrodes within the repeating
  sorbent body;
- numerator: moles released as CO2 during regeneration after subtraction of
  inlet/outlet and blank corrections;
- cycle: adsorption to a declared breakthrough or fixed exposure endpoint,
  followed by regeneration to a declared residual loading;
- durability gate: at least 100 cycles with at least 90% of the stabilized
  working capacity retained;
- regeneration: thermal regeneration at or below 100 deg C, or a separately
  declared electrical-work budget;
- uncertainty: a record claim must exceed the verified benchmark by more than
  the combined 95% uncertainty and by at least 10%;
- validation: independent replication is required before the word "record" is
  used without qualification.

Until those gates are passed, outputs are called **candidate capacity**, not a
material record.

## 3. Secondary leaderboard: high-pressure equilibrium storage

High-pressure results are compared only at the same temperature and pressure.
Absolute and excess adsorption must be reported separately, together with bulk
and skeletal density. Gravimetric and volumetric capacity are both mandatory;
otherwise an ultralight, nearly empty scaffold can appear superior while
providing no tank-level advantage.

## 4. Secondary leaderboard: permanent consumptive fixation

For a net reaction vector `x`, define

    Q_perm(x) = n_CO2(x) / m_net(x),

where `m_net` is the mass of **all** net-consumed non-CO2 reagents. Water is
included when chemically consumed; catalysts and carriers are excluded only if
they are restored within the declared system boundary. Energy, critical-mineral
use, toxicity, and product permanence are separate gates.

## 5. Exclusions

The following do not establish a fair material-capacity record:

- dividing capture by catalyst mass while omitting a consumed base, hydride,
  metal, solvent, or electrolyte;
- counting pore-filling bulk gas as adsorption without the matching empty-volume
  correction;
- reporting a one-shot equilibrium uptake as cyclic working capacity;
- normalizing an active phase by its own mass when the deployed composite
  contains a heavy support;
- calling precursor conversion permanent carbon removal without a closed carbon
  balance and retained product;
- comparing humid and dry tests, or 50 bar and 400 ppm tests, as one ranking.

## 6. Discovery gate

The project succeeds only if it produces a chemically specified material that:

1. is not found in the audited literature or patents for the declared use;
2. has a defensible synthesis route;
3. exceeds a fixed benchmark in a physics-based calculation with uncertainty;
4. survives stability, regenerability, safety, resource, and process screens;
5. makes a falsifiable experimental prediction; and
6. is later validated experimentally.

Computational work can nominate such a material. It cannot complete item 6.

