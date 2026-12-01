# Agent를 일하게 만들기 — 시리즈 계획

Agent·RAG 기초를 아는 개발자가 **실제 업무에 넣을 때 정해야 하는 것**을 다루는 트랙이다. 사용자가 2026-11-30 에
외부 AI Agent 강의 자료 1~3강(Agent · RAG · 하네스)을 분석해 새 시리즈로 만들자고 했다.
이 문서가 시리즈의 원본이다. 편을 만들 때마다 상태 칸을 고친다.

- **출처를 드러내지 않는다 (2026-11-30 사용자 지시 — "이런 거 절대 나오면 안 돼").** 바탕으로 삼은 강의의 기관명·강의명·URL, "강의에서는 ~" 같은 문장을 글 본문·그림 캡션·참고 자료·이 문서·커밋 메시지 어디에도 쓰지 않는다(이 저장소는 공개다). 강의 예시를 바꿔 썼다는 말도 쓰지 않는다. 참고 자료에는 공식 문서·원저자 글만 둔다. 원본 주소는 로컬 메모리에만 있다.
- **series 슬러그:** `agent-at-work`. frontmatter 에 `series: agent-at-work`, `series_order: N`. `series` 테이블 행은 1편을 적재할 때 만들었다(2026-11-30) — 행이 없으면 `npm run draft` 가 "series_slug 컬럼이 없다"는 경고를 내고 시리즈만 빼고 적재한다(실제 원인은 외래 키).
- **형식:** 「AI Agent, 기초부터 하나씩」과 같다. 원본 규약은 `docs/series/agent-basics.md` 「형식」 표와 코드 ↔ 설명 색표이고,
  스타일도 `scripts/agent-basics/style.css` 한 벌을 함께 쓴다(`npm run basics -- restyle` 이 두 시리즈를 함께 굽는다).
  뼈대는 `npm run basics -- new <N> <slug> "<제목>" --series agent-at-work`. 절차는 `/basics`.
- **독자:** `agent-basics` 와 같다 — 도입은 처음 접하는 사람 눈높이, 본문은 개발자가 실제로 쓸 핵심까지(`POSTING.md` 5-0).
- **범위 (2026-11-30 사용자 결정):** 강의 목차를 그대로 옮기지 않는다. 1일차의 기초(토큰·메시지·Tool Calling·Agent 반복문·LangChain·MCP)는
  `agent-basics` 가 이미 썼으므로 빼고, **업무 설계 · RAG 운영 · 코딩 Agent 하네스**를 쓴다. 기초가 필요하면 그 편을 참고 자료로 잇는다.
- **근거:** 강의 자료는 출발점이다. 예시는 조금씩 바꾸고(강의의 휴가·영업·컴플레인 실습을 살리되 그대로 옮기지 않는다),
  수치·API·권장 방식은 편마다 쓰기 직전에 공식 문서로 다시 확인해 최신 기준으로 고친다. 강의와 다르게 쓴 곳은 이 문서 「강의와 달라진 점」에 적는다.
- **provider 균형:** Claude 와 OpenAI 를 섞는다. 필드 이름이 다르면 둘 다 적는다.

## 쓸 때 지킬 것 (사용자 피드백)

| 날짜 | 지적 | 반영 |
|---|---|---|
| 2026-11-30 (1편) | "갑자기 코파일럿이 왜 나와?" — 강의 목차의 챗봇·코파일럿·Agent 구분을 편의 질문과 상관없이 첫 섹션에 넣었다 | 강의에 있던 개념이라도 그 편의 질문에 답하는 데 필요할 때만 쓴다. 1편에서 뺐다 |
| 2026-11-30 (1편) | 상자 흐름도는 "AI 슬롭", 시각자료가 약하다 | 노선도·처리 기록·실물 위 펜 메모로 다시 그렸다. 규약은 `agent-basics.md` 「형식」과 `/basics` 그림 부품 표 |
| 2026-11-30 (1편) | "한도가 뭐야, 번역이 이상하다" | 리드에 규정(택시비 1회 3만 원)을 먼저 알리고 "규정 금액을 넘는지 확인"으로 풀어 썼다 |
| 2026-11-30 (1편) | 강의 출처가 참고 자료에 나왔다 — "절대 나오면 안 돼" | 출처를 글·문서·커밋 어디에도 쓰지 않는다(`/basics` 1단계) |
| 2026-11-30 (1편) | 그림을 여러 번 고침 — 실사 사진, 정적·동적 차이, 구역 구분, 범례, 세로 줄 그림의 주고받는 내용 | 원칙은 `/basics` 4단계 「그림 만들기」 표에 모았다. 1편이 그림 견본이다 |

