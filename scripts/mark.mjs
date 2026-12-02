// 실제 웹 화면에 빨간 동그라미·밑줄·펜 메모·번호를 그려 넣고 잘라 찍는다 (/basics 「그림 만들기」, 2026-12-02)
//   npm run mark -- <spec.json> <out.png>
// spec: { url, w, h, wait, js, clip:{x,y,width,height}, full,
//         marks:[{ text, nth, exact, kind:"circle"|"under", note, dx, dy, num }] }
//   text  화면에서 찾을 글자. exact 면 글자 노드 전체가 같을 때만(128B 안의 8B 같은 오인 방지), nth 는 몇 번째
//   note  표시 오른쪽에 쓸 빨간 메모(dx·dy 로 옮김). 메모가 겹치면 num("1") 번호만 붙이고 설명은 원고 .rc-notes 로
// 전제: npx playwright install chromium. 결과는 npm run capture -- upload <png> 로 올린다.
import { chromium } from "playwright";
import { readFileSync } from "node:fs";
const [specFile, out] = process.argv.slice(2);
const S = JSON.parse(readFileSync(specFile, "utf8"));
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: S.w || 1200, height: S.h || 1000 }, deviceScaleFactor: 2 });
await p.goto(S.url, { waitUntil: S.load || "networkidle", timeout: 60000 });
await p.waitForTimeout(S.wait || 2000);
if (S.js) { await p.evaluate(S.js); await p.waitForTimeout(S.afterJs || 0); }
const rects = await p.evaluate((marks) => {
  const res = [];
  const walker = () => document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (const m of marks) {
    let n, seen = 0, done = false;
    const tw = walker();
    while (!done && (n = tw.nextNode())) {
      const t = n.nodeValue; let i = -1;
      if (m.exact && t.trim() !== m.text) continue;
      while ((i = t.indexOf(m.text, i + 1)) >= 0) {
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + m.text.length);
        const bb = r.getBoundingClientRect();
        if (bb.width === 0) continue;
        if (seen++ === (m.nth || 0)) { res.push({ ...m, x: bb.x + scrollX, y: bb.y + scrollY, w: bb.width, h: bb.height }); done = true; break; }
      }
    }
    if (!done) res.push({ ...m, missing: true });
  }
  const red = "#d4553f";
  for (const r of res) {
    if (r.missing) continue;
    const d = document.createElement("div");
    const pad = r.kind === "under" ? 0 : 6;
    Object.assign(d.style, { position: "absolute", zIndex: 99999, pointerEvents: "none", left: (r.x - pad - 3) + "px", top: (r.y - pad + (r.kind === "under" ? r.h - 1 : 0)) + "px", width: (r.w + pad * 2 + 6) + "px", height: (r.kind === "under" ? 0 : r.h + pad * 2) + "px",
      border: r.kind === "under" ? "none" : `2.5px solid ${red}`, borderBottom: `2.5px solid ${red}`, borderRadius: r.kind === "under" ? "0" : "50%", transform: r.kind === "under" ? "" : "rotate(-2deg)" });
    document.body.appendChild(d);
    if (r.num) {
      const c = document.createElement("div");
      c.textContent = r.num;
      Object.assign(c.style, { position: "absolute", zIndex: 99999, left: (r.x + r.w + pad - 4) + "px", top: (r.y - pad - 14) + "px", width: "22px", height: "22px", borderRadius: "50%", background: red, color: "#fff", font: "700 14px/22px sans-serif", textAlign: "center" });
      document.body.appendChild(c);
    }
    if (r.note) {
      const t = document.createElement("div");
      t.textContent = r.note;
      Object.assign(t.style, { position: "absolute", zIndex: 99999, left: (r.x + r.w + 14 + (r.dx || 0)) + "px", top: (r.y + (r.dy || 0)) + "px", color: red, font: "600 17px 'Pretendard', 'Noto Sans KR', sans-serif", whiteSpace: "nowrap", background: "rgba(255,255,255,.92)", padding: "1px 6px", borderRadius: "4px" });
      document.body.appendChild(t);
    }
  }
  return res;
}, S.marks || []);
for (const r of rects) if (r.missing) console.error("못 찾음:", r.text);
await p.screenshot({ path: out, clip: S.clip, fullPage: !!S.full });
await b.close();
console.log("saved", out);
