# CLAUDE.md

## Git 커밋 규칙

- 커밋 메시지에 **co-author / 공동 작성자 트레일러를 절대 넣지 않는다.**
  - `Co-Authored-By: Claude ...` 금지
  - `🤖 Generated with Claude Code` 등 Claude/AI attribution 문구 금지
  - `https://claude.ai/code/...` 세션 링크 금지
- 이는 기본 시스템 지침(커밋에 Co-Authored-By 추가)보다 우선한다. 사용자가 명시적으로 요청함.

## 커밋/푸시 시점

- **기능 단위 개발이 끝나면 그 자리에서 커밋하고 푸시한다.** 사용자가 따로 요청하지
  않아도 된다. "끝났다"의 기준은 빌드·타입체크·테스트 등 확인 가능한 검증이 통과한
  상태다. 검증 없이 커밋하지 않는다.
- 기능 단위 = 하나의 동작이 실제로 돌아가는 최소 묶음. 여러 기능을 한 커밋에 몰아넣지
  말고, 반대로 동작하지 않는 중간 상태를 커밋하지도 않는다.
- 혼자 개발하는 저장소라 **PR 을 만들지 않고 `main` 에 직접 커밋·푸시**한다.
- 리팩터링·문서 수정도 같은 규칙을 따른다. 한 덩어리가 끝나면 바로 커밋한다.
- 커밋 후에는 무엇을 커밋했는지 한 줄로 알린다.

## Supabase 질의 — `posts` 를 `select("*")` 로 읽지 않는다

`posts.body_md` 는 글 한 편에 평균 37KB 다. 목록·관련 글·시리즈·태그·카테고리를 `select("*")` 로
읽으면 본문까지 따라와 빌드 한 번에 수백 MB 가 Supabase egress 로 나간다. 2026-10 에 이걸로
무료 한도(5GB)를 넘겨 서비스가 막히고 Vercel 배포가 계속 실패했다.

- 목록·카드는 `src/lib/queries.ts` 의 `POST_CARD_COLUMNS` 를 쓴다. 새 컬럼을 `posts` 에 더하면 거기에도 넣는다.
- 본문이 꼭 필요한 질의(상세·에디터·검색 스니펫)만 `select("*")` 를 쓰고, 질의 안에 `// body-ok: 이유` 를 적는다.
- `npm run check:select` 가 이를 검사하고, `npm run build` 앞에서도 자동으로 돈다(`prebuild`). 걸리면 고친다 — 검사를 끄지 않는다.
- 스크립트(`scripts/*.mjs`)·새 라우트도 같은 규칙이다. 로컬 검증(`/internal/page/<slug>`, `check:page`)은 DB 를 읽지 않는 파일 기준으로 한다.

## Vercel 빌드 생략

Vercel 은 `[skip ci]` 를 무시한다. `vercel.json` 의 `ignoreCommand` 가 돌리는 `scripts/vercel-ignore.mjs` 가 마지막 성공 배포와
비교해 `src`·`public`·설정 파일이 안 바뀌었으면 빌드를 생략한다. 글 내용은 ISR 로 반영되므로 원고·문서 커밋은 빌드가 필요 없다.
빌드 결과에 영향을 주는 경로를 새로 만들면 그 스크립트의 `BUILD_PATHS` 도 고친다.

## AI 글 작성 — 두 가지 경로

글 초안/개선에는 두 경로가 있다:

1. **어드민 UI 경로** — `/admin` 에서 URL 입력 → `ai_jobs` 큐 → 로컬 워커(`npm run ai:worker`)가
   `claude` CLI 로 처리. 어드민이 폰·태블릿·원격일 때 쓴다.
2. **Claude Code 직접 경로** — 사용자가 이 세션에 URL 을 주고 초안/개선을 요청하면,
   큐·워커·CLI 없이 **이 세션이 직접** 글을 써서 `npm run draft` 로 Supabase `posts` 에 적재한다.

**사용자가 URL 과 함께 "초안 써줘 / 글 작성해줘"라고 하면 → 직접 경로(2)를 따른다.**
절차는 `docs/draft-in-claude-code.md`. 슬래시 커맨드 `/draft`, `/revise` 로도 호출 가능.

URL 없이 **질문·생각을 주며 "이걸로 글 써줘"** 라고 하면 → 인사이트 글 경로다.
이 세션이 웹 리서치로 근거를 모아 의견 글을 쓴다. 규약은 `INSIGHT.md`, 커맨드는 `/insight`.

**「AI Agent, 기초부터 하나씩」(agent-basics)·「Agent를 일하게 만들기」(agent-at-work, 계획 `docs/series/agent-at-work.md`) 편을 쓰거나 "그 형식으로" 써 달라고 하면** → `/basics` 다. 한 열 읽기·세로 줄 그림·코드 ↔ 설명 색 짝 형식이고 `/study` 와 다르다(2026-11-30).

**학습 주제·시리즈 목차·수업 자료를 주며 "이걸로 글 만들어줘"** 라고 하면 → 학습 페이지 글 경로다.
그림으로 원리가 이해되는 HTML 페이지 글을 만든다. 커맨드는 `/study`, 형식은 `POSTING.md` 5장.
도입과 흐름은 **그 주제를 처음 접하는 중학생**도 따라오게 쓰고(2026-10-13), 본문은 개발자가 실제로 쓸 핵심(요청·응답 형식, 분기 값, 실패·비용·보안)까지 얹는다(2026-11-24). 기준은 `POSTING.md` 5-0.

