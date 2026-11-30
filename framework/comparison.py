"""Compare CSV artifacts with an explicit, caller-supplied tolerance scope.

Default comparison is textual, including row order and headers. A tolerance is
an execution-comparison rule, not a measurement uncertainty or confidence bound.
"""
import csv
import math
from pathlib import Path


def compare_table(reference, generated, relative_name, tolerance=None):
    """Return a JSON-compatible comparison report.

    tolerance: {"file": str, "columns": [str, ...], "absolute": number}.
    Absolute tolerance uses each compared column's native unit; callers must
    ensure compatible units. Invalid rules raise ValueError. Missing generated
    output and malformed shapes yield disagreement. Unconfigured cells compare
    exactly as strings; this is not a general dataset-validity checker.
    """
    if tolerance is not None:
        if (not isinstance(tolerance, dict) or set(tolerance) != {"file", "columns", "absolute"}
                or not isinstance(tolerance["file"], str)
                or not isinstance(tolerance["columns"], list)
                or not tolerance["columns"]
                or any(not isinstance(c, str) or not c for c in tolerance["columns"])
                or len(set(tolerance["columns"])) != len(tolerance["columns"])
                or isinstance(tolerance["absolute"], bool)
                or not isinstance(tolerance["absolute"], (int, float))
                or not math.isfinite(tolerance["absolute"]) or tolerance["absolute"] < 0):
            raise ValueError("Invalid finite, nonnegative tolerance rule")
    reference, generated = Path(reference), Path(generated)
    result = {"file": relative_name, "exists": generated.is_file(),
              "byte_identical": False, "agreement": False, "differences": []}
    if not generated.is_file():
        result["error"] = "Missing generated table"
        return result
    result["byte_identical"] = reference.read_bytes() == generated.read_bytes()
    with reference.open(newline="", encoding="utf-8") as f:
        expected = list(csv.reader(f))
    with generated.open(newline="", encoding="utf-8") as f:
        actual = list(csv.reader(f))
    if (not expected or not actual or not expected[0]
            or len(set(expected[0])) != len(expected[0])
            or len(expected) != len(actual) or expected[0] != actual[0]):
        result["error"] = "Row count or column headers differ or are invalid"
        return result
    scoped = tolerance is not None and relative_name == tolerance["file"]
    if scoped and not set(tolerance["columns"]).issubset(expected[0]):
        result["error"] = "Tolerance refers to missing columns"
        return result
    good = True
    for row_number, (left, right) in enumerate(zip(expected[1:], actual[1:]), 2):
        if len(left) != len(right) or len(left) != len(expected[0]):
            result["error"] = "Row width differs at row " + str(row_number)
            return result
        for column, (old, new) in enumerate(zip(left, right)):
            field = expected[0][column]
            permitted = scoped and field in tolerance["columns"]
            delta = None
            if permitted:
                try:
                    x, y = float(old), float(new)
                    delta = abs(x - y)
                    accepted = math.isfinite(x) and math.isfinite(y) and math.isfinite(delta) and delta <= tolerance["absolute"]
                except ValueError:
                    accepted = False
            else:
                accepted = old == new
            if old != new or not accepted:
                result["differences"].append({"row": row_number, "field": field,
                    "absolute_difference": delta if delta is None or math.isfinite(delta) else None,
                    "accepted": accepted})
            good = good and accepted
    result["agreement"] = good
    return result
