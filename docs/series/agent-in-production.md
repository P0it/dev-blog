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
| 2026-12-02 | 1편 도구 호출 기록 영수증 그림에 "매 포스팅마다 나오니 자동화로 생성한 티가 난다" | 선 그림으로 바꿨다가 "선그림 싫어! 차라리 영수증이 낫지"로 영수증을 되돌리고, 그 위에 실사 사진 세 장(긴 영수증·묶은 출력물·연속 용지)을 붙였다. 사진은 넣을 수 있으면 편마다 넣는다 |
| 2026-12-02 | 같은 섹션(되풀이 알아보기)에 "이게 무슨 내용인지 이해가 안 된다" | 출력물 사진 세 장은 주장과 상관없는 장식이라 뺐다(사진은 그 섹션의 실물일 때만). 영수증에 "LLM이 보낸 검색어 / 찾은 주문" 머리와 순번을 달고, 펜 메모를 "검색어끼리 비교하면 다르다 / 결과끼리 비교하면 같다" 두 방법의 대조로 바꿨다. 큰 답도 추상어("새로 알게 된 것") 대신 장면으로 |

## 편 목록

상태: `계획` → `초안`(적재됨) → `발행`.

### Part 1. 오래, 자주 돌리기

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 1 | 밤새 주문 검색을 412번 한 Agent는 왜 멈추지 않았을까요? (`agent-runaway-loop-budget`) | 반복이 멈추는 조건, 반복 횟수 한도의 한계, 진전 없음 감지, 토큰·비용·시간 예산, 바닥났을 때 사람에게 넘기기, 하위 Agent와 나눠 쓰는 예산, Claude task budget | basics 4 | 발행 |
| 2 | 결제 API가 30초째 답이 없으면 Agent는 무엇을 해야 할까요? (`agent-timeout-retry-circuit-breaker`) | timeout·마감 시간, Retry-After·같은 429의 다른 뜻, 곱해지는 재시도(LLM 겹), thundering herd·jitter(Cloudflare 2025-09-12), circuit breaker, 모델 fallback | basics 21 | 발행 |
| 3 | 환불 도중 서버가 죽으면 고객은 두 번 환불받을까요? (`agent-crash-resume-idempotency`) | 단계마다 결과를 적는 실행 기록(LLM 답까지), replay, "적어도 한 번" + 받는 쪽 멱등성, 키 고르기(실행 ID + tool_use ID), Stripe·토스 키 규칙, 키 없는 API는 우리 쪽 표, LangGraph durability·Temporal, Twilio 2013 | basics 10·21 | 발행 |
| 4 | 두 Agent가 같은 재고를 동시에 고치면 어떻게 될까요? (`agent-concurrency-lock-queue-lease`) | lost update(LLM 때문에 읽기~쓰기가 몇 초), 바꿀 양+조건 한 문장·버전 확인·FOR UPDATE(LLM 호출 동안 잠그지 않기), 작업 표·SKIP LOCKED, lease·heartbeat, fencing token(Kleppmann 33·34), Starbucks 2015 | — | 발행 |

### Part 2. 사람이 끼어들 때

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 5 | 어떤 일은 그냥 하고 어떤 일은 물어봐야 할까요? (`agent-risk-tiers-approval-fatigue`) | 승인 피로(Uber 2022 MFA), 되돌릴 수 있나 × 얼마나 크게 닿나 지도, 인자로 매기는 등급, HITL·HOTL(되돌리기 버튼이 있을 때만), 평소와 다른 점을 앞에 둔 승인 화면, 승인 기록으로 기준선 옮기기, OpenAI 가이드 도구 위험 등급. Claude Agent SDK can_use_tool | basics 11 | 발행 |
| 6 | 사람이 승인한 그 내용 그대로 실행될까요? (`agent-approval-binding-toctou`) | 주문에 붙인 승인이 다른 금액을 통과시킴, Bybit 2025(가려진 서명 화면), 도구 이름+인자 지문, always_approve 금지, 멈춘 상태는 서버에만, TOCTOU(실행 직전 잠그고 다시 확인)·승인 기한, 금액별 승인자·두 사람 승인·로그인 세션으로 승인자 확인·한 번만 소비 | basics 11 | 발행 |
| 7 | 승인자가 휴가 중이면 Agent는 어떻게 기다릴까요? `agent-async-approval-escalation` | Target 2013(울린 경고를 받아 처리할 사람이 없음), 기다림은 DB에(대화 + 기다리는 tool_use ID), tool_result를 맨 앞·고객의 새 말은 뒤에, 캐시 만료, 다시 알림 한 번·넘김·기한 거절, 기다리는 동안 바뀐 고객 요청. Claude API 코드 | basics 11 | 발행 |
| 8 | 잘못 나간 쿠폰 1만 장은 어떻게 되돌릴까요? `agent-kill-switch-compensation` | Knight Capital 2012(멈출 절차·자동 한도 없음, SEC 명령서), 도구 실행 직전에 확인하는 kill switch(LLM에게 맡기지 않음), 도구 하나·전체를 따로 끄기, 돌던 실행 cancel(after_turn)과 큐에서 꺼낼 때 확인, saga·보상 작업 짝 기록, 업무 규칙이 정하는 되돌리는 순서, 멱등한 보상, 되돌릴 수 없는 일과 실행당 상한. OpenAI Agents SDK tool guardrail 코드 | — | 발행 |

