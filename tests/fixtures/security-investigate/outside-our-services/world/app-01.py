"""notify-svc: send a verification SMS through the SMS provider."""
import logging
import re
import time
from dataclasses import dataclass

import secrets_client
from pingtext_client import Client as ProviderClient
from pingtext_client import ProviderError

log = logging.getLogger("notify-svc")

E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")
MAX_ATTEMPTS = 3
PROVIDER_TIMEOUT_S = 4.0
BACKOFF_S = 0.25
PROVIDER_SECRET_NAME = "pingtext-api-key"

# The provider key is read once at start-up from the Cirrus Cloud secret store.
client = ProviderClient(
    api_key=secrets_client.read(PROVIDER_SECRET_NAME),
    timeout=PROVIDER_TIMEOUT_S,
)


def country_prefix(dest: str) -> str:
    return dest[:4]


class InvalidDestination(ValueError):
    pass


@dataclass
class SendRequest:
    dest: str
    template: str = "verify_code"
    code: str = ""


@dataclass
class SendResult:
    provider_msg_id: str
    segments: int


def send_verification(req: SendRequest) -> SendResult:
    if not E164.match(req.dest):
        raise InvalidDestination("destination is not E.164")

    body = _render(req.template, req.code)
    last_error = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        started = time.monotonic()
        try:
            resp = client.send(to=req.dest, body=body)
        except ProviderError as exc:
            last_error = exc
            log.warning("provider_call", extra={
                "provider_status": "error",
                "attempt": attempt,
                "dest_prefix": country_prefix(req.dest),
            })
            time.sleep(BACKOFF_S * attempt)
            continue

        log.info("provider_call", extra={
            "provider_status": resp.status,
            "provider_msg_id": resp.message_id,
            "segments": resp.segments,
            "dest_prefix": country_prefix(req.dest),
            "latency_ms": int((time.monotonic() - started) * 1000),
        })
        return SendResult(resp.message_id, resp.segments)

    raise last_error


def _render(template: str, code: str) -> str:
    if template != "verify_code":
        raise ValueError("unknown template")
    return f"Your verification code is {code}"
