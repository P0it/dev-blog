// 한 열 입문 형식(/basics) 원고 도구. 규약: docs/series/agent-basics.md 「형식」, 절차: /basics
// 이 형식을 쓰는 시리즈는 아래 SERIES 표(agent-basics, agent-at-work, agent-sdk-handson, agent-in-production, llm-infra-inside, llm-service-basics). 스타일 한 벌을 함께 쓴다.
//
//   npm run basics -- new <편 번호> <slug> "<제목>" [--series agent-at-work]
//                                                     새 원고 뼈대(프런트매터 + 공통 스타일 + 섹션 틀). 시리즈 기본값은 agent-basics
//   npm run basics -- restyle [slug ...]             공통 스타일(scripts/agent-basics/style.css)을 다시 굽는다.
//                                                     slug 를 안 주면 SERIES 표의 원고 전부
//   npm run basics -- bake <slug ...>                아이콘 스프라이트와 코드 강조 줄(data-hl)만 다시 계산한다
//
// 원고(auto-drafts/posts/<slug>.html)가 원본이다. 스타일은 원고의 첫 <style> 블록에 들어 있고 restyle 이 통째로 바꾼다.
// 코드 블록의 data-hl 은 "# ①" 같은 표지 주석 바로 다음 줄로 계산한다(POSTING 5-7 — 표지는 줄 위 주석에).
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";
import { execFileSync } from "node:child_process";

const ROOT = process.cwd();
const POSTS = join(ROOT, "auto-drafts", "posts");
const STYLE = readFileSync(join(ROOT, "scripts", "agent-basics", "style.css"), "utf8").trim();
const argv = process.argv.slice(2);
const si = argv.indexOf("--series");
const SERIES_OPT = si >= 0 ? argv.splice(si, 2)[1] : "agent-basics";
const [cmd, ...args] = argv;
const file = (slug) => join(POSTS, `${slug}.html`);
// 이 형식을 쓰는 시리즈 — 원고 주석에 쓸 이름과 계획 문서
const SERIES = {
  "agent-basics": { name: "AI Agent, 기초부터 하나씩", plan: "docs/series/agent-basics.md" },
  "agent-at-work": { name: "Agent를 일하게 만들기", plan: "docs/series/agent-at-work.md" },
  "agent-sdk-handson": { name: "Agent, 직접 만들어 보기", plan: "docs/series/agent-sdk-handson.md" },
  "agent-in-production": { name: "Agent를 운영에 올리면", plan: "docs/series/agent-in-production.md" },
  "llm-infra-inside": { name: "LLM 인프라 들여다보기", plan: "docs/series/llm-infra-inside.md" },
  "llm-service-basics": { name: "LLM을 서비스에 붙여 보기", plan: "docs/series/llm-service-basics.md" },
};

const seriesSlugs = () => readdirSync(POSTS).filter((f) => f.endsWith(".html"))
  .filter((f) => {
    const m = readFileSync(join(POSTS, f), "utf8").split(/\r?\n---/)[0].match(/^series:\s*(\S+)\s*$/m);
    return m && m[1] in SERIES;
  })
  .map((f) => f.replace(/\.html$/, ""));

function restyle(s) {
  const at = s.indexOf("<!-- page -->");
  const a = s.indexOf("<style>", at), b = s.indexOf("</style>", a);
  if (at < 0 || a < 0 || b < 0) throw new Error("<!-- page --> 뒤에 <style> 블록이 없다");
  return s.slice(0, a) + `<style>\n${STYLE}\n</style>` + s.slice(b + "</style>".length);
}

function hl(s) {
  return s.replace(/<pre data-title="([^"]+)" data-hl="[^"]*"([^>]*)><code class="language-(\w+)">([\s\S]*?)<\/code><\/pre>/g, (m, t, rest, lang, code) => {
    const lines = code.split("\n"), out = [];
    lines.forEach((l, i) => { if (/^\s*#\s*[①-⑳]/.test(l)) out.push(i + 2); });
    return `<pre data-title="${t}" data-hl="${out.join(",")}"${rest}><code class="language-${lang}">${code}</code></pre>`;
  });
}

function bake(slug) {
  const f = file(slug);
  writeFileSync(f, hl(readFileSync(f, "utf8")));
  execFileSync(process.execPath, [join(ROOT, "scripts", "icon-sprite.mjs"), f], { stdio: "inherit" });
}

if (cmd === "new") {
  const [n, slug, title] = args;
  if (!n || !slug || !title) { console.error('사용법: npm run basics -- new <편 번호> <slug> "<제목>"'); process.exit(1); }
  if (existsSync(file(slug))) { console.error(`이미 있다: ${file(slug)}`); process.exit(1); }
  const S = SERIES[SERIES_OPT];
  if (!S) { console.error(`모르는 시리즈: ${SERIES_OPT} (${Object.keys(SERIES).join(", ")})`); process.exit(1); }
  const body = `---
title: ${title}
slug: ${slug}
excerpt: (필수) 카드·검색에 쓰일 두세 문장 요약
tags: [AI Agent]
category: ai
series: ${SERIES_OPT}
series_order: ${n}
---
<!-- page -->
<!-- ${S.name} ${n}편 — 계획 ${S.plan}, 절차 /basics -->
<style>
</style>
<!--ICONS-->

<div class="rw">
  <h1>${title}</h1>
  <ul class="rw-kw"><li>(이번 편 키워드 3~6개)</li></ul>
  <p class="rw-lead">(사용자가 겪는 장면 → 질문 두 개. 안내 줄·요약 상자 없이)</p>

  <section>
    <h2>(독자의 질문)</h2>
    <p class="rw-ans">(답 한 문장)</p>
    <figure data-figure data-thumb>
      <!-- 세로 줄 그림 .sq / 막대 .pb / 띠 .bk / 그래프 .gr / 메시지 목록 .ml / 응답 카드 .rs — /basics 「그림 부품」 -->
    </figure>
    <p>(짧은 문단)</p>
  </section>

  <section>
    <h2>코드로 쓰면 어떻게 되나요?</h2>
    <p class="rw-ans">(답 한 문장)</p>
    <div class="cd">
<pre data-title="main.py" data-hl=""><code class="language-python"># ① 표지는 줄 위 주석에
</code></pre>
<ol class="pg-code-notes">
  <li>①에 대한 해설</li>
</ol>
    </div>
  </section>

  <section>
    <h2>참고 자료</h2>
    <ul class="rw-refs">
      <li><a href="https://">공식 문서</a></li>
    </ul>
  </section>
</div>
`;
  writeFileSync(file(slug), restyle(body));
  console.log(`✓ ${file(slug)} — 쓴 뒤 npm run basics -- bake ${slug}`);
} else if (cmd === "restyle") {
  const list = args.length ? args : seriesSlugs();
  for (const slug of list) { writeFileSync(file(slug), restyle(readFileSync(file(slug), "utf8"))); bake(slug); }
  console.log(`✓ 공통 스타일 다시 구움: ${list.length}편`);
} else if (cmd === "bake") {
  if (!args.length) { console.error("사용법: npm run basics -- bake <slug ...>"); process.exit(1); }
  for (const slug of args) bake(slug);
} else {
  console.error("사용법: npm run basics -- new|restyle|bake …"); process.exit(1);
}
