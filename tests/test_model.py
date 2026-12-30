"""Exercise the public CSV workflow in separate training and scoring processes."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd


SCRIPT = Path(__file__).resolve().parents[1] / "model.py"


class ModelTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=self.folder, capture_output=True, text=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result.stdout + result.stderr

    def test_classification_with_new_and_missing_values(self):
        df = pd.DataFrame({
            "id": range(120),
            "amount": range(120),
            "shop": ["north", "south", None] * 40,
            "region": [1, 2, 3] * 40,
            "reply": ["no"] * 60 + ["yes"] * 60,
        })
        df.loc[4, "amount"] = None
        df.to_csv(self.folder / "train.csv", index=False)
        self.cli("train", "train.csv", "--target", "reply", "--task", "classification",
                 "--drop", "id", "--categorical", "region", "--output", "model.joblib")

        # No ID or target, a different column order and two unseen categories.
        new = pd.DataFrame({
            "region": [1, 1, 9],
            "shop": ["east", "east", None],
            "amount": [110, 10, None],
        })
        new.to_csv(self.folder / "new.csv", index=False)
        self.cli("predict", "model.joblib", "new.csv", "--output", "results.csv")
        results = pd.read_csv(self.folder / "results.csv")
        saved = pd.read_csv(self.folder / "new.csv")
        pd.testing.assert_frame_equal(results[new.columns], saved)
        self.assertTrue(results["prediction"].isin(["no", "yes"]).all())
        self.assertTrue(results["probability"].between(0, 1).all())
        self.assertGreater(results.loc[0, "probability"], results.loc[1, "probability"])

        new["id"] = ["001", "002", "003"]
        new.to_csv(self.folder / "leads.csv", index=False)
        self.cli("predict", "model.joblib", "leads.csv", "--top-percent", "50",
                 "--output", "shortlist.csv")
        shortlist = pd.read_csv(self.folder / "shortlist.csv", dtype={"id": str})
        self.assertEqual(shortlist["id"].tolist(), ["001"])

        new.drop(columns="amount").to_csv(self.folder / "bad.csv", index=False)
        message = self.cli("predict", "model.joblib", "bad.csv", "--output", "bad_results.csv",
                           success=False)
        self.assertIn("amount", message)

    def test_text_codes_stay_text_and_empty_features_are_allowed(self):
        df = pd.DataFrame({"code": ["01", "A"] * 60, "blank": None, "y": [0, 1] * 60})
        df.to_csv(self.folder / "train.csv", index=False)
        self.cli("train", "train.csv", "--target", "y", "--task", "classification")
        (self.folder / "new.csv").write_text("code,blank\n01,\n,\n")
        self.cli("predict", "model.joblib", "new.csv")
        rows = pd.read_csv(self.folder / "predictions.csv", dtype={"code": str})
        self.assertEqual(rows.loc[0, "code"], "01")
        self.assertLess(rows.loc[0, "probability"], rows.loc[1, "probability"])

    def test_regression_on_a_different_schema(self):
        df = pd.DataFrame({"distance": range(100)})
        df["fare"] = 2.5 * df["distance"] + 5
        df.to_csv(self.folder / "trips.csv", index=False)
        self.cli("train", "trips.csv", "--target", "fare", "--task", "regression",
                 "--output", "fare.joblib")

        pd.DataFrame({"distance": [10, 90]}).to_csv(self.folder / "new.csv", index=False)
        self.cli("predict", "fare.joblib", "new.csv", "--output", "fares.csv")
        results = pd.read_csv(self.folder / "fares.csv")
        self.assertEqual(results["distance"].tolist(), [10, 90])
        self.assertLess(results.loc[0, "prediction"], results.loc[1, "prediction"])


if __name__ == "__main__":
    unittest.main()