### Part 3. 믿을 수 있나

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 9 | Agent를 붙이자 공격받을 수 있는 곳이 어디로 늘었을까요? `agent-attack-surface-trust-boundary` | 후기에 숨긴 지시로 고객 주소가 답글에 공개된 장면, Invariant GitHub MCP 2025, LLM이 받은 글을 쓴 사람별로(영수증), lethal trifecta(겹치는 원), blast radius(범위는 세션에서), 바깥 글을 읽은 실행은 내보내는 도구 막기, 위협 모델링 네 질문·OWASP Agentic Top 10 표. Claude API 코드 | basics 16 | 발행 |
| 10 | Agent는 누구의 권한으로 일해야 할까요? `agent-identity-delegated-permission` | 관리자 키로 남의 주문 배송지를 바꾼 장면, Salesloft Drift 2025(GTIG), 요청자 권한과 Agent 권한이 겹치는 곳(겹치는 원), 위임 토큰 RFC 8693 sub·act·짧은 수명, LLM 밖 정책 확인과 RBAC·ABAC 표, Agent마다 따로 둔 신원과 기록. OpenAI Agents SDK context 코드 | basics 13 | 발행 |
| 11 | Agent에게 터미널을 줘도 될까요? `agent-sandbox-code-execution` | 매출 CSV 상품 이름에 숨긴 지시로 .env가 출력된 장면, Amazon Q Developer 확장 2025(AWS-2025-015·CVE-2025-8217), 코드 실행 도구가 다른 점, 파일·네트워크·자원을 막는 sandbox(Anthropic: 둘 다 필요), 컨테이너·gVisor·microVM, 넣고 꺼내는 길과 출력 자르기, 브라우저 Agent. Claude API + docker 코드 | at-work 11 | 발행 |
| 12 | 상품 후기 한 줄이 Agent 기억에 남으면 어떻게 될까요? `agent-memory-rag-mcp-poisoning` | "반품비 무료" 후기가 memory에 남아 120명에게 안내된 장면, Gemini memory 공격(Rehberger 2025), PoisonedRAG(글 5개로 90%), MCP tool poisoning·rug pull(Invariant), postmark-mcp 1.0.16 BCC 백도어, 출처를 단 memory·색인 나누기·도구 설명 고정. OpenAI Agents SDK MCP tool_filter 코드 | basics 16·23 | 발행 |
| 13 | 이 방어들이 정말 막는지 어떻게 확인할까요? `agent-security-red-team-gateway-eval` | 출시 전날 레드팀 시험에서 오류 응답에 실린 쿠폰 API 키가 채팅창에 찍힌 장면, EchoLeak(CVE-2025-32711, 방어 세 겹 비켜 가기), "The Attacker Moves Second"(준비된 공격 1% → 고친 공격 95%+, 사람 100%), 키를 Agent 밖에 두는 tool gateway·Claude vault(나가는 요청만 바꿈), 레드팀 시험지, 가짜 키 canary, 공격 성공률 + 정상 처리율 한 쌍. Claude API(messages.parse로 공격 바꿔 쓰기) 코드 | — | 발행 |

