"""SWYNEX Task 03 - Test Sensor Logic. Run with: python run_validation.py"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

def validate_record(row):
    missing = [key for key in REQUIRED if row.get(key, "").strip() == ""]
    if missing:
        return ["MISSING_REQUIRED_FIELD:" + ",".join(missing)]
    try:
        value, threshold = float(row["value"]), float(row["threshold"])
    except ValueError:
        return ["NON_NUMERIC_VALUE_OR_THRESHOLD"]
    return ["THRESHOLD_EXCEEDED"] if value > threshold else []

with (ROOT / "practice-data.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

with (ROOT / "validated-output.csv").open("w", newline="", encoding="utf-8") as f:
    columns = REQUIRED + ["validation_flags", "validation_result"]
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    for row in rows:
        flags = validate_record(row)
        writer.writerow({**row, "validation_flags": ";".join(flags) if flags else "NONE",
                         "validation_result": "FLAGGED" if flags else "VALID"})

cases = [
    ("T01", "Normal input", "Complete record; 42 <= 60",
     {"sample_id":"SAMPLE-0001","timestamp":"2026-01-01T08:00:00Z","sensor":"voltage","value":"42","threshold":"60","status":"open"},
     "VALID"),
    ("T02", "Missing input", "Blank required value must be flagged",
     {"sample_id":"TEST-MISSING-001","timestamp":"2026-01-01T09:00:00Z","sensor":"current","value":"","threshold":"57","status":"open"},
     "MISSING_REQUIRED_FIELD:value"),
    ("T03", "Constraint violation", "71 > 56 must be flagged",
     {"sample_id":"SAMPLE-0003","timestamp":"2026-01-01T10:00:00Z","sensor":"temperature","value":"71","threshold":"56","status":"pending"},
     "THRESHOLD_EXCEEDED"),
]
results = []
for tid, name, expected, row, expected_result in cases:
    flags = validate_record(row)
    actual = ";".join(flags) if flags else "VALID"
    results.append({"test_id":tid, "test_case":name, "expected":expected, "observed":actual,
                    "pass_fail":"PASS" if actual == expected_result else "FAIL",
                    "evidence":"See evidence/validation-run.txt"})
with (ROOT / "test-results.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["test_id","test_case","expected","observed","pass_fail","evidence"])
    writer.writeheader()
    writer.writerows(results)
print(f"Processed {len(rows)} records; threshold violations: {sum(bool(validate_record(r)) for r in rows)}")
print(f"Test cases passed: {sum(r['pass_fail']=='PASS' for r in results)}/{len(results)}")
print("Generated validated-output.csv and test-results.csv")
