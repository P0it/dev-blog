# Agent SDK로 직접 만들어 보기 — 시리즈 계획

Agent 의 기본 기능을 **예제 세 개를 직접 만들며** 익히는 트랙이다. 사용자가 2026-11-30 에
외부 Agent SDK 실습 강의 자료 1~7강을
분석해 새 시리즈로 만들자고 했다. 이 문서가 시리즈의 원본이다. 편을 만들 때마다 상태 칸을 고친다.

- **출처를 드러내지 않는다 (2026-11-30 사용자 지시 — "이런 거 절대 나오면 안 돼").** 바탕으로 삼은 강의의 기관명·강의명·URL, "강의에서는 ~" 같은 문장을 글 본문·그림 캡션·참고 자료·이 문서·커밋 메시지 어디에도 쓰지 않는다(이 저장소는 공개다). 강의 예시를 바꿔 썼다는 말도 쓰지 않는다. 참고 자료에는 공식 문서·원저자 글만 둔다. 원본 주소는 로컬 메모리에만 있다.
- **series 슬러그:** `agent-sdk-handson`. frontmatter 에 `series: agent-sdk-handson`, `series_order: N`. `/admin/series` 의 행은 1편을 적재할 때 만든다.
- **형식:** 「AI Agent, 기초부터 하나씩」과 같다. 원본 규약은 `docs/series/agent-basics.md` 「형식」 표와 코드 ↔ 설명 색표이고,
  스타일도 `scripts/agent-basics/style.css` 한 벌을 함께 쓴다. 뼈대는 `npm run basics -- new <N> <slug> "<제목>" --series agent-sdk-handson`. 절차는 `/basics`.
- **독자:** `agent-basics` 와 같다. 도입은 처음 접하는 사람 눈높이, 본문은 개발자가 실제로 쓸 핵심까지(`POSTING.md` 5-0).
- **편 나누기 (2026-11-30 사용자 결정):** "비슷한 것끼리는 같이 다뤄도 되고, 글이 너무 짧을 필요는 없고, 예제는 따로." →
  2강(LangChain·LangGraph 맛보기)과 7강(LangChain 부록)을 한 편으로, 예제 1~3 은 한 편씩, 세 예제에 흩어진 시험(가짜 SDK·기대 경로표·trace)과 6강 정리를 한 편으로 묶어 6편.
- **SDK (같은 날 사용자 결정):** 강의처럼 Claude Agent SDK 를 중심으로 쓰고, 같은 기능의 OpenAI Agents SDK 이름(`handoffs`·`input_guardrails`·`SQLiteSession`·`needs_approval`)을 섹션마다 한 줄씩 적는다. LangGraph 대응도 같다.
- **강의에서 뺀 것:** 예제마다 Flask·SSE 로 키운 수업용 웹 다이어그램과 Claude Code 에 붙여넣는 프롬프트 원문. 이 시리즈는 그 프롬프트가 만들어 내는 코드의 핵심만 쓴다.
- **근거:** 강의 자료는 출발점이다. 예시 데이터·이름은 조금씩 바꾸고, 옵션 이름·권장 방식은 편마다 쓰기 직전에 설치한 SDK 소스와 공식 문서(`code.claude.com/docs/en/agent-sdk/*.md`)로 다시 확인한다. 강의와 다르게 쓴 곳은 아래 「강의와 달라진 점」에 적는다.
- **기존 시리즈와의 관계:** 개념 설명이 겹치는 `agent-basics` 편은 참고 자료로 잇는다. 이 시리즈는 개념보다 "SDK 의 어느 옵션이 그 개념인가"와 "코드가 막을 곳"에 무게를 둔다.

## 강의에서 가져온 것 (2026-11-30 분석)

| 강의 | 내용 | 이 시리즈 |
|---|---|---|
| 1강 이론 (60분) | Agent 의 일곱 기능(추론·계획·도구·기억·관찰·실행·자기 검증), Agent Loop, 구성요소 표, 챗봇과의 차이, LLM·Workflow·Agent, 기능 × 예제 지도, Claude Agent SDK ↔ LangGraph 대응표 | 1편 |
| 2강 LangChain·LangGraph 맛보기 (60분) | `@tool` 이 LLM 에게 보이는 모양, State·Node·Edge 와 검증 재시도(상한 2), 노드에서 Claude 부르기 + `interrupt` 승인 | 2편 |
| 7강 부록 LangChain 핵심 축약 | 구독으로 도는 `ChatClaudeCode` 래퍼, 프롬프트 → 모델 → 파서 체인, few-shot·partial, 모델 바꿔 끼우기, 출력 파서, 체크포인터 메모리, BM25 RAG(두 글자 자르기), 입문서 목차 ↔ Agent SDK | 2편 |
| 3강 예제 1 매출 보고서 (7단계) | 계산은 Python, `@tool` + `create_sdk_mcp_server`, 스트림 메시지, Agent Loop 찍기, `is_error` 로 회복, `max_turns`, 자기 검증 + `resume`, `can_use_tool` 승인 | 3편 |
| 4강 예제 2 문의 라우터 (7단계) | 환불 규칙은 코드, `output_format` 분류 + 뜻 검사, 라우팅 vs 핸드오프(`transfer_to_*`), 위임(서브에이전트)과의 차이, SQLite 기억 + `resume`, 훅 마스킹·인자 검사, 승인 대기열, 출력 검사 | 4편 (6단계 시나리오 시험은 6편) |
| 5강 예제 3 멀티 에이전트 (7단계) | 역할 계약, Planner·Researcher·Analyst, 근거·지표를 코드로 확인, `asyncio.gather` + fan-in, Writer·Reviewer 루브릭(재작성 2회) + 사람 검토, Workflow vs Supervisor(`allowed_next`), trace | 5편 (6단계 trace·가짜 SDK 는 6편) |
| 6강 정리 (20분) | 세 예제 비교표, 점검 질문 일곱 개, 다음 단계 | 6편 |

