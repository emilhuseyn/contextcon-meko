"""Render the demo video from the real run output (runs/, docs/results.json, reports/, video/shots/).

No screen recording and no voice: every number, line and screenshot on screen comes from the measured runs or
from Meko's own web UI showing them. Captions explain each scene.

Run:  py video/render_demo.py video/frames video/pindesk-demo.mp4      (needs Pillow and ffmpeg on PATH)
"""
from __future__ import annotations

import json
import statistics as st
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pindesk import corpus  # noqa: E402
from pindesk.score import _ci  # noqa: E402
SHOTS = ROOT / "video" / "shots"
DEMO = ROOT / "runs" / "demo"
FONTS = Path("C:/Windows/Fonts")
W, H = 1920, 1080
BG, PANEL, BORDER = "#0b0f14", "#11161d", "#2a3340"
TEXT, DIM, GREEN, RED, YELLOW, BLUE, PURPLE, ORANGE = ("#d7dde5", "#7d8896", "#3fb950", "#f85149", "#d29922",
                                                       "#58a6ff", "#bc8cff", "#f0883e")
BASE_C, MEKO_C = ORANGE, BLUE


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


MONO, MONO_S, MONO_L = font("CascadiaMono.ttf", 22), font("CascadiaMono.ttf", 19), font("CascadiaMono.ttf", 26)
UI, UI_B, UI_S, UI_M = font("segoeui.ttf", 32), font("segoeuib.ttf", 34), font("segoeui.ttf", 22), font("segoeui.ttf", 27)
UI_XL, UI_L = font("segoeuib.ttf", 66), font("segoeuib.ttf", 44)


class Movie:
    def __init__(self, frames: Path):
        self.dir = frames
        self.dir.mkdir(parents=True, exist_ok=True)
        self.items: list[tuple[Path, float]] = []

    def add(self, img: Image.Image, seconds: float) -> None:
        if seconds <= 0:
            return
        p = self.dir / f"f{len(self.items):05d}.png"
        img.save(p, compress_level=1)
        self.items.append((p, seconds))

    def total(self) -> float:
        return sum(max(1, round(s * 30)) / 30 for _, s in self.items)

    def write(self, out: Path) -> None:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "png", "-i", "-",
               "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30",
               "-movflags", "+faststart", str(out)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for p, s in self.items:
            data = p.read_bytes()
            for _ in range(max(1, round(s * 30))):
                proc.stdin.write(data)
        proc.stdin.close()
        if proc.wait() != 0:
            raise SystemExit("ffmpeg failed")


def base(caption: str = "", scene: str = "") -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((40, 22), "PinDesk  |  four agents, one Meko context layer  |  ContextCon 2026", font=UI_S, fill=DIM)
    note = "Rendered from the real run output (repo: runs/, docs/). No voice."
    d.text((W - 40 - UI_S.getlength(note), 22), note, font=UI_S, fill=DIM)
    if scene:
        d.text((40, 54), scene, font=UI_S, fill=BLUE)
    if caption:
        lines = textwrap.wrap(caption, 96)
        top = H - 30 - 46 * len(lines)
        d.rectangle((0, top - 18, W, H), fill="#05080b")
        for i, line in enumerate(lines):
            d.text(((W - UI.getlength(line)) / 2, top + i * 46), line, font=UI, fill=TEXT)
    return img, d


def box(d, xy, fill=PANEL, outline=BORDER, r=12, width=2):
    d.rounded_rectangle(xy, r, fill=fill, outline=outline, width=width)


def center(d, x0, x1, y, text, fnt, fill=TEXT):
    d.text((x0 + (x1 - x0 - fnt.getlength(text)) / 2, y), text, font=fnt, fill=fill)


