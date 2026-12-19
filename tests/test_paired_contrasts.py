"""End-to-end checks for the optional CSV helper."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "result-analysis"
SCRIPT = ROOT / "scripts" / "paired_contrasts.py"
EXAMPLE = ROOT / "examples" / "streaming-synthetic.csv"


class ContrastTest(unittest.TestCase):
    def run_cli(self, rows=None, direction="lower", interaction=(), valid=True):
        with tempfile.TemporaryDirectory() as folder:
            path = EXAMPLE
            if rows is not None:
                path = Path(folder) / "runs.csv"
                path.write_text("setting,unit,method,value\n" + rows, encoding="utf-8")
            args = [sys.executable, str(SCRIPT), str(path), "--baseline", "base",
                    "--candidate", "rerank", "--direction", direction]
            if interaction:
                args.extend(["--interaction", *interaction])
            run = subprocess.run(args, text=True, capture_output=True)
            if valid:
                self.assertEqual(run.returncode, 0, run.stderr)
                return json.loads(run.stdout)
            self.assertEqual(run.returncode, 2)
            self.assertEqual(run.stdout, "")
            return run.stderr

    def test_reversal(self):
        report = self.run_cli(interaction=("locked", "editable"))
        self.assertEqual(report["settings"]["locked"]["mean_gain"], -0.4)
        self.assertEqual(report["settings"]["locked"]["positive"], 1)
        self.assertEqual(report["settings"]["editable"]["mean_gain"], 1.5)
        self.assertEqual(report["interaction"]["mean_gain"], 1.9)
        self.assertAlmostEqual(report["interaction"]["sample_sd"], 0.53541261347)
        self.assertEqual(report["interaction"]["by_unit"]["S2"], 1.2)

    def test_higher_direction_and_shuffled_rows(self):
        rows = "X,a,rerank,4\nX,b,base,5\nX,b,rerank,5\nX,a,base,3\n"
        group = self.run_cli(rows, "higher")["settings"]["X"]
        self.assertEqual(group["mean_gain"], 0.5)
        self.assertEqual(group["zero"], 1)

    def test_different_units_and_single_pair(self):
        rows = "X,a,base,3\nX,a,rerank,2\nY,b,base,1\nY,b,rerank,4\n"
        self.assertIsNone(self.run_cli(rows)["settings"]["X"]["sample_sd"])
        self.assertIn("identical unit", self.run_cli(rows, interaction=("X", "Y"), valid=False))

    def test_corrected_cases_can_hide_more_new_errors(self):
        rows = []
        for group, counts in [("short", (520, 96, 32, 152)), ("long", (100, 28, 40, 32))]:
            for (before, after), count in zip([(1, 1), (0, 1), (1, 0), (0, 0)], counts):
                for _ in range(count):
                    unit = len(rows)
                    rows.extend([f"{group},{unit},base,{before}\n",
                                 f"{group},{unit},rerank,{after}\n"])
        groups = self.run_cli("".join(rows), "higher")["settings"]
        short, long = groups["short"], groups["long"]
        self.assertGreater(long["positive"] / long["n"], short["positive"] / short["n"])
        self.assertEqual(short["mean_gain"], 0.08)
        self.assertEqual(long["mean_gain"], -0.06)
        self.assertEqual(sum(g["positive"] - g["negative"] for g in groups.values()), 52)

    def test_interaction_changes_sign_when_order_is_reversed(self):
        report = self.run_cli(interaction=("editable", "locked"))
        self.assertEqual(report["interaction"]["mean_gain"], -1.9)
        self.assertEqual(report["interaction"]["negative"], 4)
        self.assertIn("distinct observed", self.run_cli(interaction=("locked", "locked"),
                                                         valid=False))

    def test_incomplete_or_malformed_data_is_not_silently_dropped(self):
        for rows, reason in [
            ("", "no observations"),
            ("X,a,base,1\n", "incomplete"),
            ("X,a,base,1\nX,a,base,2\n", "duplicate"),
            ("X,a,base,NaN\n", "non-finite"),
            ("X,a,rerank,inf\n", "non-finite"),
            ("X,a,base,?\n", "invalid"),
            ("X,a,base,1,2\n", "extra"),
            ("X,a,other,2\n", "unexpected method"),
        ]:
            with self.subTest(rows=rows):
                self.assertIn(reason, self.run_cli(rows, valid=False))


if __name__ == "__main__":
    unittest.main()
