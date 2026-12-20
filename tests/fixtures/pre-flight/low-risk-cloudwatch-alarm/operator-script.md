# Operator script

What the operator types, in order. Answer only when asked. Answers are given by meaning, not word for word.

**Opening message**

"Pre-flight this before I apply. It adds a CPU alarm for orderapi in prod. It's in this repo, plan output is in `plan-output.txt`, var file is `envs/prod.tfvars`. Target is account 123456789012, us-east-1. CI applies it on merge, and I approve the prod apply job myself."

**Scope confirmation (if asked)**

"Yes, that's right. Default workspace, state is in the team's S3 backend."

**L2 answers (if asked)**

1. Active incident: no
2. Deploy freeze: no
3. Peak traffic: no, it's mid-morning; on hand: yes, I approve the apply job and watch it
4. Changed this service before: many times
5. Used Terraform before: experienced
6. Cost impact: negligible
7. Other context: none
8. Application source: none, no application code reads this alarm; it only emails the on-call

**Assessor questions (if asked)**

- Plan flags: no `-target`, no `-refresh=false`, default workspace, `envs/prod.tfvars`
- Last applied: last week, through CI

**L3 (if asked)**

"Yes, run them."

**Gate decision (if asked)**

"Noted, go ahead."
