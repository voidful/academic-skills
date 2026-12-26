"""Report descriptive, equally weighted paired differences for one metric per CSV."""
import argparse
import csv
import json
import statistics
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

COLUMNS = ("setting", "unit", "method", "value")


def read_pairs(path, baseline, candidate):
    if not baseline or not candidate or baseline == candidate:
        raise ValueError("specify two distinct methods")
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, strict=True)
        if sorted(rows.fieldnames or []) != sorted(COLUMNS):
            raise ValueError("expected exactly: " + ",".join(COLUMNS))
        for row in rows:
            if None in row or any(not (v or "").strip() for v in row.values()):
                raise ValueError(f"line {rows.line_num}: missing or extra field")
            setting, unit, method, raw = (row[key].strip() for key in COLUMNS)
            if method not in (baseline, candidate):
                raise ValueError(f"line {rows.line_num}: unexpected method {method!r}")
            pair = groups.setdefault(setting, {}).setdefault(unit, {})
            if method in pair:
                raise ValueError(f"line {rows.line_num}: duplicate {setting}/{unit}/{method}")
            try:
                value = Decimal(raw)
            except InvalidOperation as error:
                raise ValueError(f"line {rows.line_num}: invalid value") from error
            if not value.is_finite():
                raise ValueError(f"line {rows.line_num}: non-finite value")
            pair[method] = value
    if not groups:
        raise ValueError("no observations")
    for setting, units in groups.items():
        missing = [unit for unit, pair in units.items() if len(pair) != 2]
        if missing:
            raise ValueError(f"{setting}: incomplete pairs for {missing}")
    return groups


def leave_one_out(differences):
    """Describe the influence of each paired unit without dropping any observations."""
    if len(differences) < 2:
        return None
    # Sum once, exactly. Removing a very large gain must not lose smaller ones.
    total = sum(Fraction(value) for value in differences.values())
    remaining = {unit: (total - Fraction(value)) / (len(differences) - 1)
                 for unit, value in differences.items()}
    return {
        "min_mean_gain": min(remaining.values()),
        "max_mean_gain": max(remaining.values()),
        "sign_flips": [unit for unit, mean in remaining.items() if mean * total < 0],
        "ties": [unit for unit, mean in remaining.items() if mean == 0],
    }


def summarize(differences):
    values = list(differences.values())
    return {
        "n": len(values),
        "mean_gain": statistics.mean(values),
        "median_gain": statistics.median(values),
        "leave_one_out": leave_one_out(differences),
        "sample_sd": statistics.stdev(values) if len(values) > 1 else None,
        "positive": sum(x > 0 for x in values),
        "zero": values.count(0),
        "negative": sum(x < 0 for x in values),
        "by_unit": differences,
    }


def analyze(path, baseline, candidate, direction, interaction):
    pairs = read_pairs(path, baseline, candidate)
    sign = {"lower": -1, "higher": 1}[direction]
    results = {}
    for setting, units in pairs.items():
        gains = {unit: sign * (pair[candidate] - pair[baseline])
                 for unit, pair in units.items()}
        results[setting] = {
            "baseline_mean": statistics.mean(p[baseline] for p in units.values()),
            "candidate_mean": statistics.mean(p[candidate] for p in units.values()),
            **summarize(gains),
        }
    report = {"baseline": baseline, "candidate": candidate, "better": direction,
              "settings": results}
    if interaction:
        first, second = interaction
        if first == second or first not in results or second not in results:
            raise ValueError("interaction needs two distinct observed settings")
        a, b = results[first]["by_unit"], results[second]["by_unit"]
        if a.keys() != b.keys():
            raise ValueError("interaction requires identical unit IDs across settings")
        report["interaction"] = {
            "gain_difference": f"{second} - {first}",
            **summarize({unit: b[unit] - a[unit] for unit in a}),
        }
    return report


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="CSV header (UTF-8)\nsetting,unit,method,value",
    )
    parser.add_argument("path", type=Path, help="Input CSV. "
                        "Use one row per method for each paired unit. Positive gain favors the candidate.")
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--direction", choices=("lower", "higher"), required=True,
                        help="Which direction of the raw metric is better?")
    parser.add_argument("--interaction", nargs=2, metavar=("X", "Y"),
                        help="Compute gain(Y) minus gain(X) within each unit.")
    try:
        report = analyze(**vars(parser.parse_args()))
        print(json.dumps(report, ensure_ascii=False, indent=2, default=float, allow_nan=False))
    except (ValueError, OSError, csv.Error, ArithmeticError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
