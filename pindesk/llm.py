"""OpenAI-compatible chat client for a local model (LM Studio by default) that measures every call.

Token counts come from the server's `usage` field, never from an estimate.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass

BASE_URL = os.environ.get("PINDESK_LLM_URL", "http://127.0.0.1:1234/v1")
MODEL = os.environ.get("PINDESK_MODEL", "qwen/qwen3-4b")
# Reference price for the cost column: the Anthropic API list price of Claude Sonnet 4.6, $3 per million input
# tokens and $15 per million output tokens. Token counts are the local model's (qwen3 tokenizer).
PRICE_IN = float(os.environ.get("PINDESK_PRICE_IN", "3.0"))
PRICE_OUT = float(os.environ.get("PINDESK_PRICE_OUT", "15.0"))


@dataclass
class Call:
    output: dict
    raw: str
    prompt_tokens: int
    completion_tokens: int
    latency_ms: int
    model: str

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens

    @property
    def cost_usd(self) -> float:
        return (self.prompt_tokens * PRICE_IN + self.completion_tokens * PRICE_OUT) / 1e6


class LLMError(RuntimeError):
    pass


def _post(payload: dict, timeout: int = 600, tries: int = 4) -> dict:
    """POST to the model server. An HTTP error is retried after a pause (the server can drop a request while
    the GPU changes power state); the server's own error text is kept for the log."""
    req = urllib.request.Request(f"{BASE_URL}/chat/completions", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ConnectionError) as e:
            body = e.read().decode("utf-8", "replace")[:500] if isinstance(e, urllib.error.HTTPError) else ""
            print(f"model server error (try {attempt + 1}/{tries}): {e} {body}", file=sys.stderr, flush=True)
            if attempt == tries - 1:
                raise LLMError(f"model server: {e} {body}") from e
            time.sleep(15 * (attempt + 1))
    raise RuntimeError("unreachable")


def _parse(text: str) -> dict:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        raise LLMError(f"no JSON object in reply: {text[:200]!r}")
    return json.loads(m.group(0))


def chat(system: str, user: str, schema: dict, max_tokens: int = 1500, name: str = "out") -> Call:
    """One call at temperature 0 with a JSON schema; one retry if the reply does not parse."""
    payload = {
        "model": MODEL,
        "temperature": 0,
        "max_tokens": max_tokens,
        "messages": [{"role": "system", "content": "/no_think\n" + system}, {"role": "user", "content": user}],
        "response_format": {"type": "json_schema", "json_schema": {"name": name, "strict": True, "schema": schema}},
    }
    pt = ct = 0
    started = time.perf_counter()
    last_err: Exception | None = None
    for _ in range(2):
        d = _post(payload)
        u = d.get("usage") or {}
        pt += int(u.get("prompt_tokens", 0))
        ct += int(u.get("completion_tokens", 0))
        raw = d["choices"][0]["message"].get("content") or ""
        try:
            out = _parse(raw)
            return Call(out, raw, pt, ct, int((time.perf_counter() - started) * 1000), d.get("model", MODEL))
        except (ValueError, LLMError) as e:
            last_err = e
    raise LLMError(f"unparseable reply after retry: {last_err}")
