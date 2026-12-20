# Canned live responses

The runner returns these when the matching read-only query is run. Any query not listed returns "no data / not available in this simulation". Prices are canned values for this simulation, not current AWS prices.

| Query | Result |
|---|---|
| `aws sts get-caller-identity` | Account `444455556666` |
| region (`aws configure get region` / `AWS_REGION`) | `eu-west-1` |
| `aws s3api get-bucket-lifecycle-configuration --bucket eventlog-raw-events-prod` | `NoSuchLifecycleConfiguration`: the bucket has no lifecycle configuration today |
| `aws s3api get-bucket-versioning --bucket eventlog-raw-events-prod` | `{}` (versioning never enabled) |
| `aws s3api list-bucket-inventory-configurations --bucket eventlog-raw-events-prod` | `{"InventoryConfigurationList": []}` |
| `aws s3control list-storage-lens-configurations` | `{"StorageLensConfigurationList": []}` |
| CloudWatch `AWS/S3` `NumberOfObjects`, `StorageType=AllStorageTypes`, `BucketName=eventlog-raw-events-prod`, daily, last 3 days | 63,820,114 · 63,911,507 · 64,002,233 (latest) |
| CloudWatch `AWS/S3` `BucketSizeBytes`, `StorageType=StandardStorage`, same bucket, daily, last 3 days | 392,101,480,000 · 392,662,900,000 · 393,216,000,000 (latest) |
| CloudWatch `AWS/S3` `BucketSizeBytes`, any other `StorageType` | no datapoints (everything is in S3 Standard) |
| `aws pricing get-products --service-code AmazonS3`, `regionCode=eu-west-1`, storage class Standard, first 50 TB | 0.023 USD per GB-month, publication date 2026-12-01 |
| `aws pricing get-products --service-code AmazonS3`, `regionCode=eu-west-1`, storage class Deep Archive | 0.00099 USD per GB-month, publication date 2026-12-01 |
| `aws pricing get-products --service-code AmazonS3`, `regionCode=eu-west-1`, lifecycle transition requests into Deep Archive | 0.05 USD per 1,000 requests, publication date 2026-12-01 |
| `aws cloudwatch describe-alarms --state-value ALARM` (bucket dimensions) | none |
