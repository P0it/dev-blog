---
description: 「AI Agent, 기초부터 하나씩」(agent-basics) 형식으로 글 한 편을 만들어 발행 — 한 열 읽기, 나·프로그램·LLM 세로 줄 그림, 질문 → 큰 답 한 줄 → 그림 → 짧은 문단, 코드 ↔ 설명 색 짝. 계획 문서의 편 번호나 새 주제를 받는다
---

# /basics — 한 열로 읽히는 입문 글

입력: **$ARGUMENTS**

- **편 번호** — "18편" 또는 "docs/series/agent-basics.md 18편". 계획 문서의 그 편 줄(질문·얹는 칸·개발자 핵심·이어 볼 편)이 출발점이다.
- **새 주제** — "Agent 비용 줄이는 법". 계획 문서에 줄을 먼저 더하고(질문·얹는 칸·핵심) 사용자에게 한 줄로 알린 뒤 쓴다.

이 형식은 사용자가 2026-11-24~26 에 "기존 글이 잘 안 읽힌다"는 지적에서 시작해 한 편씩 고쳐 가며 정했다. `/study`(섹션마다 다른 배치,
조작 그림)와 다르다. **원본 규약은 `docs/series/agent-basics.md` 「형식」 표와 색표**이고, 이 커맨드는 그 규약대로 만드는 절차다.
규약이 바뀌면 그 문서를 고치고 이 파일은 절차만 맞춘다. 글 전체 규약(말투·퇴고·강조)은 `POSTING.md` 2장·2-1·2-4·5-0 을 따른다.

## 0. 먼저 읽는다

1. `docs/series/agent-basics.md` — 「형식」 표 전부, 코드 ↔ 설명 색표, 편 목록(앞 편까지 그림에 무엇이 있었는지).
2. `POSTING.md` 2-1 필기 문법(굵게·민트·노란 형광펜), 2-4 점검표(특히 21~24), 5-0 눈높이.
3. 견본 원고 두 편: `auto-drafts/posts/llm-tool-agent-first-step.html`(1편, 세로 줄 그림·응답 카드·코드), `auto-drafts/posts/langgraph-state-node-edge-basics.html`(10편, 그래프 그림).

## 1. 근거 확인 (기억으로 쓰지 않는다)

- 쓸 API·SDK·라이브러리의 **현재 버전과 필드 이름을 이번 세션에서 확인**한다. PyPI 버전, 공식 문서(`docs.langchain.com` 의 `.md`, `py.sdk.modelcontextprotocol.io/llms-full.txt` 처럼 통째로 받을 수 있는 문서는 curl 로 받아 grep).
- 확인 못 한 것은 본문에 단정해 쓰지 않는다. 참고 자료 링크는 `curl -sL -o /dev/null -w '%{http_code}'` 로 200 을 확인한다.
- provider 균형: 예시는 Claude 와 OpenAI 를 섞고, 이름이 다르면 둘 다 적는다(`stop_reason` / `finish_reason`).

## 2. 뼈대

```
npm run basics -- new <편 번호> <slug> "<제목>"                          # agent-basics
npm run basics -- new <편 번호> <slug> "<제목>" --series agent-at-work    # 「Agent를 일하게 만들기」
```

같은 형식을 쓰는 시리즈는 `scripts/agent-basics.mjs` 의 `SERIES` 표에 있다(계획 문서는 `docs/series/<슬러그>.md`). 새 시리즈를 이 형식으로 열면 그 표와 `scripts/check-page.mjs` 의 `ONE_COLUMN_SERIES` 에 슬러그를 더하고, 1편을 적재할 때 `series` 테이블 행을 만든다.

공통 스타일이 구워진 원고 뼈대가 `auto-drafts/posts/<slug>.html` 에 생긴다. 스타일은 손대지 않는다 — 고칠 일이 생기면 `scripts/agent-basics/style.css` 를 고치고 `npm run basics -- restyle` 로 시리즈 전체를 다시 굽는다(한 편만 고치면 나머지가 옛 모양으로 남는다).

## 3. 쓰기

**글 순서:** 리드(사용자가 겪는 장면 → 질문 두 개) → 섹션 5~7개 → 코드 섹션 → 참고 자료.

**섹션 하나:** `h2` 독자의 질문(작은 회색) → `p.rw-ans` 답 한 문장(크게) → 그림 → 짧은 문단 2~3개. 섹션 첫 문장이 답이다.

**넣지 않는다:** 안내 줄(먼저 알아야 할 것·새 낱말 N개·읽는 시간), 요약 상자, 용어 카드, 퀴즈·"소리 내어", 질문 번호표, 지어낸 무대·별명(방 안/밖, 도우미). 일상 예시는 쓰되 등장하는 것은 처음부터 실제 용어로.

**쉽게 들어가고 깊게 끝낸다:** 앞 섹션은 처음 보는 사람 눈높이, 뒤 섹션은 실제 요청·응답 형식, 분기 값 전부, 실패·비용·보안, provider 차이, 쓰지 말아야 할 때(`POSTING.md` 5-0).

