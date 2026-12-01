"""Behavior checks for the reusable data preparation and EDA in the notebook."""

from pathlib import Path
import unittest

import nbformat
import numpy as np
import pandas as pd


NOTEBOOK = Path(__file__).resolve().parents[1] / "data_workflow.ipynb"
WINE_ROW = {
    "fixed_acidity": "7.4",
    "volatile_acidity": "0.70",
    "citric_acid": "0",
    "residual_sugar": "1.9",
    "chlorides": "0.076",
    "free_sulfur_dioxide": "11",
    "total_sulfur_dioxide": "34",
    "density": "0.9978",
    "ph": "3.51",
    "sulphates": "0.56",
    "alcohol": "9.4",
    "quality": "5",
}


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Load the notebook's function cells without running its data analysis."""
        notebook = nbformat.read(NOTEBOOK, as_version=4)
        cls.workflow = {"np": np, "pd": pd}
        for cell in notebook.cells:
            if cell.cell_type == "code" and "workflow-functions" in cell.metadata.get("tags", []):
                exec(compile(cell.source, str(NOTEBOOK), "exec"), cls.workflow)

    def function(self, name):
        """Return a workflow function or report that the starter lacks it."""
        function = self.workflow.get(name)
        self.assertTrue(callable(function), f"{name} has not been implemented")
        return function

    def test_normalizes_headers_without_mutating_the_input(self):
        frame = pd.DataFrame({" Volatile  Acidity ": [0.7], "pH": [3.5]})
        normalized = self.function("normalize_column_names")(frame)
        self.assertEqual(normalized.columns.tolist(), ["volatile_acidity", "ph"])
        self.assertEqual(frame.columns.tolist(), [" Volatile  Acidity ", "pH"])
        self.assertEqual(normalized.loc[0, "volatile_acidity"], 0.7)

    def test_rejects_colliding_headers(self):
        frame = pd.DataFrame([[1, 2]], columns=["pH", " ph "])
        with self.assertRaises(ValueError):
            self.function("normalize_column_names")(frame)

    def test_converts_numeric_strings_and_preserves_all_rows(self):
        frame = pd.DataFrame([WINE_ROW, WINE_ROW])
        cleaned = self.function("enforce_numeric_schema")(frame)
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(cleaned["alcohol"].tolist(), [9.4, 9.4])
        self.assertTrue(pd.api.types.is_integer_dtype(cleaned["quality"]))
        self.assertEqual(frame.loc[0, "alcohol"], "9.4")

    def test_rejects_missing_columns(self):
        frame = pd.DataFrame([WINE_ROW]).drop(columns="volatile_acidity")
        with self.assertRaises(ValueError):
            self.function("enforce_numeric_schema")(frame)

    def test_rejects_invalid_measurements(self):
        for value in ("unknown", None, np.inf):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.function("enforce_numeric_schema")(pd.DataFrame([WINE_ROW | {"alcohol": value}]))

    def test_rejects_fractional_or_out_of_range_scores(self):
        for value in ("5.5", "-1", "11"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.function("enforce_numeric_schema")(pd.DataFrame([WINE_ROW | {"quality": value}]))

    def test_summarizes_group_size_and_quartiles_by_ordered_score(self):
        frame = pd.DataFrame({
            "quality": [7, 5, 7, 5, 5],
            "alcohol": [10.0, 8.0, 12.0, 10.0, 14.0],
            "volatile_acidity": [0.2, 0.4, 0.4, 0.6, 0.8],
        })
        summary = self.function("summarize_by_quality")(frame)
        self.assertEqual(summary.index.tolist(), [5, 7])
        self.assertEqual(summary["count"].tolist(), [3, 2])
        self.assertEqual(summary.loc[5, ["alcohol_q1", "alcohol_median", "alcohol_q3"]].tolist(),
                         [9.0, 10.0, 12.0])
        self.assertAlmostEqual(summary.loc[7, "volatile_acidity_median"], 0.3)


if __name__ == "__main__":
    unittest.main()
