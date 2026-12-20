# Assumptions and limitations

- All six fields are treated as required.
- The threshold is treated as an upper limit for this exercise.
- Only `value > threshold` is flagged; equality is allowed.
- The missing-value example is synthetic and is not added to the original dataset.
- Supplied status values are preserved.
- No physical sensor limits or units are assumed because the task data does not define them.
- A consecutive sequence among supplied IDs does not prove that no records were omitted outside this file.