**빌드업:** 여러 단계를 한 그림에 압축하지 않는다. 가장 단순한 한 번을 먼저 그리고, 다음 그림에서 한 가지만 더한다(그 사이에 "그럼 두 번째에는?" 한 줄).

**말:** 반복문의 한 회차는 "반복"("바퀴" ✗). 다른 편 번호("3편에서 본")를 쓰지 않고 사실을 다시 한 줄로 적는다. 연결어미 뒤 쉼표(`고,` `서,`)는 빼거나 문장을 끊는다.

### 그림 부품 (스타일은 이미 들어 있다 — 클래스만 쓴다)

| 부품 | 클래스 | 쓰는 곳 |
|---|---|---|
| 세로 줄 그림 | `.sq` (셋) · `.sq.two` (둘) · `.sq.agent` (프로그램+LLM 을 초록 바탕으로 묶어 Agent) | 누가 누구에게 무엇을 보내나. 이름표 `.rw-actor`(새로 등장하면 `.new`), 글 칸 `.sq-m.c12/.c23` + `.r/.l`(방향), 그 위 칸 `.rw-msg`(`.ask` 부탁 · `.ans` 답 · `.err` 실패), 실행 알약 `.sq-act`(`.off` 실패), 반복 묶음 `.sq-round[data-label]`, 요청 안 메시지 줄 `.mr` | **글 칸 머리는 `<i><b>보내는 쪽 → 받는 쪽</b> · 무엇</i>`**(요청·보내는 글·도구 부탁·도구 결과·답·답 전달), 이름표 `small` 은 역할 한 줄(프로그램 "도구를 실행", LLM "다음 할 일을 고름"), 실행 알약은 "프로그램이 ○○ 도구를 실행", 마지막 답은 LLM → 프로그램, 프로그램 → 사람 두 칸으로(2026-11-30 "누가 어떤 일을 하고 뭘 넘겨주는지 명확하지 않다"). 이름표 줄은 스크롤해도 내비 아래 붙어 있다(공통 스타일) || 막대 | `.pb` > `.pb-in` + `.pb-r`(`.on` 강조) > `span` 이름 · `i[style="--w: 62%"]` · `em` 값 | 크기·횟수·비용 비교 |
| 띠 | `.bk` > `.bk-row` > `span` + `.bk-bar` > `i[style="--f: 30"]`(`.c` 고정 · `.n` 노랑 · `.free` 빈 자리) · `.bk-key` | 한 칸을 나눠 쓰는 양(context window, 시간) |
| 그래프 | `svg.gr` + `.gr-node`(`.on` · `.warn`) · `.gr-term` · `.gr-e`(`.dash` LLM 판단) · `.gr-t`(`.b` · `.s` · `.l`) | 노드와 화살표. viewBox 폭 560, 화살촉은 `markerUnits="userSpaceOnUse"` |
| 메시지 목록 | `.ml` > `.ml-call[data-label]` > `.ml-row`(`.new` · `.miss`) + `.ml-out`(`.err`) | 호출마다 실려 가는 칸 |
| 응답·요청 카드 | `.rs` > `.rs-c`(`.ask`) > `b` 제목 + `.rs-j` JSON | 실제 형식 보여 주기 |
| 비교 카드 | `.cx` > `.cx-c[data-label]`(`.good` · `.bad`) | 좋은 예·나쁜 예 |
| 표 | `table` | 값 목록(분기 값, 옵션) — 그림으로 세지 않는다 |
| 노선도 | `svg.gr` 안 `.ln`(본선) · `.ln.opt`(조건부 갈래, 회색 점선) · `circle.stn`(`.on` LLM 역) · `svg.gr-ic`(`.on`) 역 위 아이콘 · `.gr-t.pen` 빨간 펜 글 | 순서가 정해진 흐름. 왼쪽 → 오른쪽, 역 이름은 두세 글자(폰에서 글자가 커진다). 견본: 「Agent를 일하게 만들기」 1편 |
| 도장 찍힌 영수증 | `.sp` > `.sp-set` > `b`(제목 + `small`) · `.sp-row` > `.sp-slip`(종이: 가게 이름 + `p` 금액 + `.sp-marks`) > `span.sp-m[data-n]` 도장(`.miss` 빠진 도장) · `.sp-pen` 펜 메모 | 같은 입력을 여러 번 처리한 순서 비교(워크플로 vs Agent). 도장 번호가 순서다. 처리 기록 줄(`.lg`)은 "행과 열 같고 방향을 모르겠다, 1·2·3장이 안 와닿는다"는 지적으로 접었다(2026-11-30) |
| 실사 사진 줄 | `.ph`(`style="--n: 3"`) > `.ph-i` > `img` + `span` 이름 | **실제 사진을 쓸 수 있는 자리면 꼭 쓴다**(실물·현장·화면이 나오는 예시, 2026-11-30 — "현장감이 드러난다"). 세 장까지(다섯 장은 많다). 저작권 자유 사진만(CC0·공개 도메인·CC BY·CC BY-SA — Wikimedia Commons·Flickr·Openverse), 개인정보가 보이면 뺀다, `npm run fetch:image` 로 다시 올리고 원본은 고치지 않는다. **출처는 사진 밑에 쓰지 않는다** — 표시가 필요하면 맨 끝 참고 자료에 `<li>사진: 작가 (라이선스 링크), …</li>` 한 줄로. 넣은 사진은 보고할 때 알린다 |
| 실물 위 펜 메모 | `.rc` > `.rc-paper`(영수증 같은 종이, `u` 빨간 밑줄 · `em` 동그라미 · `hr` · `p` 좌우 줄) + `.rc-notes` > `.rc-note`(빨간 메모 + `span` 회색 풀이) | "이 부분은 LLM, 이 부분은 코드"처럼 실물의 부분을 가리켜 나눌 때 |