## 강의에서 가져온 것 (2026-11-30 분석)

| 강의 | 내용 | 이 시리즈 |
|---|---|---|
| 1일차 AI Agent (PDF 40장 + 실습 4개) | Chatbot·Copilot·Agent, Workflow vs Agent, AX, LLM·토큰·Context, CoT·ReAct, 역할, 프롬프트·파인튜닝, RAG 맛보기, Tool Calling, MCP, LangChain·LangGraph, n8n. 실습: 휴가 문의·미팅 브리핑·컴플레인 접수·이력서 채점 Agent | 1~4편. 기초는 `agent-basics` 로 잇는다 |
| 2일차 RAG (PDF 41장 + Mini NotebookLM 8단계) | RAG vs SQL, 파싱·청킹·임베딩·메타데이터, Top-K·임계값·리랭킹·하이브리드, Query Rewrite, 출처, 지연 예산, 증분 인덱싱·버전, 임베딩 모델 무중단 교체, 권한 필터·멀티테넌트, 평가·모니터링 | 5~10편 |
| 3일차 하네스 (PDF 오전 이론만, 오후 실습 자료 없음) | Context Engineering, CLAUDE.md 는 안내판, Harness = 모델 + 실행 환경, Skill·Hook·Subagent·Memory·Permission, GitHub MCP, 도구는 필요한 것만, 하네스 플러그인을 다 깔면 생기는 일 | 11~13편 |

## 강의와 달라진 점

