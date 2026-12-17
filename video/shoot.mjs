// Full-resolution screenshots of local pages (the Meko web UI, the explain pages) for the demo video.
// Starts a headless Edge or Chrome with its own empty profile, follows a shot list, saves PNGs.
// Usage: node video/shoot.mjs shots.json        (Node 22+, for the built-in WebSocket)
// shots.json: [{"url": "...", "out": "video/shots/x.png", "click": ["Decision trace"], "wait": 2500,
//               "eval": "document.body.style.zoom = 1.5", "scroll": 0, "width": 1920, "height": 1080}]
import { spawn } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";

const BROWSERS = [
  process.env.PINDESK_BROWSER,
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome", "/usr/bin/chromium",
].filter(Boolean);
const exe = BROWSERS.find((p) => existsSync(p));
if (!exe) throw new Error("no Edge or Chrome found; set PINDESK_BROWSER");

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const port = 9333 + Math.floor(Math.random() * 500);
const profile = mkdtempSync(join(tmpdir(), "pindesk-shoot-"));
const proc = spawn(exe, ["--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  "--no-first-run", "--hide-scrollbars", "--force-device-scale-factor=1", "about:blank"], { stdio: "ignore" });

async function json(path, method = "GET") {
  for (let i = 0; i < 50; i++) {
    try { return await (await fetch(`http://127.0.0.1:${port}${path}`, { method })).json(); } catch { await sleep(200); }
  }
  throw new Error("browser did not start");
}

const target = await json("/json/new?about:blank", "PUT");
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r, { once: true }));
let id = 0;
const pending = new Map();
ws.addEventListener("message", (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
});
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const n = ++id;
  pending.set(n, (m) => (m.error ? reject(new Error(JSON.stringify(m.error))) : resolve(m.result)));
  ws.send(JSON.stringify({ id: n, method, params }));
});

const clickText = (text) => `(() => {
  const want = ${JSON.stringify(text)};
  const els = [...document.querySelectorAll('button, a, summary, [role=button], div, span')]
    .filter((e) => e.innerText && e.innerText.trim().startsWith(want));
  const el = els.sort((a, b) => a.innerText.length - b.innerText.length)[0];
  if (el) { el.click(); return true; } return false; })()`;

try {
  for (const shot of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
    const w = shot.width || 1920, h = shot.height || 1080;
    await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
    await send("Page.navigate", { url: shot.url });
    await sleep(shot.wait || 2500);
    for (const c of shot.click || []) {
      await send("Runtime.evaluate", { expression: clickText(c) });
      await sleep(900);
    }
    if (shot.eval) {
      await send("Runtime.evaluate", { expression: shot.eval });
      await sleep(600);
    }
    if (shot.scroll) {
      await send("Runtime.evaluate", { expression: `(document.querySelector('main') || document.scrollingElement)` +
        `.scrollBy(0, ${shot.scroll}); window.scrollBy(0, ${shot.scroll})` });
      await sleep(600);
    }
    const { data } = await send("Page.captureScreenshot", { format: "png" });
    mkdirSync(dirname(shot.out), { recursive: true });
    writeFileSync(shot.out, Buffer.from(data, "base64"));
    console.log("shot", shot.out);
  }
} finally {
  ws.close();
  proc.kill();
}
