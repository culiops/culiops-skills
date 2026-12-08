---
id: 2026-09-14-verify-send-abuse
date: 2026-09-14
env: prod
flow: phone-verification code send (POST /v2/verify/send), SMS to the user's number
behaviours: [cost-inflation]
layers: [edge, WAF, bot defence, application, downstream provider]
path: replayed bot-defence token
layer_classes: [bot-defence:K3]
label: Confirmed
window_utc: 2026-09-14T03:10:00Z/2026-09-14T04:40:00Z
iocs_ref: runs/verify-send-abuse-20260914-0930/ledger.md#iocs
run: runs/verify-send-abuse-20260914-0930
---

## What happened

About 7,000 requests to the phone-verification send route in 90 minutes caused SMS to be sent to numbers outside the usual prefixes; the provider bill rose. Window 2026-09-14 03:10 to 04:40 UTC.

## Path

Requests went through the edge and the WAF (Confirmed). The bot defence scored them and judged them legitimate because each carried a valid, recently issued token (Confirmed). The application accepted every one (Confirmed).

## What decided it

W3-Q2: 6,980 of the 7,010 abusive requests carried one of 41 distinct valid tokens, each reused about 170 times from many addresses.

## Dead ends

- Activity outside our services: ruled out, the provider console total was within 1% of the internal count.

## Follow-ups

- Bot token lifetime shortened (platform team), done.
- Per-number and per-prefix limit in the verification flow (verification team), open.
