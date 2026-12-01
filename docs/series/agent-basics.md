# AI Agent, 기초부터 하나씩 — 시리즈 계획

LLM·Agent·RAG 를 처음 접하는 사람이 개발자로서 직접 짤 수 있는 데까지 가는 입문 트랙이다. 사용자가 2026-11-24 에
"기존 시리즈는 잘 안 읽힌다"고 해서 시안을 만들었고,
2026-11-25 에 기존 26편(`ai-agent`)을 고치지 않고 **새 트랙으로** 쓰기로 했다. 이 문서가 시리즈의 원본이다. 편을 만들 때마다 상태 칸을 고친다.

- **series 슬러그:** `agent-basics`. frontmatter 에 `series: agent-basics`, `series_order: N`.
  `/admin/series` 의 행은 1편을 적재할 때 만든다(빈 시리즈가 목록에 먼저 뜨지 않게).
- **독자:** 예상 독자는 개발자지만 LLM 용어는 처음이다. 도입과 흐름은 처음 접하는 사람 눈높이로, 본문은 개발자가 실제로 쓸 핵심까지(`POSTING.md` 5-0, 2026-11-24).
- **기존 `ai-agent` 시리즈와의 관계:** 주제가 겹치는 편은 끝에 "더 깊이 보기"로 그 편을 잇는다. 기존 글은 고치지 않는다.
- **근거:** 공식 문서·스펙·원저자 글(`ai-agent.md` 의 근거 우선순위와 같다). 편마다 쓰기 직전에 버전·필드 이름·권장 방식을 공식 문서로 다시 확인한다.
- **provider 균형:** 예시와 코드는 Claude 와 OpenAI 를 섞는다. 필드 이름이 다르면 둘 다 적는다(`stop_reason` / `finish_reason`).

## 형식 — 시안에서 정한 것