| 편 | 강의 | 이 시리즈 | 근거 |
|---|---|---|---|
| 1 | 휴가 신청 n8n 흐름 | 출장비 정산 흐름으로 바꿈(기존 10편이 환불 Agent 를 이미 씀) | — |
| 1 | AI 를 넣기 좋은 지점 세 가지(규칙이 많은 업무·비정형 데이터·상황 판단) | OpenAI 「A practical guide to building agents」의 세 기준(복잡한 판단·유지하기 힘든 규칙·비정형 데이터)과 같다는 근거를 붙임 | OpenAI 가이드 6쪽 |
| 2 | 파인튜닝은 Prompt 수정보다 무거운 선택지로 소개(공급사 지원은 다루지 않음) | 2026-11-30 기준 공급사 상황을 표로 더함: OpenAI 셀프서비스 파인튜닝 종료(2026-05-07 신규 조직 차단, 12-15 전면 중단, 기존 모델은 바탕 모델 종료까지), Claude 는 Bedrock 의 Claude 3 Haiku 만, Gemini 는 Vertex AI 지도·선호 튜닝 | OpenAI Deprecations·SFT 문서, AWS·Google 문서 |
| 2 | LoRA/PEFT 로 비용이 낮아질 수 있다고만 언급 | LoRA 논문 수치(GPT-3 175B 대비 학습 파라미터 1/10,000, GPU 메모리 1/3, 추론 지연 없음)를 붙임 | arXiv 2106.09685 |
| 2 | Reasoning 모델에는 결과 중심 지시 | OpenAI "단계별 생각 지시 불필요·예시 없이 먼저", Anthropic "손으로 적은 단계보다 일반적인 지시"를 근거로 붙이고 예시 개수(3~5개)·`<example>` 태그 권장을 더함 | OpenAI Reasoning best practices, Anthropic Prompting best practices |
| 3 | 조회 툴이 사번·이름을 인자로 받는 설계(`get_leave_balance(emp_id)`), Claude SDK Tool Calling | 본인 조회 도구는 입력 칸 없이 만들고 사번은 로그인 정보에서 코드가 넣음(남의 기록 노출 방지), 신청 도구는 확인 버튼을 코드에 둠, 예시 데이터·이름을 바꾸고 코드는 OpenAI Responses API 로 | OpenAI Function calling "Don't make the model fill arguments you already know", OpenAI Agent 가이드(위험한 동작은 사람 확인) |
| 4 | 컴플레인 접수·로드밸런싱과 이력서 채점 실습(툴 5~6개 연쇄, calculate_score 강제) | 고객센터 문의 접수로 바꾸고 배정 쏠림·영업일 기한(성탄절·주말)·지원서 채점을 한 편에. 배정은 트랜잭션 안에서, 점수에 쓰면 안 되는 값(이름·나이·성별)은 뽑지 않음을 더함. 코드는 Claude structured output(`messages.parse`) | Anthropic Structured outputs |
| 5 | 정형/비정형 구분 표, 휴가 예시(잔여 연차 vs 규정) | 고객센터(주문 DB vs 설명서·환불 규정)로 바꾸고, 벡터 검색이 비슷한 주문번호를 가져오는 실패, text-to-SQL 인젝션과 자리 표시자, OpenAI 내장 file_search 를 더함 | Anthropic Contextual Retrieval(TS-999), Python sqlite3 문서, OpenAI File search |
| 6 | 파싱·청킹·Top-K·임계값·리랭킹·하이브리드를 항목별로 설명 | 하나의 깔때기(1만 → 2,400 → 20 → 3)로 묶고, OpenAI vector store 기본값(800토큰·overlap 400, 결과 기본 10개·최대 50, score_threshold, RRF 비중), Anthropic Contextual Retrieval 수치(검색 실패 49%·리랭킹 더해 67% 감소), RRF 1/(60+순위)를 더함 | OpenAI Retrieval, Anthropic Contextual Retrieval, Cormack 2009 |
| 7 | Query Rewrite·Multi-Query, Context 구성(중복·폐기 버전·출처) | 대화 맥락이 빠진 검색으로 시작해, 옛 버전 규정이 섞이면 생기는 일, OpenAI `rewrite_query`, Claude citations(`search_result` 블록·`cited_text`)로 문장마다 근거 붙이기를 더함 | Anthropic Search results·Citations, OpenAI Retrieval |
| 8 | 권한 Metadata(allowed_roles 등)·멀티테넌트 두 선택, CEO 보상 기밀 문서 예시 | 조직 개편안 예시로 바꾸고, 프롬프트 지시가 새는 이유, OpenAI attributes(파일 단위·16개)와 filters, 권한 변경은 꼬리표만(재임베딩 없음), 권한별 캐시 키를 더함 | OWASP LLM08:2025, OpenAI Retrieval |
| 9 | 인덱싱 전략 표, 버전 관리 필드, Blue-Green·Alias 전환, 교체 체크리스트 | 1편 출장 규정 개정(택시비 4만 원)으로 이어 쓰고, 해시 지문 대조 그림, 새 청크를 먼저 넣고 옛 청크를 지우는 순서, OpenAI 임베딩 차원(1536·3072), Qdrant alias 의 한 번에 처리되는 전환을 근거로 붙임 | Qdrant Collections, OpenAI Embeddings |
| 10 | 평가 영역 표(Retrieval·Relevance·Groundedness·Correctness·Citation·Latency), 테스트 데이터셋 표, 모니터링 지표 나열, 성능 개선 8단계 | 1편 출장 규정으로 이어 써 해외 숙박비 표가 깨진 사례 하나로 묶음. 검색이 끝난 곳·답이 나온 곳 두 군데에서 잰다는 노선도, ①·②로 채점한 시험 문제 표, 점검표 펜 메모, 단계별 시간 폭포, 지표마다 오르면 볼 곳 표, Claude 채점 코드(이유 먼저 쓰는 칸). Anthropic 평가 안내(자동 채점·문제 수 우선·채점 LLM에 thinking), OpenAI Evals 읽기 전용 전환(2026-11-30)과 Promptfoo 를 근거로 붙임 | Anthropic Define success criteria and build evaluations, OpenAI Cookbook Moving from OpenAI Evals to Promptfoo |
| 11 | Todo 앱 데모, Claude Code = 모델 + 실행 환경 그림, Goal→Inspect→Plan→Act→Observe→Verify 반복, 프롬프트 vs 하네스 8단계 | 실패한 로그인 테스트 하나를 API와 Claude Code에 똑같이 시킨 두 화면으로 시작. 마구를 찬 말 실사(CC0)로 하네스 뜻 풀이, 같은 모델에 붙은 도구 노선도(API·웹 앱·Claude Code), LLM이 다섯 번 불리는 세로 줄 그림, 권한 묻는 화면 펜 메모와 권한 모드·체크포인트, 요약 전후 컨텍스트 띠(CLAUDE.md는 요약 뒤 다시 읽힘), OpenAI Responses API로 짠 작은 하네스 코드를 더함 | Claude Code How Claude Code works·Best practices·Memory, Claude Agent SDK Overview, OpenAI Unrolling the Codex agent loop |
| 12 | Context Engineering 정의, 책상 비유, Context Stuffing 금지, Right Context at the Right Time, 거대한 CLAUDE.md vs 안내판, Tool이 많으면 판단이 어려움 | 2,400줄 CLAUDE.md 목차 펜 메모로 시작(pnpm 규칙이 묻힘). 문서 기준 200줄 안쪽·"코드로 알 수 있고 실제로 읽어 볼 것인가" 두 질문, 지운다·남긴다 두 칸, 안내판 실사(CC0)와 경로만 적기 vs `@` 가져오기(통째로 실림)를 바로잡음, paths 규칙·하위 폴더 CLAUDE.md·스킬 본문이 들어오는 때 노선도, 예외 없는 규칙은 hook, GitHub MCP `--toolsets` 칩, Claude count_tokens·판정 코드를 더함 | Claude Code Best practices·Memory, GitHub MCP Server README |
| 13 | TDD Skill 예시, Hook(이벤트 → 자동 동작), Planner·Developer·Reviewer 여러 AI, Memory·Permission, MCP 구조·Tools/Resources/Prompts, GitHub MCP, 하네스 플러그인 세 개를 다 깔면 생기는 일 | 한 주에 반복한 다섯 마디를 보낼 곳 펜 메모로 시작하고 문서의 "하나씩 늘리는 순서" 표를 붙임. 배포 SKILL.md 펜 메모(이름·설명만 늘 보임, disable-model-invocation), hook 걸리는 순간 노선도(PreToolUse·PostToolUse·Stop, 종료 코드 2), settings.json 의 deny·ask·allow 순서, 서브에이전트는 컨텍스트 띠로, 자동 메모리 200줄·25KB, MCP 보다 CLI 가 쉬울 때. 플러그인 이름은 a·b·c 로 지우고 겹치는 스킬·hook 칩으로 보임. 코드는 LLM 없는 hook 스크립트(.env 막기 + Stop 에서 타입 검사·테스트) | Claude Code Extend Claude Code·Skills·Hooks·Permissions·Subagents·Plugins |

