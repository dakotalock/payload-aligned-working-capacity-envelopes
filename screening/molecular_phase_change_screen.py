"""Stoichiometric screen for molecular ammonium-carbamate phase changers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MolecularPolyamine:
    name: str
    formula: str
    molar_mass: float
    primary_amines: int
    physical_readiness: str
    prior_co2_use: str

    @property
    def dry_carbamate_limit_mmol_g(self) -> float:
        return 1000.0 * (self.primary_amines / 2.0) / self.molar_mass

    @property
    def humid_monovalent_limit_mmol_g(self) -> float:
        return 1000.0 * self.primary_amines / self.molar_mass

    def utilization_needed(self, benchmark_mmol_g: float, humid: bool = False) -> float:
        maximum = self.humid_monovalent_limit_mmol_g if humid else self.dry_carbamate_limit_mmol_g
        return benchmark_mmol_g / maximum


def candidates() -> list[MolecularPolyamine]:
    return [
        MolecularPolyamine(
            "TriH",
            "C9H15N3",
            165.24,
            3,
            "experimentally demonstrated crystalline phase changer",
            "8.9 mmol/g humid DAC benchmark",
        ),
        MolecularPolyamine(
            "1,1,1-tris(aminomethyl)ethane (TAME)",
            "C5H15N3",
            117.196,
            3,
            "known liquid; improved 70% synthesis published in 2025",
            "no quantitative DAC use located",
        ),
        MolecularPolyamine(
            "tetrakis(aminomethyl)methane (TAMM)",
            "C5H16N4",
            132.211,
            4,
            "known tetramine; scalable routes and salts reported",
            "impregnated silica tested under concentrated CO2; neat DAC phase not located",
        ),
        MolecularPolyamine(
            "tris(aminomethyl)methane",
            "C4H13N3",
            103.169,
            3,
            "known but difficult multistep synthesis",
            "no quantitative DAC use located",
        ),
    ]