| 사용자 지적 (2026-11-24) | 반영 |
|---|---|
| 좌우에 다른 요소가 있어 시선이 번갈아 간다 | **한 열(680px), 모든 블록이 같은 왼쪽 선.** 위에서 아래로만 읽는다 |
| 개념을 모르니 그림도 안 들어온다 | **같은 그림 하나를 시리즈 끝까지 키운다.** 세로 줄 세 개(나 · 프로그램 · LLM)와 그 사이를 오가는 칸. 편마다 새 칸 하나만 "새로 등장"으로 얹는다 |
| 흐름은 좋아졌지만 교재 같다 | 안내 줄(먼저 알아야 할 것·새 낱말 N개·읽는 시간)·요약 상자·용어 카드·퀴즈를 넣지 않는다(`POSTING.md` 5-0) |
| 방 안·방 밖, 도우미 같은 지어낸 이름이 별로다 | 일상 예시(떡볶이 주문)는 쓰되 등장하는 것은 처음부터 실제 용어로 부른다(LLM · 프로그램 · 도구 · Agent) |
| Agent 안에도 LLM 이 있지 않나 | 가운데 줄은 "프로그램(개발자가 짠 코드)", 프로그램 + LLM + 도구를 감싼 옅은 초록 바탕이 Agent. 판단은 LLM, 실행은 코드 |
| 너무 짧고 추상 개념에서 겉돈다 | 쉬운 도입 뒤에 실제 형식·분기 값·실패·비용·보안을 같은 그림 위에 얹는다. 편 끝 무렵에 그림의 칸이 코드의 어느 줄인지 잇는 짧은 코드 한 블록 |
| (2026-11-24) 그림에 빌드업이 없다 — 3칸을 묶어 보내는 그림이 처음부터 나온다 | 한 번(1칸)을 먼저 그리고, 다음 그림에서 같은 장면에 한 가지만 더해 묶음으로 보인다(`POSTING.md` 5-6 "빌드업"). 2편 첫 섹션이 견본 |
| (2026-11-25) "바퀴가 아니라 반복 아닌가?" | Agent 반복문의 한 회차는 "반복"으로 쓴다(첫 번째 반복, 반복할 때마다, 반복 횟수 한도). "바퀴"는 쓰지 않는다 |
| (2026-11-25) 형광펜 안에 코드 칩이 겹쳐 보인다 | 형광펜(`mark`) 안에 `code` 를 넣지 않는다. 코드 낱말은 형광펜 밖에 두고 뒤의 사실 구절만 칠한다 |
| (2026-11-25) 세로 줄 그림(`.sq`)의 간격이 좁아 빡빡하다 | 칸 사이 30px(모바일 22px), 이름표 아래 18px, 글 칸 안쪽 여백 10×14px, 글 칸과 화살표 사이 10px, 반복 상자 위아래 36·22px, 그림 위아래 8·48px |
| (2026-11-26) 막대 그림의 이름·값이 어설프게 줄바꿈되고 줄 사이가 너무 벌어진다 | 막대 그림(`.pb`)·띠 그림(`.bk`)은 그림 전체가 한 격자를 써서 이름 칸 폭을 가장 긴 이름에 맞추고, 이름·값은 줄바꿈하지 않는다(`white-space: nowrap`), 줄 높이 1.4. 값은 고정폭 글꼴 대신 본문 글꼴의 고른 숫자(`tabular-nums`) — 한글이 섞이면 고정폭 글꼴이 "약  4배"처럼 벌어진다 |
| (2026-11-30, 「Agent를 일하게 만들기」 1편) 둥근 상자 → 화살표 흐름도는 "좋은데 너무 AI틱한 AI 슬롭", 글 카드 비교는 시각자료가 약하다 | 상자 그래프(`.gr` 노드 상자)는 그래프 자체가 개념일 때(LangGraph 노드·엣지)만 쓴다. 순서가 정해진 흐름은 **노선도**(굵은 선 + 역, LLM 역만 초록, 조건부 갈래는 회색 점선), 같은 입력을 여러 번 처리한 차이는 **처리 기록**(`.lg`, 줄마다 단계 알약), "이건 LLM·이건 코드" 같은 구분은 **실물 위 펜 메모**(`.rc`, 영수증에 빨간 밑줄·동그라미 + 옆 메모)로 그린다(`POSTING.md` 5-9). 지어낸 숫자 막대 대신 원리를 보이는 띠(호출마다 다시 보내는 글이 쌓이는 `.bk`) |
| (2026-11-30) 영수증 펜 메모 그림이 "대박, 이런 걸 원했다", 진짜 실사가 있으면 더 좋겠다 — 저작권 없는 사진을 적재적소에 쓰면 콘텐츠가 풍부해지고 AI 티가 안 난다. 다섯 장은 많다 | 실물이 주장의 근거가 되는 자리에 실사 사진 줄(`.ph`)을 세 장까지 둔다. 펜 메모 그림과 짝으로(사진 = 실제 모습, 펜 메모 = 어디를 누가 읽나). 찾는 곳·라이선스·출처 표시·승인 절차는 `/basics` 그림 부품 표 |
| (2026-11-30) 글 짜임은 술술 읽히는데 시각자료의 완성도·창의성이 부족하다. 처리 기록 줄은 행과 열 같고 방향을 모르겠다. 세로 줄 그림은 수직 진행·계층·Agent 바탕은 좋지만 누가 어떤 일을 하고 뭘 넘겨주는지 명확하지 않다 | 처리 기록 → **도장 찍힌 영수증**(도장 번호가 순서, 빠진 도장은 빨간 점선). 세로 줄 그림의 **글 칸 머리에 "보내는 쪽 → 받는 쪽 · 무엇"**, 이름표에 역할 한 줄, 마지막 답도 LLM → 프로그램 → 사람 두 칸 (이름표 줄 스크롤 고정은 Agent 바탕 모서리가 일그러져 접음). 실사 사진은 쓸 수 있으면 꼭 쓰고 출처는 맨 끝 참고 자료에(`/basics` 그림 부품 표) |
| (2026-11-30) 도장 영수증도 워크플로는 정적, Agent는 동적인 느낌이 별로 안 난다 | 정적·동적 비교는 **레일과 경로**로 그린다: 위는 세 장이 판박이인 직선 레일, 아래는 같은 역을 흩어 놓고 장마다 모양이 다른 점선 경로(번호 = 순서, 건너뛴 역은 빨간 점선). 움직임 없이 선의 모양으로 차이를 보인다 |
| (2026-11-30) 레일과 경로 그림에서 워크플로·Agent 구분과 세 칸 사이 구분이 흐리다, 아이콘 범례는 시선이 오가서 좋지 않다 | 워크플로 = 회색 테두리 구역, Agent = 세로 줄 그림과 같은 초록 바탕 구역, 칸 사이 점선 구분선. 범례 없이 역마다 이름을 바로 단다. **그림에 따로 떨어진 범례를 두지 않는다** — 이름은 대상 옆에 |
| (2026-11-30) 안 간 역 원 안으로 점선이 비쳐 보인다, 테두리나 선은 저렇게 진하지 않아도 된다 | 안 간 역(`.stn.dim`)은 투명도 대신 채움을 그대로 두고 테두리만 옅게. 노선·역 테두리는 진한 검정 3~4px → 회색(`--fg-neutral`) 2~2.5px |
| 부자연스러운 문장 | `POSTING.md` 2-4 점검표 21~24 와 `npm run lint:draft` |
| 강조 | 굵게 = 용어 첫 등장, 민트(`strong.hl`) = 섹션 결론 한 문장, 노란 형광펜(`mark`) = 놓치기 쉬운 사실 구절(`POSTING.md` 2-1 필기 문법) |
| (2026-12-01, 18편) 캡션 "왼쪽에서 오른쪽으로 갑니다"는 안 알려줘도 안다. "역"이라는 말이 이상하다. 노선도 빈 곳의 빨간 번호가 어디에 붙었는지 모르겠다 | 그림이 보여 주는 방향은 글로 말하지 않는다. 글에서는 "역" 대신 "단계". 번호는 가리키는 단계 원에 겹쳐 붙인다(`/basics` 「그림 만들기」 표) |
| (2026-12-01) 글이 너무 심심하다, LLM·상담원 노드에 그림을 넣자. 컬러 이모지는 AI 생성티라 싫고 unDraw 장면 그림은 좋되 계속 나오면 피로하다 | 글마다 핵심 흐름 그림 하나만 장면 카드, 나머지 노드는 선 아이콘(`/basics` 「그림 만들기」 표). 그림은 unDraw → 외국 느낌이라 ソコスト로 바꿨다(SVG Repo 컬러 아이콘은 유치하다). 19편에 먼저 적용 |
| (2026-12-01) 사진 칸에 회색 바탕이 깔리고, 폰에서는 사진이 아주 작아지며 왼쪽에 붙는다 | 사진 줄(`.ph`)의 바탕색을 뺐다. 폰에서 칸 수를 3으로 묶던 규칙을 지우고 원고의 `--n` 을 따른다(1장은 폰 폭을 다 쓴다). 2~3장은 데스크톱 220·200px 높이로 맞추고, **1장은 높이를 묶지 않고 글 폭을 다 쓴다**(세로로 긴 사진만 480px 에서 멈춤) |
| (2026-12-01) 「Agent를 일하게 만들기」에서 정한 세로 줄 그림 형식을 앞선 1~17편에도 맞춘다 | 글 칸마다 머리 `<i><b>보내는 쪽 → 받는 쪽</b> · 무엇</i>`(무엇 = 요청 · 보내는 글 · 도구 부탁 · 도구 결과 · 답 · 답 전달, 그림마다 뜻이 다른 라벨은 그대로), 3줄 그림 이름표 역할 줄(프로그램 "도구를 실행" · Agent 그림의 LLM "다음 할 일을 고름", 이미 있는 역할 줄은 둔다), 끝까지 가는 Agent 그림은 마지막 답을 LLM → 프로그램 · 프로그램 → 사람 두 칸으로. 반복 중간에서 일부러 끊은 그림은 그대로. 상자 그래프 초록 노드(`.gr-node.on`) 바탕을 불투명하게(뒤 선이 비치지 않게) |

