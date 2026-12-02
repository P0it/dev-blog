# Agent를 운영에 올리면 — 시리즈 계획

`agent-basics`(기초)와 `agent-at-work`(업무에 넣기) 다음 단계다. Agent를 **실제 서비스에 올렸을 때 터지는 일**을 다룬다:
안 멈추는 반복, 실패와 재시작, 사람의 승인, 권한과 공격, 관측, 평가, 플랫폼, 책임.
사용자가 2026-12-02 에 일곱 묶음 32편 목차를 주며 검토를 부탁했고, 겹치는 주제를 정리한 26편 안을 그대로 쓰기로 했다.
이 문서가 시리즈의 원본이다. 편을 만들 때마다 상태 칸을 고친다.

- **series 슬러그:** `agent-in-production`. frontmatter 에 `series: agent-in-production`, `series_order: N`. `series` 테이블 행은 2026-12-02 에 만들었다.
- **형식:** 「AI Agent, 기초부터 하나씩」과 같다. 규약은 `docs/series/agent-basics.md` 「형식」 표·색표, 절차는 `/basics`.
  뼈대는 `npm run basics -- new <N> <slug> "<제목>" --series agent-in-production`.
- **독자:** 기초 두 시리즈를 읽은 개발자. 도입은 처음 접하는 사람 눈높이로 쉽게, 본문은 운영에서 실제로 쓰는 값·필드·실패 처리까지(`POSTING.md` 5-0).
- **이어지는 예시 (2026-12-02 사용자 결정):** 작은 온라인 쇼핑몰의 **고객 문의 Agent** 하나를 끝까지 따라간다. 주문 검색 · 환불 접수 · 쿠폰 발급 · 재고 수정 · 고객 메일 도구를 쓴다.
  편마다 이 Agent가 겪는 사고 하나로 시작한다. 그 기능을 설명하는 데 더 맞는 도메인이 있으면 그 편에서만 다른 예시를 더해도 된다.
- **실제 사고 사례 (같은 날 사용자 동의):** 편을 여는 장면이나 근거로 실제 사고·공식 기록을 쓴다. 원문(사고 당사자 글·공식 블로그·판결문·보안 보고서)을 이번 세션에서 확인하고, 2차 기사만으로 단정하지 않는다.
- **이미 쓴 편과 겹치지 않게:** `agent-basics` 4·11·15·16·17·21편, `agent-at-work` 8·10편과 주제가 닿는다. 그 편의 내용(기본 개념·문법)을 다시 설명하지 않고 운영 단계에서 새로 생기는 결정만 쓴다.
- **provider 균형:** 코드는 Claude 와 OpenAI 를 편마다 번갈아 쓴다. 프레임워크 기본값(`max_turns`·`recursion_limit` 등)은 편마다 공식 문서로 다시 확인한다.
- **법·규제 편(26):** 법 조항·시행일은 쓰기 직전에 원문(법령정보센터·EUR-Lex)으로 다시 확인한다. 법률 자문처럼 단정하지 않는다.

## 쓸 때 지킬 것 (사용자 피드백)

| 날짜 | 지적 | 반영 |
|---|---|---|
| 2026-12-02 | 1편 세로 줄 그림 이름표(고객·프로그램·LLM)의 ソコスト 일러스트에 "여기는 그 일러스트 쓰지마" | 세로 줄 그림 이름표는 Lucide 선 아이콘(`i-user`·`i-user-cog`·`i-bot`)으로 둔다. `/basics` 의 "핵심 세로 줄 그림 이름표만 그림으로" 규칙을 이 시리즈에서는 쓰지 않는다 |

## 편 목록

상태: `계획` → `초안`(적재됨) → `발행`.

### Part 1. 오래, 자주 돌리기

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 1 | 밤새 주문 검색을 412번 한 Agent는 왜 멈추지 않았을까요? (`agent-runaway-loop-budget`) | 반복이 멈추는 조건, 반복 횟수 한도의 한계, 진전 없음 감지, 토큰·비용·시간 예산, 바닥났을 때 사람에게 넘기기, 하위 Agent와 나눠 쓰는 예산, Claude task budget | basics 4 | 발행 |
| 2 | 결제 API가 30초째 답이 없으면 Agent는 무엇을 해야 할까요? | timeout, backoff·jitter, 다시 시도하면 안 되는 오류, circuit breaker, 모델 fallback | basics 21 | 계획 |
| 3 | 환불 도중 서버가 죽으면 고객은 두 번 환불받을까요? | durable execution, checkpoint·replay, idempotency key | basics 10·21 | 계획 |
| 4 | 두 Agent가 같은 재고를 동시에 고치면 어떻게 될까요? | race condition, 잠금, job queue·worker, heartbeat·lease | — | 계획 |

