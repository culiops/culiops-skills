# Operator settings

This file lives at `<output root>/config.md` and is created from this template on the first run. The operator owns it; the skill proposes changes in the record phase and writes nothing until the operator approves.
`timezone:` is an IANA name (for example `Region/City`) and is empty until the operator names one. It is asked once, inside the intake message, when neither this file nor sre-investigate's `environment.md` has one. When the operator named the zone in the run and this file had none, the record phase proposes the `timezone:` item here. A zone read from sre-investigate's file is not copied here, so the two cannot drift.
`caps` limit the log exports the agent runs, in megabytes: per export, per run and per 24 hours. An export that would pass a cap is not run; the run stops and asks the operator.
`severity:` is a neutral four-level default defined by impact. Replace it with your organisation's scale. The skill only suggests a level; the incident owner decides.
Delete the guidance lines when you copy the file.

```yaml
timezone:
caps: {export_mb: 200, run_mb: 1024, day_mb: 2048}
severity:
  SEV1: <a core customer or business flow is being abused at scale, or money, personal data or credentials are being lost right now>
  SEV2: <significant abuse or exposure of one flow, region or tenant, with a workaround or partial control in place>
  SEV3: <minor or contained abuse, or a non-critical flow, with no ongoing loss>
  SEV4: <non-production only, or no impact on customers or money>
```
