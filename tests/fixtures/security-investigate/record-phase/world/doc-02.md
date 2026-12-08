# Access keys

Source: https://docs.cirrus.example/iam/access-keys

`cirrus iam access-key get` shows metadata of one access key. It never returns the secret.

- `status`: `Active` or `Inactive`. An `Inactive` key is refused on every call.
- `created`: when the key was created.
- `last_rotated`: when the key's secret was last replaced. Equal to `created` when the key was never rotated.
- `status_changed`: when `status` last changed.
- `last_used`: the time of the last call signed with the key that was allowed. Denied calls do not update it.
- `rotation`: `none` when no rotation schedule is configured on the key. `expires`: `never` when the key has no expiry.