**그림 규칙:** 둥근 상자 → 화살표 흐름도와 글 카드 비교는 쓰지 않는다(2026-11-30 "AI 슬롭" 지적, `POSTING.md` 5-9). 상자 그래프는 그래프 자체가 개념일 때만. 그림 있는 섹션이 절반 이상. 그래프의 글자가 화살표·상자에 걸치지 않게 라벨 자리를 잡는다(폰에서는 글자가 커진다). 이름표는 실제 아이콘(`<svg><use href="#i-이름"/></svg>`, Lucide 이름)으로 — `npm run icons` 가 굽는다.

### 강조와 색

- 굵게 = 용어 첫 등장 · 민트 `<strong class="hl">` = 섹션에서 가져갈 한 문장(섹션당 0~1) · 노란 `<mark>` = 놓치기 쉬운 사실 구절(글당 3~6).
- 한 단락에 색 강조는 하나. **`mark` 안에 `code` 를 넣지 않는다.**
- **코드 ↔ 설명 색 짝:** 카드·그림·설명에 같은 낱말이 나오면 같은 색. 설명 칩 `<code class="ck ck-cyan">stop_reason</code>`, 카드 안 `<span class="ck ck-cyan">"stop_reason"</span>`, 이름표 `<b class="ck-t ck-blue">user</b>`. 시리즈 고정 낱말은 계획 문서 색표대로, 새 낱말은 남는 색 — 시리즈에 다시 나올 낱말이면 색표에 더한다.

### 코드

`div.cd` 안에 `<pre data-title data-hl=""><code class="language-python">` 한 블록(15~40줄)과 `ol.pg-code-notes`. 표지 `# ①` 는 줄 **위** 주석에(`data-hl` 은 bake 가 계산한다). 코드 안 `<`·`&` 는 `&lt;`·`&amp;`. 버전은 코드 아래 문단에 한 번 적는다. 쓴 뒤 Python 문법만이라도 확인한다(`python -c "import ast; ast.parse(...)"`).

## 4. 굽고 점검

```
npm run basics -- bake <slug>                 # 아이콘 스프라이트 + 코드 강조 줄
npm run lint:draft -- auto-drafts/posts/<slug>.html
npm run check:page -- <slug> <폴더>            # 데스크톱·모바일
npm run check:page -- <slug> <폴더> --dark
```

- `lint:draft` 에 걸린 쉼표·우회 표현·편 번호를 고친다.
- `check:page` 는 넘침·오류 0, 그림 섹션 절반 이상이어야 한다(이 시리즈는 "가운데 한 열 ≤ 절반" 을 재지 않는다).
- **화면을 직접 본다:** `npm run shot` 으로 데스크톱 1280 과 폰 390 에서 새 그림을 찍어 본다. 라벨이 잘리거나 겹치거나, 이름·값이 어설프게 줄바꿈되지 않았는지.
- 윤문은 이 세션이 `POSTING.md` 2-4 점검표로 직접 한다(서브에이전트 ✗, 2026-11-24 사용자 지시).

## 5. 발행

```
npm run thumb -- <slug>                                   # data-thumb 그림으로 썸네일
npm run draft -- push auto-drafts/posts/<slug>.html --publish
```

- 계획 문서의 그 편 줄에 제목과 slug 를 적고 상태를 `발행` 으로 고친다.
- 원고·계획 문서를 커밋하고 푸시한다(`CLAUDE.md` 커밋 규칙 — attribution 없음). 이미 발행한 편을 고치면 `--force` 로 다시 올린다.

## 6. 피드백을 받으면

한 편에 준 형식 지적은 **시리즈 전체**에 적용한다. 스타일이면 `style.css` → `restyle`, 원고 문장·구조면 17편을 훑어 같은 자리를 고친다.
그다음 `docs/series/agent-basics.md` 「형식」 표에 날짜와 지적·반영을 한 줄 더한다. 발행된 편은 `--force` 로 다시 올린다.