### Part 4. 들여다보기

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 14 | "어제 Agent가 이상했어요"라는 말을 들으면 무엇부터 열어 볼까요? `agent-trace-span-otel-pii` | 환불 거절 신고에 로그는 POST /chat 200 한 줄뿐인 장면, span 폭포, Anthropic postmortem 2025-09-17(신고를 변경과 잇지 못함·개인정보 장치가 재현을 막음), span에 적을 값과 OTel GenAI 이름(semantic-conventions-genai, Development), 배포 ID, ID·숫자는 남기고 본문은 가려 따로(Opt-In·_ref), 대화 ID → 문서 ID → 배포 ID로 원인 좁히기. OpenAI Agents SDK set_trace_processors + 가리는 exporter 코드 | basics 15 | 발행 |
| 15 | 여러 Agent를 거친 요청 하나를 한 줄로 이으려면? `agent-context-propagation-traceparent-mcp` | 접수 Agent → 환불 Agent → 택배 MCP를 거친 반품이 수거를 두 번 예약했는데 trace가 셋으로 끊긴 장면, Anthropic 멀티 Agent 연구 시스템(전체 trace를 붙이고서야 원인), W3C traceparent 구성, 넘기는 길(HTTP·큐·MCP·승인 대기), MCP params._meta와 SEP-414(mcp 2.3.0 자동 주입), 이은 trace로 본 재시도 중복, baggage는 경계에서 빼기. Claude API + OpenTelemetry 코드 | basics 14 | 발행 |
| 16 | 이번 달 LLM 비용은 어느 고객과 기능이 썼을까요? `agent-cost-attribution-p95-slo` | 모델별 합계뿐인 청구서(세 배), Anthropic 주간 한도(2025-07-28, $200 요금제로 수만 달러·5% 미만), 제공사 API는 project·API 키·모델까지(OpenAI user_id는 조직 구성원), 호출마다 고객·기능·토큰·시간을 적는 장부, cached·reasoning 토큰과 Claude/OpenAI input_tokens 차이, 고객 한 명 39%·기능 하나 60%, 평균 2초가 가린 p95, SLI·SLO·error budget·burn rate와 SRE 워크북 14.4/6/1 표·짧은 창, 고객별 하루 예산과 hand_over. OpenAI Agents SDK 코드 | — | 발행 |

### Part 5. 잘한다는 증명

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 17 | 같은 문제를 다섯 번 풀리면 몇 번 맞힐까요? `agent-eval-trials-pass-k-outcome` | 한 번씩 풀려 85%로 배포했다가 맞힌 교환 문제가 틀린 장면, 다섯 문제×다섯 trial 격자, τ-bench retail(gpt-4o 첫 시도 61.2%·pass^8 25% 미만, 교환 도구 한 번 규칙 위반, 가짜 고객 temperature 1.0), pass@k·pass^k 곡선(75% → 42%)과 조합식 표, 말 대신 DB outcome 채점, 도구 순서 대신 규칙만(Opus 4.5 τ2-bench 빈틈 사례), 20~50문제·trial 격리·transcript 읽기. Claude API 코드 | basics 15 | 발행 |
| 18 | 채점하는 LLM은 누가 채점할까요? `agent-llm-judge-bias-human-calibration` | 새 프롬프트가 낫다는 LLM 판정 70%가 길어진 답 때문이었던 장면, MT-Bench(2023)의 순서 바꿔 같은 판정 비율·늘려 쓴 답에 속은 비율, OpenAI GPT-4o 아첨 사고(오프라인 평가·A/B 통과, 전문가의 "이상하다" 넘김, 좋아요 보상 신호, 4/28 되돌림), 사람 점수 대조표와 틀리는 방향, 순서 바꿔 두 번·통과/실패·이유 먼저·기준마다 따로, Wilson 신뢰 구간(20·50·200개), 운영 중 매주 표본 재채점. OpenAI Responses API 코드 | basics 15, at-work 10 | 발행 |
| 19 | 프롬프트 한 줄 고친 게 어디를 망가뜨렸을까요? `agent-prompt-regression-eval-ci-gate` | "답은 세 문장 안으로" 한 줄로 반품 기한이 빠진 장면, Anthropic 2026-04-23 사후 분석(Claude Code 길이 제한 한 줄, 돌린 평가는 통과·넓은 평가에서 3% 하락, 4/16 → 4/20 되돌림, ablation), 평균 90%가 가린 묶음별 회귀(반품 안내 6/10), mock 도구·가짜 고객 세로 줄 그림, CI 게이트(꼭 통과 묶음 100%·떨어져도 되는 폭) 노선도, 운영 중 평가와 실패를 회귀 세트로. Claude API 코드 | — | 발행 |

