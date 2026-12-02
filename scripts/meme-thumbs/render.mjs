// gen.py 가 만든 all.html 에서 편마다 1200×630 JPEG 를 찍는다 → <임시폴더>/meme-thumbs/o<번호>.jpg
import { chromium } from "playwright";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
const dir = join(tmpdir(), "meme-thumbs");
const ids = [...readFileSync(join(dir, "all.html"), "utf8").matchAll(/id="t([\w-]+)"/g)].map((m) => m[1]);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 700 } });
await p.goto(pathToFileURL(join(dir, "all.html")).href);
await p.waitForTimeout(1500);
for (const n of ids) await p.locator(`#t${n} .th`).screenshot({ path: join(dir, `o${n}.jpg`), type: "jpeg", quality: 86 });
await b.close();
console.log(`✓ ${ids.length}장 → ${dir}`);