### Part 2. 사람이 끼어들 때

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 5 | 어떤 일은 그냥 하고 어떤 일은 물어봐야 할까요? | 위험도 분류(되돌릴 수 있나·금액·대상), HITL·HOTL, 승인 피로 | basics 11 | 계획 |
| 6 | 사람이 승인한 그 내용 그대로 실행될까요? | 승인 대상 고정(인자 해시), TOCTOU, 승인자 권한, 다단계, 만료 | basics 11 | 계획 |
| 7 | 승인자가 휴가 중이면 Agent는 어떻게 기다릴까요? | 비동기 승인, 알림·다시 알리기, 윗사람에게 넘기기, 상태 저장 (6편에 합칠 수 있음) | basics 11 | 계획 |
| 8 | 잘못 나간 쿠폰 1만 장은 어떻게 되돌릴까요? | kill switch, 취소 전파, saga·보상 작업, 되돌릴 수 없는 일 | — | 계획 |

### Part 3. 믿을 수 있나

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 9 | Agent를 붙이자 공격받을 수 있는 곳이 어디로 늘었을까요? | 위협 모델, 신뢰 경계, blast radius, OWASP Agentic Top 10 | basics 16 | 계획 |
| 10 | Agent는 누구의 권한으로 일해야 할까요? | Agent identity, 사용자 대신(OAuth 위임), 최소 권한, RBAC·ABAC, LLM 밖의 policy engine | basics 13 | 계획 |
| 11 | Agent에게 터미널을 줘도 될까요? | sandbox, 컨테이너·microVM, 파일·네트워크 차단, 브라우저 | at-work 11 | 계획 |
| 12 | 상품 후기 한 줄이 Agent 기억에 남으면 어떻게 될까요? | memory·RAG 오염, MCP tool poisoning·rug pull, 공급망 | basics 16·23 | 계획 |
| 13 | 이 방어들이 정말 막는지 어떻게 확인할까요? | tool gateway, secret 을 Agent 밖에 두기, red teaming, 보안 eval | — | 계획 |

### Part 4. 들여다보기

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 14 | "어제 Agent가 이상했어요"라는 말을 들으면 무엇부터 열어 볼까요? | span, OpenTelemetry GenAI 규약, 남길 것·가릴 것(PII), 원인 분석 | basics 15 | 계획 |
| 15 | 여러 Agent를 거친 요청 하나를 한 줄로 이으려면? | context propagation, Agent 사이·MCP 너머까지 이어지는 trace | basics 14 | 계획 |
| 16 | 이번 달 LLM 비용은 어느 고객과 기능이 썼을까요? | 비용 귀속, p95, SLO·error budget, 알림 | — | 계획 |

### Part 5. 잘한다는 증명

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 17 | 같은 문제를 다섯 번 풀리면 몇 번 맞힐까요? | trial, pass@k 와 pass^k, 결과 채점과 궤적 채점 | basics 15 | 계획 |
| 18 | 채점하는 LLM은 누가 채점할까요? | judge 편향, 사람 점수에 맞추기, 표본 수와 신뢰도 | basics 15, at-work 10 | 계획 |
| 19 | 프롬프트 한 줄 고친 게 어디를 망가뜨렸을까요? | mock tool, 가짜 사용자 시뮬레이션, 회귀 세트, CI 게이트, 운영 중 평가 | — | 계획 |

### Part 6. 플랫폼으로

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 20 | Agent가 열 개가 되면 누가 그 목록을 관리할까요? | control·execution plane, registry | — | 계획 |
| 21 | 다른 팀이 만든 Agent에게 일을 맡기려면요? | A2A, agent card, MCP 와의 차이 | basics 12 | 계획 |
| 22 | 고객 천 명이 동시에 쓰면 무엇부터 막힐까요? | provider rate limit, queue·backpressure, 고객 사이 공평한 처리 | at-work 8 | 계획 |
| 23 | 모델과 프롬프트를 바꿀 때 어떻게 조금씩 내보낼까요? | model gateway, prompt 버전, shadow·canary, rollback, runbook | basics 17 | 계획 |

### Part 7. 책임

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 24 | Agent가 한 일을 6개월 뒤에도 증명할 수 있을까요? | audit trail(누가 승인·무엇 실행·근거), 변조를 알아채는 로그 | basics 11 | 계획 |
| 25 | Agent가 기억한 고객 정보는 언제 지워야 할까요? | 최소 수집, 기억의 수명, 삭제 요청을 RAG·trace·로그까지 | basics 6 | 계획 |
| 26 | 우리 Agent는 법이 말하는 '고영향 AI'일까요? | 인공지능기본법·EU AI Act가 설계에서 바꾸는 것(고지·감독·문서), NIST AI RMF·ISO 42001 | — | 계획 |

## 코드 ↔ 설명 색

`agent-basics.md` 색표의 시리즈 고정 낱말(`user`·`assistant`·`stop_reason`·`tool_use`…)은 이 시리즈에서도 같은 색이다.
이 시리즈에 처음 나와 여러 편에 다시 나올 낱말은 아래에 더한다.

| 색 | 클래스 | 이 시리즈 고정 낱말 |
|---|---|---|
| 보라 | `ck-violet` | `max_turns`(1편) |
| 분홍 | `ck-pink` | `task_budget`(1편) |
| 빨강 | `ck-red` | `hand_over`(1편, 사람에게 넘기기) |
