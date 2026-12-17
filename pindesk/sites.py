"""Deterministic text work: candidate download lines, the block around a line, and download helpers."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass

FETCH = re.compile(r"(?<![\w.-])(curl|wget|aria2c|Invoke-WebRequest|iwr)(?![\w-])")
ADD_URL = re.compile(r"^\s*ADD\s+(--\S+\s+)*https?://", re.I)
COMMENT = re.compile(r"^\s*#")
SH_FUNC = re.compile(r"^\s*(?:function\s+)?([A-Za-z_][A-Za-z0-9_:-]*)\s*\(\)\s*\{?")
MAKE_DEFINE = re.compile(r"^\s*define\s+([A-Za-z_][A-Za-z0-9_-]*)")


@dataclass
class Candidate:
    path: str
    line: int
    text: str
    kind: str  # fetch | add | helper

    def key(self) -> str:
        return f"{self.path}:{self.line}"

    def dict(self) -> dict:
        return asdict(self)


def candidates(path: str, text: str, helpers: list[str] | None = None) -> list[Candidate]:
    out: list[Candidate] = []
    helper_re = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, helpers)) + r")(?![\w-])") if helpers else None
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        if COMMENT.match(line) or not line.strip():
            continue
        if ADD_URL.match(line):
            out.append(Candidate(path, i, line.strip()[:240], "add"))
        elif FETCH.search(line):
            out.append(Candidate(path, i, line.strip()[:240], "fetch"))
        elif helper_re and helper_re.search(line) and not SH_FUNC.match(line) and not MAKE_DEFINE.match(line):
            out.append(Candidate(path, i, line.strip()[:240], "helper"))
    return out


def helpers_in(text: str) -> list[str]:
    """Shell functions and make `define` macros whose body fetches something."""
    names: list[str] = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = SH_FUNC.match(line) or MAKE_DEFINE.match(line)
        if not m:
            continue
        body = []
        for nxt in lines[i + 1 : i + 40]:
            if re.match(r"^\s*(\}|endef)\s*$", nxt):
                break
            body.append(nxt)
        if any(FETCH.search(b) and not COMMENT.match(b) for b in body):
            names.append(m.group(1))
    return names


def block(text: str, line: int, pad: int = 3, cap: int = 60) -> tuple[int, int, str]:
    """The lines around `line` that belong to the same instruction: backslash continuations, a make recipe or a
    paragraph, at most `cap` lines, plus `pad` lines each side. Returns (first, last, numbered text)."""
    lines = text.splitlines()
    n = len(lines)
    lo = hi = line - 1
    while lo > 0 and lines[lo - 1].rstrip().endswith("\\"):
        lo -= 1
    while hi < n - 1 and lines[hi].rstrip().endswith("\\"):
        hi += 1
    while lo > 0 and lines[lo - 1].strip() and hi - lo < cap:
        lo -= 1
    while hi < n - 1 and lines[hi + 1].strip() and hi - lo < cap:
        hi += 1
    lo, hi = max(0, lo - pad), min(n - 1, hi + pad)
    return lo + 1, hi + 1, numbered(lines, lo + 1, hi + 1)


def numbered(lines: list[str], first: int, last: int) -> str:
    return "\n".join(f"{i:4d}| {lines[i - 1]}" for i in range(first, last + 1))


def whole(text: str) -> str:
    lines = text.splitlines()
    return numbered(lines, 1, len(lines))


VAR_USE = re.compile(r"\$\{?\(?([A-Z][A-Z0-9_]*)\b")
BARE_VAR = re.compile(r"\b([A-Z][A-Z0-9]*_[A-Z0-9_]{3,})\b")
SKIP_VARS = {"HOME", "PATH", "PWD", "OS", "ARCH", "TARGETARCH", "TARGETOS", "TARGETPLATFORM", "GOOS", "GOARCH",
             "CURDIR", "MAKE", "SHELL", "BUILDPLATFORM", "MAKEFILE_LIST"}


def _defs_of(texts: dict[str, str], name: str, prefer: str, skip, per_var: int) -> list[tuple[str, int, int]]:
    pat = re.compile(rf"^(?:export\s+|override\s+|(?:ARG|ENV)\s+|\s*(?:local\s+|readonly\s+)?)?"
                     rf"{re.escape(name)}\s*(?:[?:+!]?=|\s+[^\s=])")
    found: list[tuple[str, int, int]] = []
    for path in sorted(texts, key=lambda p: p != prefer):
        lines = texts[path].splitlines()
        for i, line in enumerate(lines, 1):
            if not pat.match(line) or (skip and path == skip[0] and skip[1] <= i <= skip[2]):
                continue
            last = i
            while last < len(lines) and lines[last - 1].rstrip().endswith("\\") and last - i < 6:
                last += 1
            found.append((path, i, last))
            if len(found) >= per_var:
                return found
    return found


def definitions(texts: dict[str, str], used_in: str, skip: tuple[str, int, int] | None = None,
                max_vars: int = 8, per_var: int = 2) -> str:
    """Lines anywhere in the repo's build files that define the upper-case variables `used_in` refers to (and,
    one level down, the variables those lines name), so an agent can see a hash or version set far from the
    download. Lines inside `skip` (path, first, last) are left out."""
    prefer = skip[0] if skip else ""
    seen: set[str] = set()
    spans: list[tuple[str, int, int]] = []
    queue = [n for n in VAR_USE.findall(used_in)]
    depth_two = False
    for level in range(2):
        nxt: list[str] = []
        for name in queue:
            if name in seen or name in SKIP_VARS or len(seen) >= max_vars:
                continue
            seen.add(name)
            for span in _defs_of(texts, name, prefer, skip, per_var):
                if span not in spans:
                    spans.append(span)
                    body = "\n".join(texts[span[0]].splitlines()[span[1] - 1:span[2]])
                    nxt += VAR_USE.findall(body) + BARE_VAR.findall(body)
        queue = nxt
    out = []
    for path, first, last in spans:
        out.append(f"{path}\n" + numbered(texts[path].splitlines(), first, last))
    return "\n".join(out)


def helper_body(texts: dict[str, str], name: str) -> str:
    for path, text in texts.items():
        lines = text.splitlines()
        for i, line in enumerate(lines, 1):
            m = SH_FUNC.match(line) or MAKE_DEFINE.match(line)
            if m and m.group(1) == name:
                last = i
                while last < len(lines) and last - i < 40 and not re.match(r"^\s*(\}|endef)\s*$", lines[last - 1]):
                    last += 1
                return f"{path}\n" + numbered(lines, i, last)
    return ""