## 강의와 달라진 점

| 편 | 강의 | 이 시리즈 | 근거 |
|---|---|---|---|
| 전체 | Claude Code 를 먼저 설치하고 로그인해야 SDK 가 돈다 | `claude-agent-sdk` 0.2.189 휠에 Claude Code CLI(2.1.332)가 들어 있다. 로그인 또는 API 키만 있으면 된다 | 설치한 패키지의 `_bundled/claude.version` |
| 전체 | 구독 로그인으로 API 키 없이 예제를 돌린다 | 혼자 공부할 때는 그대로 두되, 남에게 내놓는 서비스는 API 키로 인증해야 한다는 공식 문서의 제한을 적는다 | Agent SDK overview 「Get started」 NOTE |
| 4 | PostToolUse 훅의 `updatedMCPToolOutput` 으로 도구 결과를 가린다 | 모든 도구에 쓰는 `updatedToolOutput` 을 쓴다(SDK 가 이쪽을 권장) | `claude_agent_sdk/types.py` `PostToolUseHookSpecificOutput` |
| 1·3 | `max_turns` 에 닿으면 `error_max_turns` | 종료 `subtype` 다섯 개(`success`·`error_max_turns`·`error_max_budget_usd`·`error_during_execution`·`error_max_structured_output_retries`)와 비용 상한 `max_budget_usd` 를 함께 적는다 | Agent SDK 「Agent loop」 Handle the result |
| 3 | `can_use_tool` 은 `allowed_tools` 에 없는 도구에만 불린다 | 권한 판정 여섯 단계(훅 → deny → ask → 모드 → allow → `can_use_tool`)를 표로 적고, 모든 호출을 보려면 `PreToolUse` 훅을 쓴다고 적는다 | Agent SDK 「Configure permissions」 |
| 3 | 존재하지 않는 달을 물으면 LLM이 입력을 고쳐 다시 부른다 | 이번 실행(haiku)에서는 고치지 않고 가능한 달을 알려 주며 되물었다. 둘 다 정상 행동이고 핵심은 빈 결과 대신 `is_error` 로 돌려주는 것이라고 적었다. 거절이 `is_error` 관찰과 `permission_denials` 로 남는 것도 실제 출력으로 넣음 | 2026-11-30 실행 |
| 3 | 보고서 숫자를 정규식으로 읽어 검증 | `output_format`(JSON Schema)으로 받아 필드 단위로 대조하는 방법을 권함 | Agent SDK 「Structured outputs」 |
| 3 | 매출 데이터 2026-05~10, 품목 여덟 개 | 품목 이름과 숫자를 바꿨다(문구점 매출). 함정 세 가지(전월 0원·빈 칸·기준 경계)는 살렸다 | — |
| 4 | 훅 오류 처리 없음 | 실제로 가리기 훅이 예외를 내자 원본 전화번호·주소가 LLM에게 넘어갔다. 훅 안에서 예외를 잡아 안전한 글로 닫는 코드로 씀 | 2026-11-30 실행 (0.2.189) |
| 4 | 오류 글에 고칠 방법을 넣는다 | `PreToolUse` 거절 글에 "(예: F102)"를 넣자 LLM이 "102"를 F102로 바꿔 조회했다. 고객 정보처럼 추측하면 안 되는 값은 "고객에게 다시 물어볼 것"으로 적게 함 | 2026-11-30 실행 |
| 4 | 쇼핑몰 주문 A101~A120 | 꽃 배달 주문으로 바꿨다. 금액 기준·빈 값·디지털 상품 함정은 같은 구조로 살렸다 | — |
| 5 | 온라인 스토어 3개월 매출 개선안 | 동네 빵집 온라인 주문 개선안으로 바꿨다. 빈 칸·0 나누기·출처 없는 주장 함정은 살렸다 | — |
| 2 | LangGraph 재시도 루프에 상한이 필요하다(기본 상한 25 를 전제) | langgraph 1.2.24 의 기본 `recursion_limit` 은 10007 이라 사실상 상한이 없다. 재시도 횟수는 상태에 직접 센다 | `langgraph/_internal/_config.py` `DEFAULT_RECURSION_LIMIT` |
| 2 | `RunnableWithMessageHistory` 는 사용 중단 경고 | langchain-core 1.8.5 에서도 같다. 대화 기억은 LangGraph 체크포인터로 | `langchain_core/runnables/history.py` |

