# Case record: <slug>

A case record is one short summary of a finished investigation. It lives at `<output root>/cases/<YYYY-MM-DD>-<slug>.md` and is written in the record phase only after the operator approves the diff. A written case record puts the front-matter lines below between `---` markers at the top of the file, one value per line, so later runs can grep the front matter.
Keep the body to one screen. Labels are `Confirmed`, `Likely` or `Assumed`; the front-matter `label` is the label of the path conclusion.
Redaction applies: no secrets, no personal data of real users (hash or country code plus up to 4 digits), no credential identifiers beyond their last 4 characters, no attacker strings. Attacker infrastructure is never copied: `iocs_ref` points at the ledger's `## IOCs`. Use generic role words in `flow` and `layers`, not product names.
A case record is a lead for later runs, never evidence. History greps read the front matter only.
Delete the guidance lines when you copy the file; keep the headings exactly as written, except `## Behaviour vocabulary`, which is a reference for the `behaviours` key and is NOT copied into a written record (so its terms never match a grep over case bodies).

```yaml
id: <date>-<slug>
date: <YYYY-MM-DD>
env: <environment>
flow: <the business flow or resource abused, generic words>
behaviours: [<terms from the vocabulary below>]
layers: [<roles on the path>]
path: <one line: the route the activity took>
layer_classes: [<role>:<K1|K2|K3|K4>, ...]
label: <Confirmed|Likely|Assumed>   # of the path conclusion
window_utc: <start>/<end>
iocs_ref: runs/<run>/ledger.md#iocs   # never inline
run: runs/<run directory>
```

## What happened

<Two or three sentences: the activity, the impact in one number, the window.>

## Path

<The route through the layers, each step with its label.>

## What decided it

<The one or two results that settled the path conclusion, by query ID.>

## Dead ends

<Hypotheses ruled out, each with the refuting result in a line. One line per suspected-injection finding: source (system, field or page, UTC time) · sha256 of the string · neutral description that reuses no distinctive word of the string. Never the string itself.>

## Follow-ups

<Fixes proposed and who owns them; anything still open.>

## Behaviour vocabulary

Reference for the front-matter `behaviours` key. Do not copy this section into a written case record.

`behaviours` takes terms from this list only:

`cost-inflation, credential-misuse, scraping, account-takeover, data-access, config-tampering, other`

- `cost-inflation`: activity whose purpose or effect is to run up a metered or billed cost.
- `credential-misuse`: a valid credential (key, token, session) used by someone other than its owner or beyond its purpose.
- `scraping`: automated bulk collection of content or records that the flow serves to ordinary users.
- `account-takeover`: control of a user account taken by someone who is not its owner.
- `data-access`: access to data through a broken authorization path, without a misused credential.
- `config-tampering`: an unauthorized change to a configuration, rule or setting.
- `other`: none of the above fits; say what in `## What happened`.

Selection rule: pick the term(s) for what the actor did. A consequence of that behaviour does not add a term. For example, reading data with a misused valid credential is `credential-misuse` alone.
