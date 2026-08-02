import csv
import unittest
from collections import defaultdict
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdMolDescriptors


ROOT = Path(__file__).resolve().parents[2]
SPECIES = ROOT / "quantum" / "species.csv"


class SpeciesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with SPECIES.open(encoding="utf-8", newline="") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_every_smiles_is_neutral_and_valid(self):
        for row in self.rows:
            molecule = Chem.MolFromSmiles(row["smiles"])
            self.assertIsNotNone(molecule, row)
            self.assertEqual(Chem.GetFormalCharge(molecule), 0, row)

    def test_product_formula_equals_unloaded_plus_declared_co2(self):
        formulas = defaultdict(dict)
        for row in self.rows:
            molecule = Chem.MolFromSmiles(row["smiles"])
            formulas[row["candidate"]][row["state"]] = rdMolDescriptors.CalcMolFormula(
                molecule
            )

        def counts(smiles):
            molecule = Chem.AddHs(Chem.MolFromSmiles(smiles))
            result = defaultdict(int)
            for atom in molecule.GetAtoms():
                result[atom.GetSymbol()] += 1
            return result

        by_candidate = defaultdict(list)
        for row in self.rows:
            by_candidate[row["candidate"]].append(row)
        for candidate, rows in by_candidate.items():
            unloaded_row = next(row for row in rows if row["state"] == "unloaded")
            unloaded = counts(unloaded_row["smiles"])
            for row in rows:
                number = int(row["co2_count"])
                product = counts(row["smiles"])
                expected = dict(unloaded)
                expected["C"] = expected.get("C", 0) + number
                expected["O"] = expected.get("O", 0) + 2 * number
                expected = {element: value for element, value in expected.items() if value}
                self.assertEqual(dict(product), expected, (candidate, row["state"]))


if __name__ == "__main__":
    unittest.main()