## 쓸 때 지킬 것

- **1편만 만들고 검토를 받은 뒤 다음 편으로 간다 (2026-11-30 사용자 지적).** 첫 원고는 1~5편을 연달아 발행했다가 모두 내리고(초안으로 돌림) 새 `/basics` 규약으로 1편부터 다시 쓴다.
- 편의 질문에 답하는 데 필요 없는 강의 개념(일곱 기능 표, 구성요소 표 같은 목차 항목)은 넣지 않는다. 1편 첫 원고에서 뺐다.
- 워크플로 vs Agent 비교는 `agent-at-work` 1편이 이미 깊게 다룬다. 이 시리즈는 Agent Loop 와 SDK 옵션 쪽에 무게를 둔다.

## 편 목록

상태: `계획` → `초안`(적재됨) → `발행`.

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 `agent-basics` 편 | 상태 |
|---|---|---|---|---|
| 1 | 챗봇은 답하고 끝나는데 Agent는 왜 일을 끝까지 할까요? (`agent-sdk-seven-functions-agent-loop`) | LLM은 장부를 못 본다, 도구 = 설명서 + 실행 코드, Agent Loop(고르기 → 실행 → 관찰), 실패도 결과로 돌려주기(`is_error`), 반복 횟수의 끝(`max_turns`·`max_budget_usd`)과 멈춘 이유(`subtype`), 내장 도구·설정 끄기, OpenAI·LangGraph 대응 | 1 · 4 | 발행 (2026-11-30 새 /basics 로 다시 씀) |
| 2 | LangChain과 LangGraph는 내 코드의 무엇을 대신해 줄까요? (`langchain-langgraph-what-they-replace`) | 도구 = 이름·설명·스키마, 프롬프트 → 모델 → 파서 체인, 출력 파서·`with_structured_output`, `init_chat_model`, 체크포인터 기억, State·Node·Edge 재시도 상한, `interrupt`·`Command(resume=…)` | 9 · 10 · 11 | 발행 |
| 3 | 매출 보고서 Agent가 숫자를 틀리지 않게 하려면 무엇을 코드에 맡길까요? (`sales-report-agent-tools-verify-approve`) | 계산은 Python, `@tool`·`create_sdk_mcp_server`·`mcp__서버__도구`, 내장 도구 끄기, 스트림 메시지 네 종류, `is_error` 로 회복, 자기 검증 + `resume`, `can_use_tool`·권한 판정 순서, 검증된 보고서만 실행 | 1 · 4 · 11 | 발행 |
| 4 | 고객 문의를 담당 Agent에게 넘기는 건 누가 정해야 할까요? (`support-router-handoff-memory-guardrails`) | `output_format` 분류 + 뜻 검사, 라우팅 vs 핸드오프 vs 위임, 대화 주인, SQLite 기억·`resume`, 훅(`PreToolUse`·`PostToolUse`)·승인 대기열·출력 검사, OpenAI `handoffs`·guardrail·`SQLiteSession` | 5 · 6 · 14 · 16 | 발행 |
| 5 | Agent 여섯이 보고서 하나를 나눠 쓰면 무엇이 달라질까요? (`multi-agent-planner-parallel-reviewer-supervisor`) | 역할 계약, 근거·지표 코드 확인, `asyncio.gather`·`return_exceptions`·fan-in, Reviewer 루브릭·재작성 상한·사람 검토, Workflow vs Supervisor(`allowed_next`), SDK 서브에이전트와 비교 | 14 | 발행 |
| 6 | 내가 만든 Agent가 제대로 도는지 어떻게 확인할까요? (`agent-test-fake-sdk-path-table-trace`) | 세 예제 비교, 가짜 SDK(한 곳만 바꿔 끼우기), 기대 경로표, `run_id`·events.jsonl trace, `ResultMessage` 의 시간·턴·토큰·비용, 점검 질문 일곱 개 | 15 | 발행 |

## 코드 ↔ 설명 색

`agent-basics.md` 색표의 시리즈 고정 낱말(`user`·`assistant`·`system`·`max_tokens`·`messages`·`stop_reason`·`tool_use`·`is_error`·`end_turn`)은 이 시리즈에서도 같은 색이다.
이 시리즈에 처음 나와 여러 편에 다시 나올 낱말은 아래에 더한다.

| 색 | 클래스 | 이 시리즈 고정 낱말 |
|---|---|---|
| 주황 | `ck-orange` | `max_turns` |
| 청록 | `ck-cyan` | `subtype` (`stop_reason` 과 같은 "멈춘 이유") |
| 올리브 | `ck-olive` | `success` |
| 보라 | `ck-violet` | `system_prompt` |
| 파랑 | `ck-blue` | `resume` · `session_id` |
| 분홍 | `ck-pink` | `allowed_tools` |
