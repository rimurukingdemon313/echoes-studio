// node sweep.mjs [from] [to] : four frames of every waiting short onto sheets out/sweep-<n>.jpg, to see them all at once. Needs out/bundle (npx remotion bundle src/index.ts --out-dir=out/bundle)
// and CHROME, the path of a headless Chrome. About 45 seconds for ten shorts; run it in parts.
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import { readFileSync, mkdirSync, rmSync } from "fs";
import { execFileSync } from "child_process";
import { cpus } from "os";
const done = JSON.parse(readFileSync("../studio/published.json")), all = JSON.parse(readFileSync("films/queue.json")).filter((e) => e.kind === "short" && !done[e.slug]).slice(+(process.argv[2] || 0), +(process.argv[3] || 999));
const exe = process.env.CHROME;
rmSync("out/sweep", { recursive: true, force: true }); mkdirSync("out/sweep", { recursive: true });
const jobs = all.flatMap((e, i) => [0, 0.35, 0.6, 0.97].map((t, q) => ({ comp: e.comp, frame: Math.floor(e.frames * t), out: `out/sweep/${String(i * 4 + q).padStart(4, "0")}.jpg` })));
const next = jobs[Symbol.iterator]();
await Promise.all(Array.from({ length: Math.max(1, cpus().length) }, async () => {
  const b = await openBrowser("chrome", { browserExecutable: exe });
  for (const j of next) { try { const composition = await selectComposition({ serveUrl: "out/bundle", id: j.comp, puppeteerInstance: b }); await renderStill({ serveUrl: "out/bundle", composition, frame: j.frame, output: j.out, scale: 0.2, imageFormat: "jpeg", puppeteerInstance: b }); } catch (x) { console.log("FAILED", j.comp, j.frame, String(x).slice(0, 160)); } }
  await b.close({ silent: true });
}));
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", "1", "-i", "out/sweep/%04d.jpg", "-vf", "tile=12x5", "out/sweep-%d.jpg"]);
console.log(all.map((e, i) => `${i}:${e.comp.replace("-short", "")}`).join(" "));
