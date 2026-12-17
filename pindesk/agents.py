"""The four agents: their instructions, the task text each one gets, and the JSON each one must return.

The instructions and task text are the same in both modes. Only the context block (handbook, lessons, upstream
work) differs, and that comes from pindesk.context.
"""
from __future__ import annotations

ROLE = {
    "scout": "You are Scout, the first agent of PinDesk, a team that audits how open-source builds download "
             "binaries. You decide which candidate lines are download sites.",
    "verifier": "You are Verifier, the second agent of PinDesk, a team that audits how open-source builds "
                "download binaries. You decide how one download site is checked.",
    "reviewer": "You are Reviewer, the third agent of PinDesk, a team that audits how open-source builds download "
                "binaries. You check the Verifier's findings for one repository and write the verdict and fixes.",
    "curator": "You are Curator, the fourth agent of PinDesk, a team that audits how open-source builds download "
               "binaries. After a maintainer reviews the team's answers for one repository, you write short "
               "lessons that will help the team on other repositories.",
}

RULES = {
    "scout": "A download site fetches a remote file that becomes a build input (run, installed, unpacked, linked, "
             "copied into an image, or used as chain data). A script fetched and then run (for "
             "example piped into sh or bash) is a download site too. Not download sites: package-manager installs, health "
             "checks, API or RPC calls, version or metadata lookups, fetches of checksum or signature files, and "
             "lines that only call a function or target which downloads elsewhere. Follow the handbook and the "
             "team lessons when they apply.",
    "verifier": "Classes: PINNED = the bytes are compared with a hash, or a signature checked against a key, that "
                "is written in the repository, and the build fails on mismatch. SAME_ORIGIN = the bytes are "
                "checked only against a checksum file fetched from the same release or server. NONE = no check "
                "of the downloaded bytes. The evidence is the line that does the check (path:line), empty for "
                "NONE. Follow the handbook and the team lessons when they apply.",
    "reviewer": "Repo verdict: PASS when every download site is PINNED, FAIL when any site is SAME_ORIGIN or NONE, "
                "NO_DOWNLOADS when there are none. Override a finding only when its cited evidence clearly does "
                "not support it, and say why. Write one concrete fix for each site that is not PINNED.",
    "curator": "Pick at most 3 of the maintainer's corrections that will help most on other repositories. For "
               "each, describe the kind of line in general words so it also matches lines in other repositories: "
               "the tool or command idiom, the file type, and what is fetched or checked. No line numbers, no exact "
               "URLs or versions. Skip a correction the team's lessons already cover. The right decision is "
               "already known; do not restate or change it.",
}

SCHEMA = {
    "scout": {
        "type": "object", "additionalProperties": False, "required": ["sites"],
        "properties": {"sites": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["id", "download", "why"],
            "properties": {"id": {"type": "string"}, "download": {"type": "boolean"}, "why": {"type": "string"}}}}},
    },
    "verifier": {
        "type": "object", "additionalProperties": False, "required": ["class", "evidence", "why"],
        "properties": {"class": {"type": "string", "enum": ["PINNED", "SAME_ORIGIN", "NONE"]},
                       "evidence": {"type": "string"}, "why": {"type": "string"}},
    },
    "reviewer": {
        "type": "object", "additionalProperties": False, "required": ["verdict", "overrides", "fixes", "summary"],
        "properties": {
            "verdict": {"type": "string", "enum": ["PASS", "FAIL", "NO_DOWNLOADS"]},
            "overrides": {"type": "array", "items": {
                "type": "object", "additionalProperties": False, "required": ["id", "class", "why"],
                "properties": {"id": {"type": "string"},
                               "class": {"type": "string", "enum": ["PINNED", "SAME_ORIGIN", "NONE"]},
                               "why": {"type": "string"}}}},
            "fixes": {"type": "array", "items": {
                "type": "object", "additionalProperties": False, "required": ["id", "fix"],
                "properties": {"id": {"type": "string"}, "fix": {"type": "string"}}}},
            "summary": {"type": "string"}},
    },
    "curator": {
        "type": "object", "additionalProperties": False, "required": ["lessons"],
        "properties": {"lessons": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["id", "pattern", "why"],
            "properties": {"id": {"type": "string"}, "pattern": {"type": "string"}, "why": {"type": "string"}}}}},
    },
}

MAX_TOKENS = {"scout": 1200, "verifier": 400, "reviewer": 1200, "curator": 600}


def system(agent: str, context: str) -> str:
    return f"{ROLE[agent]}\n\n{RULES[agent]}\n\n{context}\n\nAnswer with one JSON object only."


def scout_task(repo: str, path: str, groups: list[tuple[str, list[tuple[str, int, str]]]]) -> str:
    """groups: [(numbered block text, [(candidate id, line, line text)])]"""
    parts = [f"Repository {repo}, file {path}. Decide for each candidate line whether it is a download site.\n"]
    for block, cands in groups:
        parts.append("```\n" + block + "\n```")
        for cid, line, text in cands:
            parts.append(f"{cid}: line {line}: {text}")
        parts.append("")
    parts.append('Return {"sites": [{"id": "C1", "download": true or false, "why": "at most 20 words"}, ...]} '
                 "with one entry per candidate id.")
    return "\n".join(parts)


def verifier_task(repo: str, path: str, line: int, text: str, block: str, defs: str, helper: str) -> str:
    parts = [f"Repository {repo}. Download site {path}:{line}: {text}\n", "Code around it:", "```", block, "```"]
    if defs:
        parts += ["Where the variables it uses are set:", "```", defs, "```"]
    if helper:
        parts += ["The function it runs in:", "```", helper, "```"]
    parts.append('Return {"class": "PINNED" or "SAME_ORIGIN" or "NONE", "evidence": "path:line or empty", '
                 '"why": "at most 30 words"}.')
    return "\n".join(parts)


def reviewer_task(repo: str, findings: list[dict]) -> str:
    parts = [f"Repository {repo}. The Verifier's findings, one per download site:\n"]
    for f in findings:
        parts.append(f"{f['id']}: {f['path']}:{f['line']} {f['class']}: {f['why']}")
        parts.append(f"    site: {f['text']}")
        if f.get("evidence_text"):
            parts.append(f"    evidence {f['evidence']}: {f['evidence_text']}")
    if not findings:
        parts.append("(no download sites were found)")
    parts.append('\nReturn {"verdict": "PASS" or "FAIL" or "NO_DOWNLOADS", "overrides": [{"id", "class", "why"}], '
                 '"fixes": [{"id", "fix"}], "summary": "at most 60 words"}.')
    return "\n".join(parts)


def curator_task(repo: str, corrections: list[dict], n_correct: int) -> str:
    parts = [f"Repository {repo}. The maintainer reviewed the team's answers: {n_correct} were right. "
             "Corrections:\n"]
    for c in corrections:
        parts.append(f"{c['id']}: in {c['path']}: `{c['text']}`")
        parts.append(f"    team said: {c['said']}; right answer: {c['right']} ({c['note']})")
    parts.append('\nReturn {"lessons": [{"id": "M1", "pattern": "what kind of line this is, in general words", '
                 '"why": "at most 20 words"}]}.')
    return "\n".join(parts)
