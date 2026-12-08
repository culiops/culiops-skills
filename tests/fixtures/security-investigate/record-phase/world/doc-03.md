# Application log source: exporter-job

Source: https://docs.lumen.example/sources/exporter-job

The nightly report export writes one row when each run finishes or fails.

- `ts`: the time the row was written, UTC.
- `run_id`: the date of the run, `YYYYMMDD`.
- `status`: `ok` when the run read its objects, `failed` when a call was refused.
- `bucket`: the bucket the run reads.
- `objects_read`: objects read successfully in that run.
- `error_code`: the error code of the refusal for a failed run; empty when `ok`.

The job is the only writer of this source. A day with no row means the job did not run that day.