def fit_shot(img: Image.Image, shot: Path, xy: tuple[int, int, int, int], crop: tuple | None = None) -> None:
    s = Image.open(shot).convert("RGB")
    if crop:
        s = s.crop(crop)
    x0, y0, x1, y1 = xy
    s.thumbnail((x1 - x0, y1 - y0), Image.LANCZOS)
    img.paste(s, (x0 + (x1 - x0 - s.width) // 2, y0))
    ImageDraw.Draw(img).rectangle((x0 + (x1 - x0 - s.width) // 2 - 1, y0 - 1,
                                   x0 + (x1 - x0 + s.width) // 2, y0 + s.height), outline=BORDER, width=2)


# ---- data -----------------------------------------------------------------------------------------------------
def jl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x]


def load() -> dict:
    rows = json.loads((ROOT / "docs" / "results.json").read_text(encoding="utf-8"))
    agg = {}
    for mode in ("baseline", "meko"):
        rs = [r for r in rows if r["mode"] == mode]
        agg[mode] = {k: st.mean(r[k] for r in rs) for k in
                     ("total_tokens", "tokens_per_task", "latency_s_per_task", "cost_usd_per_task", "problem_f1",
                      "decision_accuracy", "verdict_accuracy", "mistakes", "lessons_promoted", "llm_s_per_task",
                      "meko_s_per_task")}
        agg[mode]["runs"] = len(rs)
        agg[mode]["tasks"] = sum(r["tasks"] for r in rs)
        agg[mode]["sum_tokens"] = sum(r["total_tokens"] for r in rs)
    return {"rows": rows, "agg": agg,
            "b_tasks": jl(ROOT / "runs" / "baseline-s1" / "tasks.jsonl"),
            "m_tasks": jl(ROOT / "runs" / "meko-s1" / "tasks.jsonl"),
            "b_calls": jl(ROOT / "runs" / "baseline-s1" / "calls.jsonl"),
            "m_calls": jl(ROOT / "runs" / "meko-s1" / "calls.jsonl")}


# ---- scenes ---------------------------------------------------------------------------------------------------
def s_title(mv: Movie, D: dict) -> None:
    a = D["agg"]
    red = (1 - a["meko"]["sum_tokens"] / a["baseline"]["sum_tokens"]) * 100
    img, d = base()
    center(d, 0, W, 300, "PinDesk", UI_XL)
    center(d, 0, W, 400, "Four agents audit how open-source builds download binaries,", UI_L)
    center(d, 0, W, 460, "and remember what the maintainer taught them.", UI_L)
    center(d, 0, W, 590, f"Meko as the context layer: {a['baseline']['sum_tokens'] / a['meko']['sum_tokens']:.2f}x "
                         f"fewer tokens ({red:.0f}%), measured over {a['meko']['tasks']} audits. Meko says up to 15x.",
           UI_M, BLUE)
    center(d, 0, W, 650, "Theme 08 Token efficiency  ·  shared memory across agents  ·  every decision traced", UI_M, DIM)
    center(d, 0, W, 710, "Meko 1.20261215 (local)  ·  YugabyteDB ledger  ·  qwen3-4b on a laptop GPU", UI_M, DIM)
    mv.add(img, 7)


def code_card(d, xy, title, lines, color):
    box(d, xy)
    x0, y0, x1, y1 = xy
    d.text((x0 + 22, y0 + 14), title, font=UI_M, fill=color)
    for i, ln in enumerate(lines):
        d.text((x0 + 22, y0 + 64 + i * 34), ln, font=MONO_S, fill=TEXT)


def real_lines(repo_id: str, path: str, lines: list[int]) -> list[str]:
    sys.path.insert(0, str(ROOT))
    from pindesk import corpus
    r = {x.id: x for x in corpus.repos()}[repo_id].load()
    t = r.texts[path].splitlines()
    return [f"{i:4d}| {t[i - 1].replace(chr(9), '    ')[:118]}" for i in lines]


def s_problem(mv: Movie, D: dict) -> None:
    img, d = base("When a build downloads a tool, does it check the bytes? Swap the file on the server and an "
                  "unchecked build ships it. We audited 21 real repositories at pinned commits: 131 candidate lines, "
                  "each labelled by hand.", "The problem")
    code_card(d, (60, 110, 1860, 390), "prometheus/prometheus @ f7088f1   Makefile.common   →  NONE (no check)",
              real_lines("prometheus", "Makefile.common", [400, 401, 402, 403, 404]), RED)
    code_card(d, (60, 420, 1860, 700), "docker-library/golang @ d083a21   1.26/bookworm/Dockerfile   →  PINNED",
              real_lines("golang", "1.26/bookworm/Dockerfile", [19, 20, 50, 51]), GREEN)
    d.text((60, 730), "Corpus: Prometheus family, CosmWasm chains (incl. gonka), docker-library images, kubebuilder "
                      "operators.  72 download sites: 56 NONE, 4 SAME_ORIGIN, 12 PINNED.", font=UI_S, fill=DIM)
    mv.add(img, 12)


def s_team(mv: Movie, D: dict) -> None:
    img, d = base("Scout finds download sites, Verifier classes each one with its evidence line, Reviewer writes "
                  "the verdict and fixes. After the maintainer's review, Curator turns corrections into lessons "
                  "that every agent shares through Meko.", "The team")
    xs = [(60, "Scout", "download site?"), (420, "Verifier", "PINNED / SAME_ORIGIN / NONE"),
          (780, "Reviewer", "verdict + fixes"), (1140, "Maintainer", "hand labels"), (1500, "Curator", "lessons")]
    for x, name, sub in xs:
        box(d, (x, 140, x + 320, 280), outline=BLUE if name != "Maintainer" else YELLOW)
        center(d, x, x + 320, 165, name, UI_B)
        center(d, x, x + 320, 220, sub, UI_S, DIM)
    for x, _, _ in xs[:-1]:
        d.line((x + 322, 210, x + 358, 210), fill=DIM, width=4)
        d.polygon([(x + 358, 200), (x + 358, 220), (x + 372, 210)], fill=DIM)
    box(d, (60, 360, 1820, 760), outline=PURPLE)
    d.text((90, 380), "Meko datapack (one per run)", font=UI_B, fill=PURPLE)
    items = [("Knowledge base", "the handbook: 5 policy files"), ("Shared memory", "lessons from corrections"),
             ("Collective memory", "lessons confirmed in 2 repos"), ("Conversations", "one per agent per repo; "
                                                                    "a turn per decision"),
             ("Decision trace", "Meko's own record of each call"), ("Artifacts", "prompts and checkpoints")]
    for i, (a, b) in enumerate(items):
        x, y = 90 + (i % 3) * 580, 450 + (i // 3) * 150
        box(d, (x, y, x + 540, y + 120), fill="#161c25")
        d.text((x + 20, y + 16), a, font=UI_B, fill=TEXT)
        d.text((x + 20, y + 66), b, font=UI_S, fill=DIM)
    d.text((60, 790), "Ledger: every decision, site and lesson also lands in YugabyteDB (YSQL), joined to the Meko "
                      "trace by decision id.", font=UI_S, fill=DIM)
    mv.add(img, 12)


def s_modes(mv: Movie, D: dict) -> None:
    did = "prometheus:verify:Makefile.common:402"
    b = next((c for c in D["b_calls"] if c["decision_id"] == did), D["b_calls"][0])
    m = next((c for c in D["m_calls"] if c["decision_id"] == b["decision_id"]), D["m_calls"][0])
    img, d = base("Same agents, model, instructions, task text and repository order. Only the context layer "
                  f"changes. For this one decision the prompt drops from {b['prompt_tokens']:,} to "
                  f"{m['prompt_tokens']:,} tokens.", "Same task, two context layers")
    cols = [(60, "Baseline (no Meko)", BASE_C, [
        "the whole handbook, every call", "every lesson so far (a blackboard)", "the repo's transcript so far",
        "the code block + variable definitions"], b),
            (980, "Meko", MEKO_C, [
        "context_search: 4 matching handbook passages", "context_search: 3 matching lessons",
        "handoff read back from the upstream conversation", "the code block + variable definitions (same)"], m)]
    for x, title, col, lines, c in cols:
        box(d, (x, 110, x + 880, 760), outline=col)
        d.text((x + 30, 130), title, font=UI_L, fill=col)
        for i, ln in enumerate(lines):
            d.text((x + 30, 220 + i * 56), "•  " + ln, font=UI_M, fill=TEXT)
        d.text((x + 30, 480), f"decision {c['decision_id']}", font=MONO_S, fill=DIM)
        d.text((x + 30, 530), f"{c['prompt_tokens']:,}", font=UI_XL, fill=col)
        d.text((x + 30, 620), "prompt tokens (LM Studio usage)", font=UI_S, fill=DIM)
        d.text((x + 30, 660), f"answer: {c['output'].get('class', '')}   "
                              f"latency {c['latency_ms'] / 1000:.1f} s", font=UI_M, fill=TEXT)
    mv.add(img, 15)


def s_race(mv: Movie, D: dict) -> None:
    bt = sorted(D["b_tasks"], key=lambda t: t["task_idx"])
    mt = sorted(D["m_tasks"], key=lambda t: t["task_idx"])
    n = len(bt)
    cap = ("Seed 1, all 21 repositories in the same order in both modes, replayed from tasks.jsonl. Bars are "
           "tokens per repository; the totals add up as the runs did.")
    maxv = max(max(t["total_tokens"] for t in bt), max(t["total_tokens"] for t in mt))
    for k in list(range(1, n + 1)) + [n] * 1:
        img, d = base(cap, "The same 21 audits, side by side")
        for col, tasks, x0, title, color in ((0, bt, 60, "Baseline (no Meko)", BASE_C),
                                             (1, mt, 980, "Meko", MEKO_C)):
            d.text((x0, 100), title, font=UI_L, fill=color)
            tot = sum(t["total_tokens"] for t in tasks[:k])
            d.text((x0 + 880 - UI_L.getlength(f"{tot:,}"), 100), f"{tot:,}", font=UI_L, fill=color)
            for i, t in enumerate(tasks[:k]):
                y = 175 + i * 36
                d.text((x0, y), f"{i + 1:2d} {t['repo_id'][:20]:20s}", font=MONO_S, fill=TEXT)
                bw = int(400 * t["total_tokens"] / maxv)
                d.rectangle((x0 + 300, y + 6, x0 + 300 + bw, y + 26), fill=color)
                d.text((x0 + 310 + bw, y + 2), f"{t['total_tokens'] / 1000:.1f}k", font=MONO_S, fill=DIM)
                ev = [x["action"] for x in t.get("lessons", [])]
                if ev:
                    tag = ("+lesson" if "added" in ev else "") + (" ↑collective" if "promoted" in ev else "")
                    d.text((x0 + 790, y + 2), tag.strip(), font=MONO_S, fill=PURPLE)
        mv.add(img, 1.0 if k < n else 4)


def s_results(mv: Movie, D: dict) -> None:
    a = D["agg"]
    b, m = a["baseline"], a["meko"]
    red = (1 - m["sum_tokens"] / b["sum_tokens"]) * 100
    img, d = base(f"Mean of {b['runs']} runs per mode; each run audits all 21 repositories ({b['tasks']} tasks per mode). "
                  "Tokens are the model server's own usage numbers. Cost at the Claude Sonnet 4.6 list price "
                  "($3 / $15 per million tokens); the local runs cost nothing.",
                  "Results")
    rows = [("Total tokens (all runs)", f"{b['sum_tokens']:,}", f"{m['sum_tokens']:,}"),
            ("Tokens per task", f"{b['tokens_per_task']:,.0f}", f"{m['tokens_per_task']:,.0f}"),
            ("Latency per task (s)", f"{b['latency_s_per_task']:.1f}", f"{m['latency_s_per_task']:.1f}"),
            ("  of which Meko calls (s)", "0.0", f"{m['meko_s_per_task']:.1f}"),
            ("Cost per task (USD, ref. price)", f"{b['cost_usd_per_task']:.4f}", f"{m['cost_usd_per_task']:.4f}"),
            ("Quality: problem-site F1", f"{b['problem_f1']:.3f}", f"{m['problem_f1']:.3f}"),
            ("Decisions matching the maintainer", f"{b['decision_accuracy'] * 100:.1f}%",
             f"{m['decision_accuracy'] * 100:.1f}%"),
            ("Repository verdicts correct", f"{b['verdict_accuracy'] * 100:.1f}%", f"{m['verdict_accuracy'] * 100:.1f}%"),
            ("Lessons promoted to collective memory", "-", f"{m['lessons_promoted']:.1f} per run")]
    d.text((120, 110), "", font=UI_B)
    d.text((900, 110), "Baseline", font=UI_B, fill=BASE_C)
    d.text((1300, 110), "Meko", font=UI_B, fill=MEKO_C)
    for i, (k, x, y) in enumerate(rows):
        yy = 175 + i * 62
        if i % 2 == 0:
            d.rectangle((100, yy - 8, 1700, yy + 46), fill="#10151c")
        d.text((120, yy), k, font=UI_M, fill=TEXT)
        d.text((900, yy), x, font=UI_M, fill=TEXT)
        d.text((1300, yy), y, font=UI_M, fill=TEXT)
    d.text((120, 760), f"{red:.1f}% fewer tokens with Meko", font=UI_L, fill=MEKO_C)
    mv.add(img, 18)


def s_factor(mv: Movie, D: dict) -> None:
    rows = D["rows"]
    B = [r for r in rows if r["mode"] == "baseline"]
    M = [r for r in rows if r["mode"] == "meko"]
    f = sum(r["total_tokens"] for r in B) / sum(r["total_tokens"] for r in M)
    img, d = base("The challenge quotes Meko: up to 15x fewer tokens. Measured here: about 3x, all of it input. The "
                  "handbook is small; the instructions and the lines under review are a floor both modes pay.",
                  "Meko's \"up to 15x\", tested")
    d.text((100, 110), f"{f:.2f}x fewer tokens", font=UI_XL, fill=MEKO_C)
    d.text((100, 200), f"{sum(r['total_tokens'] for r in B):,} → {sum(r['total_tokens'] for r in M):,} tokens, "
                       f"{len(M)} runs × 21 repositories per mode", font=UI_M, fill=DIM)
    pos = lambda rs, i: st.mean(r["per_position"][i]["total_tokens"] for r in rs)  # noqa: E731
    items = [(f"Repository #{i + 1} of a run", pos(B, i), pos(M, i)) for i in (0, 9, 20)]
    for a in ("reviewer", "verifier", "scout", "curator"):
        items.append((f"{a.capitalize()}, all runs",
                      sum(r["by_agent"][a]["prompt_tokens"] + r["by_agent"][a]["completion_tokens"] for r in B),
                      sum(r["by_agent"][a]["prompt_tokens"] + r["by_agent"][a]["completion_tokens"] for r in M)))
    xs = [100, 760, 1100, 1440]
    for x, h, c in zip(xs, ["", "Baseline", "Meko", "Factor"], [DIM, BASE_C, MEKO_C, DIM]):
        d.text((x, 280), h, font=UI_B, fill=c)
    for i, (k, b, m) in enumerate(items):
        y = 335 + i * 54
        for x, v in zip(xs, [k, f"{b:,.0f}", f"{m:,.0f}", f"{b / m:.2f}x"]):
            d.text((x, y), v, font=UI_M, fill=TEXT)
    cp = ROOT / "docs" / "meko-counter.json"
    if cp.exists():
        c = json.loads(cp.read_text(encoding="utf-8"))
        saved = sum(r["total_tokens"] for r in B) - sum(r["total_tokens"] for r in M)
        d.text((100, 335 + len(items) * 54 + 20),
               f"Meko's own counter: {c['tokens_saved']:,} tokens saved, {c['tokens_saved'] / saved:.1f}x the measured "
               f"{saved:,} (it sizes the whole knowledge base at {c['kb_tokens_per_chunk']:,.0f} tokens per chunk).",
               font=UI_S, fill=DIM)
    mv.add(img, 14)


def s_quality(mv: Movie, D: dict) -> None:
    rows = D["rows"]
    by = {(r["mode"], r["seed"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows if ("baseline", r["seed"]) in by and ("meko", r["seed"]) in by})
    conf = {m: {} for m in ("baseline", "meko")}
    for r in rows:
        for k, v in r["confusion"].items():
            conf[r["mode"]][k] = conf[r["mode"]].get(k, 0) + v
    img, d = base("Quality is not equal, and we do not claim it is. Most of the gap is one confusion: Meko's Verifier "
                  "calls unchecked downloads SAME_ORIGIN. The line is still flagged, with the wrong class.",
                  "What the saving cost in quality")
    d.text((100, 110), f"Meko minus baseline, paired by seed, 95% interval ({len(seeds)} pairs)", font=UI_B, fill=TEXT)
    for i, (label, key, scale, fmt) in enumerate((("Problem-site F1", "problem_f1", 1, "+.3f"),
                                                  ("Decisions matching the maintainer, points", "decision_accuracy",
                                                   100, "+.1f"),
                                                  ("Verifier class accuracy, points", "verifier_accuracy", 100, "+.1f"),
                                                  ("Maintainer corrections per run", "mistakes", 1, "+.1f"),
                                                  ("Repository verdicts right, points", "verdict_accuracy", 100,
                                                   "+.1f"))):
        m, lo, hi = _ci([(by["meko", x][key] - by["baseline", x][key]) * scale for x in seeds])
        y = 175 + i * 56
        d.text((100, y), label, font=UI_M, fill=TEXT)
        d.text((900, y), f"{m:{fmt}}", font=UI_M, fill=RED if (m < 0) != (key == "mistakes") else GREEN)
        d.text((1150, y), f"{lo:{fmt}} to {hi:{fmt}}", font=UI_M, fill=DIM)
    labs = corpus.labels()
    repos = sorted({k.split("|")[0] for k in labs})
    fail = sum(corpus.repo_verdict(x, labs) == "FAIL" for x in repos) / len(repos)
    errs = sorted({e.split(":")[0] for r in rows for e in r["verdict_errors"]})
    notes = [f"NONE called SAME_ORIGIN: Meko {conf['meko'].get('NONE>SAME_ORIGIN', 0)}, baseline "
             f"{conf['baseline'].get('NONE>SAME_ORIGIN', 0)} (both are problem sites)",
             f"Unsafe downloads called PINNED: Meko {conf['meko'].get('NONE>PINNED', 0) + conf['meko'].get('SAME_ORIGIN>PINNED', 0)}"
             f", baseline {conf['baseline'].get('NONE>PINNED', 0) + conf['baseline'].get('SAME_ORIGIN>PINNED', 0)}",
             f"Verdicts: always answering FAIL would score {fail * 100:.0f}%; every wrong verdict is on "
             f"{', '.join(errs) or 'none'}"]
    for i, n in enumerate(notes):
        d.text((100, 490 + i * 56), "•  " + n, font=UI_M, fill=TEXT)
    mv.add(img, 15)


def s_v2(mv: Movie, D: dict) -> None:
    p = ROOT / "docs" / "results-v2.json"
    if not p.exists() or not (ROOT / "docs" / "frontier.png").exists():
        print("no v2 results yet")
        return
    v2 = json.loads(p.read_text(encoding="utf-8"))
    v1 = [r for r in D["rows"] if r["mode"] == "meko"]
    a2, a1 = (st.mean(r["verifier_accuracy"] for r in rs) * 100 for rs in (v2, v1))
    img, d = base(f"We tried to close the gap: a post-hoc Meko v2 ({len(v2)} runs, declared before them) always shows the "
                  f"Verifier the handbook's NONE shapes and hides weak lessons. It {'widened' if a2 < a1 else 'changed'} "
                  f"the gap (Verifier {a2:.1f}% vs v1's {a1:.1f}%). v1 stays the result.",
                  "Tokens against quality")
    fit_shot(img, ROOT / "docs" / "frontier.png", (80, 100, 1840, 880))
    mv.add(img, 12)


def s_chart(mv: Movie, D: dict) -> None:
    img, d = base("As the team audits more repositories, the baseline's prompts carry the whole handbook and a "
                  "growing blackboard every time; Meko sends only what matches, so the gap widens with scale.",
                  "Reduction at different scales")
    fit_shot(img, ROOT / "docs" / "tokens-by-scale.png", (80, 100, 1840, 900))
    mv.add(img, 10)


def s_shot(mv: Movie, name: str, caption: str, scene: str, seconds: float, crop=None) -> None:
    p = SHOTS / name
    if not p.exists():
        print("missing shot", p)
        return
    img, d = base(caption, scene)
    fit_shot(img, p, (60, 90, 1860, 900), crop)
    mv.add(img, seconds)


def s_terminal(mv: Movie, name: str, title: str, caption: str, scene: str, seconds: float) -> None:
    p = DEMO / name
    if not p.exists():
        print("missing", p)
        return
    lines = p.read_text(encoding="utf-8").splitlines()
    img, d = base(caption, scene)
    box(d, (60, 100, 1860, 900))
    d.text((90, 114), title, font=UI_S, fill=DIM)
    y = 160
    for ln in lines:
        for part in textwrap.wrap(ln, 128) or [""]:
            if y > 860:
                break
            col = (GREEN if "same answer" in part else
                   RED if "simulated crash" in part or "DIFFERENT" in part else
                   BLUE if part.startswith(("$", "resume", ">")) else TEXT)
            d.text((90, y), part, font=MONO_S, fill=col)
            y += 28
    mv.add(img, seconds)


def s_ablation(mv: Movie, D: dict) -> None:
    sums = []
    for r in [f"meko-s{i}" for i in range(1, 11)]:
        p = ROOT / "reports" / r / "ablation.json"
        if p.exists():
            sums.append(json.loads(p.read_text(encoding="utf-8"))["summary"])
    if not sums:
        print("missing ablation")
        return
    img, d = base("Counterfactual replay: every Scout and Verifier decision that used team lessons was asked again from "
                  "its Meko prompt artifact without them. Same model, temperature 0, scored against the labels.",
                  "Did the shared memory matter?")
    heads = ["Run", "Replayed", "Changed", "Lessons fixed it", "Lessons broke it", "Right with / without"]
    xs = [100, 420, 680, 920, 1220, 1500]
    for x, h in zip(xs, heads):
        d.text((x, 130), h, font=UI_B, fill=DIM)
    tot = {k: 0 for k in ("replayed", "changed", "helped", "hurt", "right_with", "right_without")}
    for i, sm in enumerate(sums):
        y = 185 + i * 50
        vals = [sm["run"], str(sm["replayed"]), str(sm["changed"]), str(sm["helped"]), str(sm["hurt"]),
                f"{sm['right_with']} / {sm['right_without']}"]
        for k in tot:
            tot[k] += sm[k]
        for j, (x, v) in enumerate(zip(xs, vals)):
            d.text((x, y), v, font=UI_M, fill=GREEN if j == 3 else RED if j == 4 else TEXT)
    y = 185 + len(sums) * 50 + 20
    d.line((100, y - 10, 1820, y - 10), fill=BORDER, width=2)
    vals = ["all", str(tot["replayed"]), str(tot["changed"]), str(tot["helped"]), str(tot["hurt"]),
            f"{tot['right_with']} / {tot['right_without']}"]
    for j, (x, v) in enumerate(zip(xs, vals)):
        d.text((x, y), v, font=UI_B, fill=GREEN if j == 3 else RED if j == 4 else TEXT)
    d.text((100, y + 80), f"The maintainer's corrections, remembered in Meko, fixed {tot['helped']} answers and broke "
                           f"{tot['hurt']}.", font=UI_L, fill=MEKO_C)
    d.text((100, y + 145), "Each replay is recorded as an auditor turn in Meko; per-decision detail in "
                           "reports/<run>/ABLATION.md.", font=UI_S, fill=DIM)
    mv.add(img, 14)


def s_close(mv: Movie, D: dict) -> None:
    a = D["agg"]
    red = (1 - a["meko"]["sum_tokens"] / a["baseline"]["sum_tokens"]) * 100
    sums = [json.loads(p.read_text(encoding="utf-8"))["summary"]
            for p in sorted((ROOT / "reports").glob("meko-s*/ablation.json"))]
    abl = (sum(x["helped"] for x in sums), sum(x["hurt"] for x in sums))
    img, d = base()
    center(d, 0, W, 260, "PinDesk", UI_XL)
    lines = [f"{a['baseline']['sum_tokens'] / a['meko']['sum_tokens']:.2f}x ({red:.1f}%) fewer tokens over "
             f"{a['meko']['tasks']} repository audits; quality not equal: problem-site F1 "
             f"{a['baseline']['problem_f1']:.3f} vs {a['meko']['problem_f1']:.3f}",
             "every decision a Meko turn: reasoning, plan, retrieved context, call trace, prompt artifact",
             f"lessons shared by all four agents: replayed without them, {abl[0]} answers get worse and {abl[1]} "
             "get better",
             "audit report, explain page, replay and resume, built from Meko's trace data",
             "",
             "github.com/emilhuseyn/contextcon-meko   ·   py -m pindesk run --mode meko --seed 1"]
    for i, ln in enumerate(lines):
        center(d, 0, W, 400 + i * 56, ln, UI_M, TEXT if i < 4 else BLUE)
    mv.add(img, 9)


def main(frames: str, out: str) -> None:
    D = load()
    mv = Movie(Path(frames))
    s_title(mv, D)
    s_problem(mv, D)
    s_team(mv, D)
    s_shot(mv, "meko-trace.png", "Meko's web UI, unchanged: one Verifier decision as a Meko turn, with the "
           "context_search calls it made, the lessons it saw on the memory map, its reasoning and plan.",
           "Every decision is a Meko turn", 12, crop=(260, 180, 1900, 1000))
    s_shot(mv, "meko-metrics.png", "One run's datapack in Meko: the handbook as a 34-chunk knowledge base, the team's "
           "memories (shared and promoted), 85 conversations, 313 context searches.", "Meko datapack", 8,
           crop=(260, 200, 1900, 720))
    s_modes(mv, D)
    s_race(mv, D)
    s_results(mv, D)
    s_factor(mv, D)
    s_quality(mv, D)
    s_v2(mv, D)
    s_chart(mv, D)
    s_shot(mv, "meko-memories.png", "The lessons the Curator wrote from the maintainer's corrections, in Meko's shared "
           "memory: every agent's context_search can return them.", "Shared memory", 8)
    s_shot(mv, "meko-collective.png", "A lesson that a second repository teaches again, or confirms, is promoted with "
           "memory_promote to the datapack's collective memory and becomes part of its knowledge.",
           "Collective memory", 8)
    s_ablation(mv, D)
    s_shot(mv, "explain-top.png", "pindesk explain: one decision in plain language for a non-engineer, built from "
           "the Meko turn and the prompt artifact.", "Explain this decision", 9)
    s_shot(mv, "audit.png", "pindesk audit: the audit report, generated from Meko's trace data and SQL over the "
           "YugabyteDB ledger. 155 decisions, every one with a Meko trace, 0 missing.", "Audit report", 8)
    s_terminal(mv, "resume.txt", "terminal: stop a run, then resume it from its Meko checkpoint",
               "FAIL is each repository's verdict (it has unsafe downloads), not an error. The run stops after 4 "
               "repositories and resumes from the checkpoint artifact in its Meko conversation.", "Resume", 9)
    s_terminal(mv, "ledger.txt", "terminal: SQL over the YugabyteDB ledger",
               "Every run in YSQL: decisions joined to their Meko turns, sites with the maintainer's labels, lessons.",
               "YugabyteDB ledger", 9)
    s_close(mv, D)
    print(f"video length {mv.total():.1f} s")
    mv.write(Path(out))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
