# LLM을 서비스에 붙여 보기 — 시리즈 계획

`AI Service Track`(`ai-service-track`, 14편)을 `/basics` 한 열 형식으로 다시 쓰는 시리즈다.
2026-12-02 사용자가 "가독성이 너무 떨어진다"며 `ai-native-dev`·`llm-infra-basics`·`ai-service-track` 을 `/basics` 로
다시 쓰고 원문은 가리기로 했다. 2026-12-03 LLM 인프라를 맨 뒤로 미루고 이 시리즈를 먼저 쓴다.

- **series 슬러그:** `llm-service-basics`. 편 slug 는 새로 짓는다(옛 slug 와 겹치지 않게).
- **안 겹치는 편만 새로 쓴다(2026-12-03 사용자 결정).** 옛 14편 가운데 이미 `/basics` 시리즈(agent-basics·agent-at-work)가
  같은 주제를 다룬 8편은 다시 쓰지 않고, 옛 글을 가릴 때 같은 주제의 글로 리다이렉트한다. 새로 쓰는 것은 6편이다.
- **원문 처리:** 6편을 다 쓰고 나면 옛 `ai-service-track` 글 14편을 draft 로 내리고 아래 표대로 리다이렉트한다.
  다른 글에서 옛 slug 로 건 내부 링크도 새 slug 로 바꾼다.
- **바탕 자료는 외부 교육 자료다.** 출처(기관·강의 이름·URL)를 글·캡션·참고 자료·이 문서·커밋 어디에도 쓰지 않는다.
- **provider 균형:** 옛 시리즈는 `openai` SDK 하나였다. 편마다 Claude 와 OpenAI 를 번갈아 쓰고, 이름이 다르면 둘 다 적는다.
- **실험은 실제로 돌린다.** API 키가 없으면 `claude -p --setting-sources "" --strict-mcp-config --tools "" --system-prompt …`
  로 Claude 에 그대로 보내 같은 조건을 열 번씩 세고, 센 숫자만 그림에 쓴다. 코드의 요청 모양은 로컬 가짜 서버로 확인한다.
- **한 편씩 검토:** 1편을 만들고 사용자 검토를 받은 뒤 2편부터 쓴다.

## 쓸 때 지킬 것

- 형식은 `/basics`(`.claude/commands/basics.md`)와 `docs/series/agent-basics.md` 「형식」 표를 그대로 따른다.
- 공통 예시: 배달 앱 리뷰. 1·2편은 리뷰 분류를 키우고, 3~6편은 문서·음성·사진으로 넘어간다.

## 편 목록

상태: `계획` → `초안` → `발행`.

| # | 이 편의 질문 | 개발자 핵심 | 옛 글 | 상태 |
|---|---|---|---|---|
| 1 | 프롬프트에 예시를 넣으면 LLM은 뭘 배울까요? (`few-shot-examples-what-llm-copies`) | system·user·assistant, 형식은 지시 한 줄, 예시가 옮기는 것(모양·낱말·경계), 경계는 말로, 예시는 태그로 구분, 예시를 넣는 두 자리, 마지막 assistant 미리 채우기 400, thinking 과 `max_tokens`, 답 검사 | `prompt-engineering-roles-few-shot` | 초안 |
| 2 | 같은 AI인데 왜 내 답만 쓸모없을까요? | 요청서 칸(역할·맥락·할 일·제약·출력), 템플릿과 프롬프트 캐싱, 할루시네이션 줄이기, 입력 정제 | `prompt-structure-hallucination-clean-data` | 계획 |
| 3 | 논문 요약 AI가 쪽 번호부터 지우는 이유는요? | PDF 는 좌표에 찍힌 글자, 머리말·꼬리말, 2단 순서, 레이아웃 분석, 파일째 넣기, 긴 문서 나눠 요약 | `pdf-summary-pymupdf-header-footer` | 계획 |
| 4 | AI 받아쓰기는 왜 처음 듣는 낱말을 틀릴까요? | 샘플링·스펙트로그램, 30초 창, keywords, 파일 크기 제한, 로컬 Whisper, 타임스탬프 | `speech-to-text-gpt-transcribe-whisper` | 계획 |
| 5 | 회의록 AI는 누가 말했는지 어떻게 알까요? | VAD, 목소리 임베딩·군집화, 겹친 말, 낱말 단위 화자 붙이기, 이름 매핑, 회의록 스키마 | `speaker-diarization-meeting-minutes` | 계획 |
| 6 | 사진은 잘 설명하는 AI가 그래프 숫자는 왜 틀릴까요? | 패치와 토큰 계산, `detail`, 잘라 보내기, base64·file_id, 여러 장 이름표 | `gpt-vision-image-quiz-tts` | 계획 |

## 겹쳐서 다시 쓰지 않는 옛 글 (가릴 때 리다이렉트)

| 옛 # | 옛 slug | 넘길 곳 |
|---|---|---|
| 2 | `multi-turn-chat-conversation-state` | `llm-api-messages-tokens-stateless` |
| 7 | `stock-chatbot-function-calling-streaming` | `llm-tool-agent-first-step` |
| 9 | `langchain-lcel-prompt-model-parser` | `langchain-create-agent-vs-hand-loop` |
| 10 | `langchain-runnable-memory-streamlit-chatbot` | `agent-context-window-memory-summarize` |
| 11 | `agent-tool-use-message-trace` | `agent-evaluation-trace-llm-judge` |
| 12 | `rag-chroma-metadata-filter-mmr` | `rag-chunk-embedding-vector-db-basics` |
| 13 | `langgraph-checkpointer-sqlite-summarization` | `langgraph-state-node-edge-basics` |
| 14 | `mcp-servers-agent-tool-choice` | `mcp-host-client-server-basics` |

## 1편 실험 기록 (2026-12-03, Claude Haiku 5.5, 같은 리뷰를 조건마다 10번)

리뷰: "치킨은 바삭했는데 배달이 40분 늦었어요." 원본 답은 scratchpad 에만 있고, 숫자는 아래가 전부다.

| 조건 | 결과 |
|---|---|
| 지시만("긍정, 부정, 섞임 중 하나로 분류") | 섞임 10, 낱말 하나로 끝난 답 0 |
| 지시 + "답은 낱말 하나만" | 섞임 10, 낱말 하나 10 |
| 지시 + 예시 셋(섞임 예시 = 포장)을 리뷰 앞에 이어 붙임 | 부정 10 |
| 위에서 섞임 예시를 배달 지연으로 | 섞임 7, 부정 3 |
| 예시 낱말을 좋음·나쁨·반반으로 | 나쁨 6, 반반 4, 지시 낱말 0 |
| 지시에 섞임 기준 한 문장 + 낱말 하나 | 섞임 10 |
| 위 지시 + 예시를 리뷰와 한 메시지에 이어 붙임 | 섞임 6, 부정 2, 긍정 2 |
| 위 지시 + 예시를 `<examples>` 태그로 묶어 지시에 | 섞임 10 |