### 코드 ↔ 설명 색표 (2026-11-24 사용자 지시 — 시리즈 전체에 적용)

예시 코드·JSON 의 키와 값, 그림의 이름표, 아래 설명 칩에서 같은 낱말은 같은 색이다(`POSTING.md` 2-1). 아래 낱말은 **모든 편에서** 이 색으로 고정한다.
새 편에서 처음 나오는 낱말은 남는 색을 골라 그 편 안에서만 짝을 맞추고, 시리즈 전체에 다시 나올 낱말이면 이 표에 더한다.

| 색 | 클래스 | 시리즈 고정 낱말 | 편마다 쓴 낱말 |
|---|---|---|---|
| 파랑 | `ck-blue` | `user` | 1편 `name` · 3편 `type` · 4편 `usage` · 5편 `model_json_schema` |
| 초록 | `ck-green` | `assistant` | 3편 `enum` · 5편 `Literal`·`enum` |
| 보라 | `ck-violet` | `system` · `developer` · `description` | 1편 `input` · 5편 `Field` |
| 주황 | `ck-orange` | `max_tokens` · `required` | |
| 분홍 | `ck-pink` | `messages` | 1편 `input_schema` · 3편 `properties` · 4편 `cache_control` · 5편 `model_validate_json` |
| 청록 | `ck-cyan` | `stop_reason` · `finish_reason` | |
| 갈색 | `ck-brown` | `tool_use` · `tool_calls` · `tool_use_id` · `toolu_…` | 2편 `input_tokens` · 3·5편 `additionalProperties` · 5편 `extra="forbid"` |
| 빨강 | `ck-red` | `is_error` | 2편 `output_tokens` |
| 올리브 | `ck-olive` | `end_turn` | 3편 `strict` · 5편 `output_config`·`format`·`response_format` |