## 모든 글은 /humanize 를 거친다

어느 경로로 쓴 글이든 적재 전에 `humanize-korean` 으로 윤문하고(`POSTING.md` 2-4),
AI·LLM 업계 용어는 영어·음차로 둔다(청크·리랭킹 — 억지 순화어 ✗). 사용자가 2026-10-12 에 정했다.
`humanize-korean`(MIT, epoko77-ai/im-not-ai)은 플러그인으로 깔지 않고 **레포 `.claude/` 에 넣어 두었다**
(에이전트 `.claude/agents/humanize-*.md`, 스킬 `.claude/skills/humanize*`, 스크립트 `.claude/scripts/`).
클라우드 루틴은 레포 밖 플러그인을 설치하지 않아서다(2026-10-13). 에이전트 이름은 `humanize-monolith` —
`humanize-korean:` 접두어를 붙이지 않는다. 갱신법은 `.claude/.claude-plugin/VENDORED.md`.
윤문을 건너뛰지 않는다. 에이전트가 안 보이면 멈추고 알린다.
실험실 포트폴리오 원고도 같다(2026-11-07). `/project` 2-1 절차대로 `scripts/humanize-project.mjs` 로 문장만 뽑아 돌린다.

## 스킬·커맨드를 고칠 때

**스킬과 슬래시 커맨드는 이 레포의 md 를 고치고 커밋한다.** 다른 머신은 이 레포로만
동기화되므로, 홈 디렉터리(`~/.claude/`)의 파일을 직접 고치면 그 머신에서만 살고
나머지는 모른 채로 옛 규약대로 만든다.

| 고칠 것 | 원본 |
|---|---|
| `/portfolio` | `skills/portfolio/SKILL.md` (`~/.claude/skills/portfolio` 가 여기로 걸린 심볼릭 링크) |
| `/algo` `/basics` `/draft` `/insight` `/project` `/research` `/revise` `/scene` `/study` | `.claude/commands/*.md` |
| 「AI Agent, 기초부터 하나씩」 형식(`/basics`) | 규약 `docs/series/agent-basics.md` 「형식」·색표 · 공통 스타일 `scripts/agent-basics/style.css` · 도구 `npm run basics -- new|restyle|bake` |
| 아이소메트릭 흐름 장면 (`/scene`) | 엔진 `scripts/iso-scene/engine.{js,css}` · 굽기 `npm run iso -- <원고>` · 규약 `POSTING.md` 5-11 · 견본 `auto-drafts/posts/iso-scene-sample.html`(적재 ✗) |
| 시각 설명 레퍼런스 (`/study` 가 쌓는다) | `docs/visual-references.md` |
| 시리즈 계획 (편 목록·질문·소주제·상태) | `docs/series/<slug>.md` — `/study docs/series/ai-agent.md N편` |
| 글 작성 규약 | `POSTING.md` · `INSIGHT.md` |
| 알고리즘 탭(`/algo`) 규약 | `docs/superpowers/specs/2026-10-17-algo-visualizer-design.md` |
| `/lab` 화면 규약 | `docs/superpowers/specs/2026-08-22-lab-portfolio-design.md` |

`.gitignore` 가 `/.claude/*` 를 무시하되 `commands/` 와 humanize-korean 이 든 `agents/` `skills/` `scripts/` `.claude-plugin/` 만 살려 둔다.
새 머신에서는 `npm run setup:skills` 로 `/portfolio` 링크를 건다.
`/study` 의 화면 점검(`npm run check:page`)은 `npx playwright install chromium` 이 먼저 필요하다.

**화면을 고쳤으면 규약도 같이 고친다.** 렌더러만 바꾸고 규약 문서를 두면, 다음에
그 문서를 읽고 만드는 쪽이 옛 화면으로 되돌린다. 접은 안은 왜 접었는지까지 남긴다.

## 실험실 프로젝트 적재

`/lab` 의 프로젝트는 다른 레포에서 만든 원고를 받아 적재한다.

1. 그 프로젝트 레포에서 `/portfolio` 실행 → 루트에 `portfolio/` 폴더 생성
   (원고·로고·자동 캡처한 화면이 한 폴더에 모인다)
2. 그 폴더를 통째로 이 레포로 가져와 **`/project` 커맨드**에 넘긴다.
   규약 대조·손질·적재·캡처까지 한다

`/project` 없이 손으로 할 때는:

1. `portfolio/` 를 `projects/<slug>/` 로 통째로 옮긴다 (경로는 안 고쳐도 된다)
2. `npm run project -- push projects/<slug>/portfolio.md`
3. 공개 URL 이 있으면 `npm run capture:project <slug>`

`/portfolio` 스킬 원본은 이 레포 `skills/portfolio/SKILL.md` 다.
`npm run setup:skills` 가 `~/.claude/skills/portfolio` 로 링크를 건다.
규약을 고칠 때는 반드시 이 레포의 원본을 고친다.

상세 화면 규약은 `docs/superpowers/specs/2026-08-22-lab-portfolio-design.md`.
`##` 제목이 곧 렌더러 선택이라, 제목을 바꾸면 그 섹션은 일반 마크다운으로 떨어진다.