## 편 목록

상태: `계획` → `초안`(적재됨) → `발행`.

### Part 1. Agent를 업무에 넣기

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 `agent-basics` 편 | 상태 |
|---|---|---|---|---|
| 1 | 이 일은 Agent에게 맡길까, 그냥 코드로 짤까요? (`agent-or-workflow-llm-judgment`) | 챗봇·코파일럿·Agent, 다음 행동을 누가 정하나(워크플로 vs Agent), LLM 에 맡길 판단의 세 기준, 고정 흐름 안의 LLM 한 칸, 결과 형식 검사와 사람 승인 | 1 · 5 · 14 | 발행 |
| 2 | 프롬프트로 고칠까, 모델을 다시 학습시킬까요? (`prompt-or-fine-tune-weights`) | 사전 학습·파인튜닝·프롬프트·RAG, 가중치, LoRA·관리형 파인튜닝, 추론 모델에는 결과 중심 지시 | 2 · 7 | 발행 |
| 3 | 휴가 문의 Agent는 숫자와 규정을 어디서 가져와야 할까요? (`leave-agent-db-policy-quote`) | 숫자는 DB 도구, 규정은 원문 인용, 애매하면 되묻기(동명이인), 쓰기 도구 전 확인, 시스템 프롬프트 규칙 | 3 · 11 | 발행 |
| 4 | Agent에게 점수 계산과 담당자 배정을 맡겨도 될까요? (`agent-calc-assign-in-code`) | 계산·배정은 코드, LLM 은 읽기·분류, 결과 형식 고정, 로드밸런싱 | 3 · 5 | 발행 |