쓰는 법: 설명 칩은 `<code class="ck ck-cyan">stop_reason</code>`, 코드 카드 안은 `<span class="ck ck-cyan">"stop_reason"</span>`, 그림 이름표는 `<b class="ck-t ck-blue">user</b>`.
`<pre>` 코드 블록은 서버가 Shiki 로 칠하므로 색을 넣지 않는다 — 대신 블록 아래 해설 목록의 칩에 색을 준다.

섹션 골격: 작은 회색 질문(`h2`) → 큰 답 한 줄 → 그림 → 짧은 문단. 섹션 첫 문장이 답이다.
그림 문법·CSS 는 1편 원고(세로 줄 그림 `.sq`)와 10편 원고(그래프 그림 `.gr`, 모바일 글자 크기 포함)(`auto-drafts/posts/llm-tool-agent-first-step.html`)의 `.sq`(세로 줄 그림), `.tl`(도구 카드), `.rs`(응답 모양), `.pb`(토큰 후보 막대)를 가져다 쓴다.
`POSTING.md` 5-2 의 "가운데 한 열 섹션은 절반 이하"는 이 트랙에 적용하지 않는다. `check:page` 가 프런트매터 `series: agent-basics` 를 보고 그 검사를 건너뛴다(`ONE_COLUMN_SERIES`). 다른 글에 한 열을 넓힐지는 사용자가 정한다(2026-11-25 미정).
파일: 원고는 `auto-drafts/posts/<slug>.html`. 2~5편도 1편의 `<style>` 을 그대로 쓴다 — 고치면 다섯 편을 함께 고친다.

## 편 목록

상태: `계획` → `초안`(적재됨) → `발행`.

