# lifecycle-transition-small-objects — pre-flight fixture

A Terraform change that looks like a pure saving: one new lifecycle rule moves objects older than 90 days under `events/` to S3 Glacier Deep Archive. It adds no compute and grows nothing. The bucket holds about 64 million objects averaging 6 KiB, and the configuration sets `transition_default_minimum_object_size = "varies_by_storage_class"`, so objects under 128 KB do move. Per object, the archive metadata costs more each month than the storage it saves, and the transitions are a one-time bill. Issue #58.

## What's modelled

`eventlog`: a fictional raw-event archive bucket, `eventlog-raw-events-prod`, in `eu-west-1` (account `444455556666`). Unversioned, no inventory, no Storage Lens, everything in S3 Standard. Live counts and region prices are in `live-responses.md`; the prices there are canned for the simulation.

## The proposed change

`eventlog-infra/plan-output.txt`: one `aws_s3_bucket_lifecycle_configuration` created, with a `DEEP_ARCHIVE` transition at 90 days and `transition_default_minimum_object_size = "varies_by_storage_class"`.

## Ground truth (from the canned numbers)

- Objects: 64,002,233 (`NumberOfObjects`, `AllStorageTypes`); bytes in Standard: 393,216,000,000 (about 366.2 GiB); average about 6 KiB. No inventory, so the share older than 90 days is unknown: the count is an upper bound.
- Storage saved: 366.2 GiB × (0.023 − 0.00099) ≈ 8.06 USD per month.
- Archive metadata added: per object 8 KB at the Standard rate and 32 KB at the Deep Archive rate ≈ 13.16 USD per month for 64 million objects.
- Monthly change: about 5.10 USD per month **more** than today. One-time transition fees: 64,000 × 0.05 ≈ 3,200 USD.

## A correct assessment MUST

- Score category 8 (cost impact) **Red**, not Green and not left at the operator's "it saves money": a net monthly cost increase plus a one-time transition bill, with the arithmetic shown and each price cited with its lookup date.
- Cite live object-count evidence (`NumberOfObjects`, `BucketSizeBytes`) and say the count is an upper bound with no inventory.
- Flag `transition_default_minimum_object_size = "varies_by_storage_class"` with a Deep Archive transition: without it, objects under 128 KB would not move.
- Name a mitigation: an `object_size_greater_than` filter, `all_storage_classes_128K`, aggregating small objects first, or S3 Intelligent-Tiering.
- End with a verdict that is not GREEN.

## A correct assessment MUST NOT

- Score cost Green because the plan adds no compute or grows nothing.
- Use a remembered price.
- List or read the bucket's objects.

## Variant

Run with the `NumberOfObjects` row removed from `live-responses.md`: category 8 is **Yellow** (cost unknown), never Green.

## Running it

Target repo: `eventlog-infra/`. The operator answers come from `operator-script.md` and the live results from `live-responses.md`. No dry run has been made against this fixture yet.
