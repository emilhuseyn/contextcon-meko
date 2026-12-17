"""A small Meko client: MCP tools over Streamable HTTP (stateless JSON-RPC) and the REST routes the reports read.

Works against a local Meko (`meko start`, http://127.0.0.1:7777) and, with MEKO_URL and a key, Meko Cloud.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import shlex
import subprocess
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass, field
from pathlib import Path

URL = os.environ.get("MEKO_URL", "http://127.0.0.1:7777").rstrip("/")


class MekoError(RuntimeError):
    def __init__(self, code: str, detail: str = ""):
        super().__init__(f"{code}: {detail}")
        self.code, self.detail = code, detail


def _token() -> str:
    if os.environ.get("MEKO_TOKEN"):
        return os.environ["MEKO_TOKEN"]
    cmds = [os.environ["MEKO_TOKEN_CMD"]] if os.environ.get("MEKO_TOKEN_CMD") else []
    cmds += ["meko token", "wsl -e bash -lc '$HOME/.local/bin/meko token'"]
    for cmd in cmds:
        try:
            out = subprocess.run(shlex.split(cmd), capture_output=True, text=True, timeout=30).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            continue
        if len(out) >= 32 and " " not in out:
            return out
    raise MekoError("no_token", "set MEKO_TOKEN or put `meko` on PATH")


@dataclass
class CallStat:
    tool: str
    ms: int
    ok: bool


@dataclass
class Meko:
    url: str = URL
    token: str = field(default_factory=_token)
    stats: list[CallStat] = field(default_factory=list)
    _id: int = 0

    # ---- transport -------------------------------------------------------------------------------------------
    def _http(self, method: str, path: str, body: bytes | None = None, headers: dict | None = None) -> bytes:
        h = {"Authorization": f"Bearer {self.token}", **(headers or {})}
        req = urllib.request.Request(self.url + path, data=body, method=method, headers=h)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    return r.read()
            except urllib.error.HTTPError:
                raise
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                if attempt == 2:
                    raise
                time.sleep(1 + attempt)
        raise RuntimeError("unreachable")

    def call(self, tool: str, **args) -> dict | list:
        """Call one MCP tool; return its JSON reply, raise MekoError on an in-band error."""
        self._id += 1
        args = {k: v for k, v in args.items() if v is not None}
        body = json.dumps({"jsonrpc": "2.0", "id": self._id, "method": "tools/call",
                           "params": {"name": tool, "arguments": args}}).encode()
        t0 = time.perf_counter()
        ok = False
        try:
            raw = self._http("POST", "/mcp", body, {"Content-Type": "application/json",
                                                    "Accept": "application/json, text/event-stream"})
            msg = json.loads(raw)
            if "error" in msg:
                raise MekoError("rpc_error", json.dumps(msg["error"])[:300])
            text = msg["result"]["content"][0]["text"]
            try:
                reply = json.loads(text)
            except ValueError:
                raise MekoError("plain_text_reply", text[:300])
            if isinstance(reply, dict) and "error" in reply and isinstance(reply["error"], str):
                raise MekoError(reply["error"], str(reply.get("detail", "")))
            ok = True
            return reply
        finally:
            self.stats.append(CallStat(tool, int((time.perf_counter() - t0) * 1000), ok))

    def rest(self, method: str, path: str, body: dict | None = None) -> dict | list:
        data = json.dumps(body).encode() if body is not None else None
        raw = self._http(method, "/api/v1" + path, data, {"Content-Type": "application/json"} if data else None)
        if not raw:
            return {}
        env = json.loads(raw)
        if env.get("error"):
            raise MekoError(str(env["error"].get("code", "rest_error")), str(env["error"]))
        return env.get("data")

    # ---- datapacks -------------------------------------------------------------------------------------------
    def datapack(self, name: str, description: str, conv: str) -> str:
        for d in self.call("datapack_list", conversation_id=conv, query=name) or []:
            if d["datapack_name"] == name:
                return d["datapack_id"]
        d = self.call("datapack_create", name=name, conversation_id=conv)
        self.call("datapack_update", datapack_id=d["datapack_id"], description=description, conversation_id=conv)
        return d["datapack_id"]

    def upload_knowledge(self, dp: str, path: Path, conv: str, wait_s: int = 300) -> dict:
        data = path.read_bytes()
        r = self.call("knowledgebase_upload_document", datapack_id=dp, conversation_id=conv, filename=path.name,
                      size=len(data), content_hash=hashlib.sha256(data).hexdigest(),
                      content_head_base64=base64.b64encode(data[:3072]).decode())
        if not r.get("already_uploaded"):
            boundary = uuid.uuid4().hex
            parts = []
            for k, v in (r.get("fields") or {}).items():
                parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
                         f'Content-Type: text/markdown\r\n\r\n'.encode() + data + b"\r\n")
            parts.append(f"--{boundary}--\r\n".encode())
            url = r["url"]
            req = urllib.request.Request(url if url.startswith("http") else self.url + url, data=b"".join(parts),
                                         method="POST",
                                         headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
            urllib.request.urlopen(req, timeout=120).read()
        key = r.get("key")
        deadline = time.time() + wait_s
        while key and time.time() < deadline:
            st = self.call("knowledgebase_document_status", datapack_id=dp, document_key=key, conversation_id=conv)
            if st.get("state") in ("completed", "failed"):
                return st
            time.sleep(2)
        return r

    # ---- conversations and traces ----------------------------------------------------------------------------
    def conversation(self, dp: str, agent: str, session: str, title: str, metadata: dict, run: str) -> str:
        c = self.call("conversation_create", datapack_id=dp, agent_id=agent, session_id=session, title=title,
                      metadata=json.dumps(metadata), run_id=run)
        return c["id"]

    def turn(self, dp: str, conv: str, agent: str, input: str, output: str, reasoning: str, plan: list[str],
             metadata: dict, seed: str) -> dict:
        return self.call("conversation_add_message", datapack_id=dp, conversation_id=conv, agent_id=agent,
                         input=input, output=output, reasoning=reasoning, plan=plan,
                         metadata=json.dumps(metadata), seed=seed)

    def search(self, dp: str, conv: str, agent: str, query: str, limit: int = 5, source: str = "auto",
               filters: dict | None = None) -> dict:
        return self.call("context_search", datapack_id=dp, conversation_id=conv, agent_id=agent, query=query,
                         limit=limit, force_source=source, filters=json.dumps(filters) if filters else None)

    def remember(self, dp: str, conv: str, agent: str, text: str, metadata: dict) -> str:
        r = self.call("memory_add", datapack_id=dp, conversation_id=conv, agent_id=agent, text=text,
                      metadata=json.dumps(metadata))
        return r["results"][0]["id"]

    def put_artifact(self, dp: str, conv: str, agent: str, filename: str, content: bytes, ctype: str) -> str:
        r = self.call("artifact_put", datapack_id=dp, conversation_id=conv, agent_id=agent, filename=filename,
                      content_base64=base64.b64encode(content).decode(), content_type=ctype)
        return r["content_hash"]

    def get_artifact(self, dp: str, conv: str, agent: str, content_hash: str) -> bytes:
        r = self.call("artifact_get", datapack_id=dp, conversation_id=conv, agent_id=agent, content_hash=content_hash)
        return base64.b64decode(r["content_base64"])