### Part 2. RAG를 서비스로

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|
| 5 | 이 질문은 RAG로 찾을까, DB에서 꺼낼까요? (`rag-or-sql-which-data`) | 정형·비정형·반정형, 섞인 질문, SQL 도구 + RAG | 7 · 8 | 발행 |
| 6 | 10,000개 청크 중 왜 이 3개가 LLM에게 갔을까요? (`rag-chunk-topk-rerank-hybrid`) | 파싱·정리, 문서 종류별 청킹·overlap, Top-K·임계값, 리랭킹, 하이브리드 검색 | 7 | 발행 |
| 7 | 사용자가 대충 물어도 맞는 문서를 찾으려면요? (`rag-query-rewrite-context-citations`) | Query Rewrite·Multi-Query, 컨텍스트 조립(중복·버전), 출처 표시 | 8 | 발행 |
| 8 | 권한 없는 문서가 답에 섞이지 않게 하려면요? (`rag-permission-filter-tenant`) | 메타데이터 필터, 검색 단계에서 막기, 공유 인덱스 vs 테넌트 분리 | 16 | 발행 |
| 9 | 규정이 바뀌거나 임베딩 모델을 바꾸면 무엇을 다시 해야 할까요? (`rag-reindex-version-model-swap`) | 해시 변경 감지, upsert·tombstone, 버전 메타데이터, blue-green 재색인 | 7 | 발행 |
| 10 | RAG 답이 이상할 때 어디부터 봐야 할까요? (`rag-eval-retrieval-answer-latency`) | 지연 예산, 검색과 생성을 나눠 평가, 테스트 질문 세트, 모니터링 지표, 점검 순서 | 15 | 발행 |

### Part 3. 코딩 Agent의 하네스

| # | 이 편의 질문 | 개발자 핵심 | 이어 볼 편 | 상태 |
|---|---|---|---|---|
| 11 | 같은 모델인데 Claude Code는 왜 API 호출보다 일을 잘할까요? (`claude-code-harness-loop-tools-permission`) | 하네스 = 반복·도구·권한·컨텍스트 관리, 웹 앱과 API 의 차이 | 1 · 9 | 발행 |
| 12 | CLAUDE.md에는 무엇을 적어야 할까요? (`claude-md-what-to-write-signpost`) | 필요한 것을 필요할 때, 안내판 CLAUDE.md, 도구 수 줄이기 | 6 | 발행 |
| 13 | 같은 말을 매번 하지 않으려면 무엇을 만들어야 할까요? (`claude-code-skill-hook-subagent-plugin`) | Skill·Hook·Subagent·Memory·Permission, MCP 로 넓히기, 플러그인을 다 깔면 생기는 일 | 12 · 14 | 발행 |

## 코드 ↔ 설명 색

`agent-basics.md` 색표의 시리즈 고정 낱말(`user`·`assistant`·`developer`·`stop_reason`…)은 이 시리즈에서도 같은 색이다.
이 시리즈에 처음 나와 여러 편에 다시 나올 낱말은 아래에 더한다.

| 색 | 클래스 | 이 시리즈 고정 낱말 |
|---|---|---|
| 분홍 | `ck-pink` | `text_format`(1편) |
| 파랑 | `ck-blue` | `category`(1편) |