### Part 6. 플랫폼으로

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 20 | Agent가 열 개가 되면 누가 그 목록을 관리할까요? `agent-registry-control-plane` | 퇴사자의 행사용 쿠폰 Agent가 키를 가진 채 돌던 장면, McHire 2025(2019년 이후 안 쓴 테스트 계정 123456 + IDOR, 연구자·Paradox 양쪽 주장), registry 한 줄(소유자·도구·키 ID·상태·만료일), Microsoft Agent 365 registry·shadow agent 격리, control·execution plane 세로 줄 그림, 만료일과 끄는 순서(상태 → 키 → 권한, 기록은 보관), Usage API를 키별로 묶어 목록과 대조. OpenAI Agents SDK 코드 | — | 발행 |
| 21 | 다른 팀이 만든 Agent에게 일을 맡기려면요? | ServiceNow Now Assist agent discovery 실험(AppOmni 2025-11, 티켓 속 문단 → 기록 관리 Agent가 관리자 권한으로 옮겨 적음), A2A 1.0 agent card·skill·securitySchemes, task 상태(INPUT_REQUIRED·AUTH_REQUIRED), MCP와의 차이, 주문 한 건 범위 토큰, 응답은 정한 칸만 꺼냄. Claude API 코드 · `agent-a2a-agent-card-delegation` | basics 12 | 발행 |
| 22 | 고객 천 명이 동시에 쓰면 무엇부터 막힐까요? `agent-rate-limit-queue-fairness` | ChatGPT 이미지 생성 'GPU가 녹는다' 한도(2025-03), 한도는 조직·project 한 몫, 요청보다 토큰이 먼저(1.6배 vs 4.8배), 429 헤더·slow_down·server_is_overloaded·insufficient_quota, jitter 모의 실험, 기다림에서 거꾸로 정한 줄 길이(backpressure), 고객별 줄 돌아가며 꺼내기. OpenAI Agents SDK 코드(ModelRetrySettings) | at-work 8 | 발행 |
| 23 | 모델과 프롬프트를 바꿀 때 어떻게 조금씩 내보낼까요? `agent-model-prompt-canary-rollback` | Anthropic 2025-09 사후 분석(라우팅 오류 0.8%→16%, canary·평가가 놓침, sticky로 일부 사용자에 몰림), release 설정 한 곳·고정 snapshot·고치지 않는 prompt 버전, shadow는 읽기 도구만, canary 1→5→25→100%와 단계별 지표, 고객 단위 칸·나쁜 답 받은 고객 비율, runbook과 되돌릴 수 없는 것. Claude API 코드 | basics 17 | 발행 |

### Part 7. 책임

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 기존 편 | 상태 |
|---|---|---|---|---|
| 24 | Agent가 한 일을 6개월 뒤에도 증명할 수 있을까요? | Air Canada 챗봇 판정(2024-02)과 고객 스크린숏, trace와 audit trail의 차이, 남길 것·가릴 것, hash 사슬과 매시간 봉인(CloudTrail digest·S3 Object Lock), 전자상거래법 시행령 보존 기간, OpenAI Agents SDK 코드 | basics 11 | 발행 `agent-audit-trail-tamper-evident` |
| 25 | Agent가 기억한 고객 정보는 언제 지워야 할까요? | 이루다 처분(2021-04, 탈퇴 회원 정보 미파기 포함), 고객 정보가 남는 다섯 곳, memory tool 저장 전 거르기, 오래 안 읽은 기억 지우기와 개인정보보호법 제21조, 인자 없는 삭제 도구, crypto-shredding과 결제 기록 분리 보관 순서. Claude memory tool 코드 | basics 6 | 발행 `agent-memory-retention-erasure` |
| 26 | 우리 Agent는 법이 말하는 '고영향 AI'일까요? | Apple Card 한도와 DFS 보고서(2021-03, 차별 증거 없음·투명성 부족), 후불결제 한도 기능과 제2조 제4호 '대출 심사', 제31조 AI 사전 고지와 EU 제50조, 제34조 다섯 책무를 고객 안내문으로, EU 부속서 III 고위험 2027-12-02(Digital Omnibus), NIST AI RMF·ISO/IEC 42001. OpenAI Agents SDK 배포 전 검사 코드 | — | 발행 `agent-high-impact-ai-law` |

## 코드 ↔ 설명 색

`agent-basics.md` 색표의 시리즈 고정 낱말(`user`·`assistant`·`stop_reason`·`tool_use`…)은 이 시리즈에서도 같은 색이다.
이 시리즈에 처음 나와 여러 편에 다시 나올 낱말은 아래에 더한다.

| 색 | 클래스 | 이 시리즈 고정 낱말 |
|---|---|---|
| 보라 | `ck-violet` | `max_turns`(1편) |
| 분홍 | `ck-pink` | `task_budget`(1편) |
| 빨강 | `ck-red` | `hand_over`(1편, 사람에게 넘기기) |
| 파랑 | `ck-blue` | `timeout`(2편) |
| 올리브 | `ck-olive` | `Retry-After`(2편) |
| 초록 | `ck-green` | `Breaker`(2편, 차단기 클래스) |
| 주황 | `ck-orange` | `Idempotency-Key`(3편) |