### Part 1. LLM 과 Agent 의 뼈대

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 `ai-agent` 편 | 상태 |
|---|---|---|---|---|---|
| 1 | 말만 하는 AI는 어떻게 떡볶이를 주문할까요? (`llm-tool-agent-first-step`) | 프로그램 · 도구 · Agent 바탕 | 토큰과 확률, Tool Calling, 도구 목록(이름·설명·입력 형식), `stop_reason` 값, 병렬 호출과 id, `is_error`, `tool_choice`, 반복문 40줄, prompt injection, server/client tool, 워크플로와 비교 | 1·2·3 | 발행 |
| 2 | ChatGPT는 방금 한 말을 어떻게 기억할까요? (`llm-api-messages-tokens-stateless`) | 메시지 목록 | `messages`·role·system, 토큰과 요금, `max_tokens`, 대화를 기억 못 하는 이유(stateless), 스트리밍 | 1·4 | 발행 |
| 3 | LLM은 어떤 도구를 쓸지 무엇을 보고 고를까요? (`tool-description-json-schema-design`) | 도구 목록 카드 | JSON Schema, 설명 쓰는 법, 반환 크기, 오류 메시지, 사용자 정보 넘기기 | 6 | 발행 |
| 4 | Agent는 언제 멈추고 한 번 일하는 데 얼마나 들까요? (`agent-loop-stop-reason-cost-caching`) | 반복 상자 | 멈춤 신호 전부, 반복 횟수 한도, 비용 누적 계산, prompt caching | 3 | 발행 |
| 5 | LLM의 답을 프로그램이 그대로 믿고 써도 될까요? (`llm-structured-output-schema-validation`) | 응답 형식 | Pydantic·JSON 스키마, 도구 강제와 structured output, 검증 실패 재시도 | 5 | 발행 |

### Part 2. 기억과 지식

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|---|
| 6 | 대화가 길어지면 Agent는 무엇을 버려야 할까요? (`agent-context-window-memory-summarize`) | 대화 기록 | context window, 요약·잘라내기, 장기 기억 저장소, context engineering | 9 | 발행 |
| 7 | LLM은 우리 회사 규정을 어떻게 알고 답할까요? (`rag-chunk-embedding-vector-db-basics`) | 검색 저장소 | 임베딩, 벡터 DB, 청킹, 검색 결과를 넣는 자리 | 10 | 발행 |
| 8 | 검색을 LLM에게 맡기면 무엇이 달라질까요? (`agentic-rag-search-tool-basics`) | 검색 도구 | Agentic RAG, 다시 검색하기, 출처 표시 | 10 | 발행 |

### Part 3. 프레임워크로 옮기기

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|---|
| 9 | 직접 짠 Agent 반복문은 LangChain 어디에 들어 있을까요? (`langchain-create-agent-vs-hand-loop`) | 프로그램 → 프레임워크 | `create_agent`, middleware, `init_chat_model` 로 provider 교체 | 4·7·8 | 발행 |
| 10 | Agent의 흐름을 내가 직접 정하고 싶으면 어떻게 할까요? (`langgraph-state-node-edge-basics`) | 그래프 | LangGraph 상태·노드·엣지, 조건 분기, checkpointer | 11·12 | 발행 |
| 11 | Agent가 결제하기 전에 사람이 확인하게 하려면 어떻게 할까요? (`agent-human-approval-interrupt`) | 승인 칸 | interrupt·재개, 승인 기록 | 15 | 발행 |

### Part 4. 바깥 세상과 연결

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|---|
| 12 | 같은 도구를 Agent마다 다시 연결해야 할까요? (`mcp-host-client-server-basics`) | 프로그램 ↔ 도구 사이 | MCP Host·Client·Server, stdio·HTTP, Tools·Resources·Prompts | 20 | 발행 |
| 13 | 우리 회사 시스템을 MCP 서버로 열려면 무엇을 해야 할까요? (`mcp-server-python-sdk-auth-basics`) | MCP 서버 | FastMCP, Inspector 테스트, 인증·권한 | 21·22 | 발행 |

