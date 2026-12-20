# SWYNEX Task 03 – Test Sensor Logic

## Objective
Test the supplied practice sensor dataset for missing required inputs and readings that exceed their thresholds.

## Files
- `practice-data.csv` – original 24-record practice dataset.
- `data-dictionary.csv` – field descriptions.
- `validation-template.csv` – blank test template.
- `validation-template-completed.csv` – completed test template.
- `test-results.csv` – expected and observed test outcomes.
- `validated-output.csv` – input records with validation flags.
- `run_validation.py` – reproducible Python validation script.
- `evidence/` – run log, assumptions, and synthetic missing-value example.

## Fields
`sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`.

## Rules and assumptions
1. All six fields are required.
2. A blank required field is flagged; no default value is inserted.
3. `value` and `threshold` must be numeric.
4. For this exercise only, `threshold` is treated as an upper limit. A record is flagged when `value > threshold`.
5. Equality to threshold is allowed.
6. No physical sensor ranges or units are invented because none are defined in the supplied task data.
7. The supplied status is preserved and not inferred from the reading.
8. The missing-value test uses a separate synthetic record; the original data is not modified.

## Test cases
- T01: SAMPLE-0001, value 42 and threshold 60 – expected VALID.
- T02: synthetic TEST-MISSING-001 with blank value – expected MISSING_REQUIRED_FIELD.
- T03: SAMPLE-0003, value 71 and threshold 56 – expected THRESHOLD_EXCEEDED.

A PASS means the validation code produced the expected behaviour. It does not mean a flagged record is itself valid.

## Dataset summary
The supplied dataset contains 24 records. All six fields are populated in the original records. Thirteen readings exceed their corresponding thresholds under the upper-limit assumption.

## Run
Requires Python 3; no third-party packages are needed.

```bash
python run_validation.py
```

The script regenerates `validated-output.csv` and `test-results.csv`.

## Limitations
The task data does not specify physical minimum/maximum ranges, sensor units, calibration tolerances, timestamp-order rules, or status-transition rules. This is a practice validation exercise, not a production monitoring system.