### Part 5. 여러 Agent 와 운영

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|---|
| 14 | Agent를 하나 더 두면 정말 나아질까요? (`multi-agent-orchestrator-when-to-split`) | 여러 프로그램 | 워크플로 vs Agent, 공식 패턴 다섯 가지, 비용·지연 | 13·14·17·18 | 발행 |
| 15 | Agent가 일을 잘하는지 어떻게 숫자로 확인할까요? (`agent-evaluation-trace-llm-judge`) | 기록(trace) | 추적, 궤적 평가, LLM-as-judge | 23 | 발행 |
| 16 | 문서 한 장이 Agent를 조종할 수 있을까요? (`agent-prompt-injection-lethal-trifecta`) | 위험 표시 | prompt injection, lethal trifecta, 최소 권한·샌드박스 | 24 | 발행 |
| 17 | 노트북에서 돌던 Agent를 서비스로 내보내려면 무엇이 더 필요할까요? (`agent-service-fastapi-sse-production`) | 사용자 앞단 | FastAPI 스트리밍, 배포, 평가 리포트 | 25·26 | 발행 |

### Part 6. 프레임워크 깊이 보기 (2026-12-01 추가)

2026-12-01 사용자가 기존 `ai-agent` 26편을 이 형식으로 다시 쓰고 싶다고 했다. 26편 중 17편은 위 1~17편과 주제가 겹쳐서
**빠진 주제만 새 슬러그로 이어 쓰기로** 정했다. 기존 `ai-agent` 글은 그대로 두고 글 끝에 이 시리즈의 같은 주제 편을 잇는다.
한 편씩 쓰고 사용자 검토를 받은 뒤 다음 편으로 간다.

| # | 이 편의 질문 | 그림에 얹는 칸 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|---|
| 18 | Agent 반복문을 고치지 않고 규칙을 넣으려면 어떻게 할까요? (`langchain-middleware-hooks-pii-limit`) | 반복 상자 안의 끼우는 곳 | LangChain middleware 훅 위치(before/after model·wrap model/tool call), 기본 제공 middleware(요약·사람 승인·호출 횟수 한도·PII), 훅 순서, 직접 만드는 middleware | 8 | 발행 |
| 19 | create_agent를 LangGraph로 직접 다시 짜면 무엇이 보일까요? (`langgraph-rebuild-create-agent-toolnode-command`) | 그래프 | LLM 노드 + ToolNode, conditional edge, `Command`, 반복 한도 | 12 | 발행 |
| 20 | 일을 동시에 나눠 맡기고 다시 모으려면 어떻게 할까요? (`langgraph-parallel-send-evaluator-loop`) | 갈래와 합류 | 병렬 분기, `Send`(map-reduce), 평가자-생성자 반복과 멈출 조건 | 13·14 | 발행 |
| 21 | 도구가 실패하면 Agent 흐름은 어디로 가야 할까요? (`langgraph-retry-error-handler-time-travel`) | 에러 경로 | 상태 설계, RetryPolicy, 에러 경로, state history·time travel, Studio | 15·16 | 발행 |
| 22 | 몇 시간 걸리는 일을 하는 Agent는 어떻게 길을 잃지 않을까요? (`deep-agents-todos-files-subagents-skills`) | 할 일 목록·파일 | Deep Agents `write_todos`, 파일 오프로딩, 서브에이전트 격리, Skills, subagent vs handoff | 18·19 | 발행 |
| 23 | 남이 만든 MCP 서버를 붙이고 만든 Agent를 넘기려면 무엇이 필요할까요? (`mcp-client-external-server-handover-adr`) | 바깥 서버·넘기는 꾸러미 | `langchain.mcp` `MCPAdapter`(langchain 1.4+, 예전 `MultiServerMCPClient` 대체), 도구 고르기·승인 목록·annotation 불신, 토큰·OAuth·권한, Docker, 평가 결과, ADR·README | 22·26 | 발행 |

## 편을 만들 때

`/basics <편 번호>` 로 만든다(절차는 `.claude/commands/basics.md`). 공통 스타일은 `scripts/agent-basics/style.css` 하나뿐이고 `npm run basics -- restyle` 이 17편 모두에 다시 굽는다 — 원고의 스타일 블록을 손으로 고치지 않는다.
