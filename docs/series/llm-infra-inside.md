# LLM 인프라 들여다보기 — 시리즈 계획

`LLM 인프라 입문`(`llm-infra-basics`, 12편)을 `/basics` 한 열 형식으로 다시 쓰는 시리즈다.
2026-12-02 사용자가 "가독성이 너무 떨어진다"며 `ai-native-dev`(11)·`llm-infra-basics`(12)·`ai-service-track`(14)를
`/basics` 로 전면 재작성하고 원문은 가리기로 했다. 원문을 어떻게 가릴지 물었을 때 **새 시리즈로 따로** 만들기로 했다.

- **series 슬러그:** `llm-infra-inside`. 편 slug 는 새로 짓는다(옛 slug 와 겹치지 않게).
- **원문 처리:** 12편을 다 쓰고 나면 옛 `llm-infra-basics` 글을 draft 로 내려 가린다. 그 전까지는 둘 다 보인다.
  내릴 때 다른 글에서 옛 slug 로 건 내부 링크를 새 slug 로 바꾼다.
- **주제는 옛 계획(`docs/series/llm-infra-basics.md`)의 편 목록을 따른다.** 문장·그림은 옮기지 않고 `/basics` 형식으로 새로 쓴다.
  옛 글의 숫자는 쓰기 직전에 Hugging Face config·모델 카드로 다시 확인한다.
- **공통 예시 모델:** Qwen2.5-7B 하나로 1~5편의 숫자를 잇는다(파라미터 수 → 파일 크기 → VRAM → KV Cache).
- **한 편씩 검토:** 1편을 만들고 사용자 검토를 받은 뒤 2편부터 쓴다.

## 쓸 때 지킬 것

- 형식은 `/basics`(`.claude/commands/basics.md`)와 `docs/series/agent-basics.md` 「형식」 표를 그대로 따른다.
- 코드는 LLM 호출이 없는 편이 많다. 그때는 표준 라이브러리로 직접 세거나 재는 짧은 스크립트를 두고 실제로 돌린 결과를 적는다.

## 편 목록

상태: `계획` → `발행`.

| # | 이 편의 질문 | 개발자 핵심 | 옛 글 | 상태 |
|---|---|---|---|---|
| 1 | LLM 이름 뒤의 7B는 무엇을 70억 개 센 걸까요? (`llm-7b-parameter-count-file`) | 파라미터·가중치, 학습 vs 추론, config.json 으로 개수 세기, safetensors 목차·BF16, 파일 크기 = 개수 × 바이트, 이름 읽기(FP8·MoE) | `llm-parameters-7b-explained` | 초안 |
| 2 | LLM은 다음 토큰 하나를 어떤 순서로 고를까요? | 토큰화, 임베딩, Transformer 블록, 확률표, 자기회귀 | `transformer-attention-how-llm-reads` | 계획 |
| 3 | 답의 첫 글자만 왜 늦게 나올까요? | Prefill·Decode, KV Cache 크기와 GQA, TTFT·TPOT | `prefill-decode-kv-cache` | 계획 |
| 4 | 7B 모델에 GPU 메모리가 얼마나 필요할까요? | VRAM 계산, 숫자 형식, 양자화 | `gpu-vram-fp16-int4-quantization` | 계획 |
| 5 | 같은 GPU로 여러 사람의 질문을 동시에 받으려면요? | vLLM, PagedAttention, Continuous Batching | `pytorch-to-vllm-serving` | 계획 |
| 6 | GPU 한 장이 모자라거나 남으면 어떻게 나눌까요? | Tensor·Pipeline Parallel, Kubernetes, MIG, llm-d | `enterprise-llm-serving-kubernetes-llm-d-mig` | 계획 |
| 7 | 모델 전체를 다시 학습하지 않고 고칠 수 있을까요? | 파인튜닝, LoRA, QLoRA | `fine-tuning-lora-qlora-peft` | 계획 |
| 8 | 벡터 DB는 100만 개 문서에서 어떻게 빨리 찾을까요? | 코사인 유사도, ANN, HNSW, IVF | `rag-embedding-vector-db` | 계획 |
| 9 | 인터넷이 끊긴 회사 안에서 LLM을 돌리려면요? | 폐쇄망 반입, 해시·서명, 미러 저장소 | `air-gapped-rag-on-premise-llm` | 계획 |
| 10 | AI가 쓰는 데이터는 어디에 어떤 모양으로 쌓일까요? | Data Lake, Parquet, Iceberg, Spark | `ai-data-platform-lake-iceberg-spark-starrocks` | 계획 |
| 11 | 모든 AI 문제에 LLM이 정답일까요? | XGBoost, 시계열 기초 모델, Two-Tower | `beyond-llm-xgboost-timesfm-two-tower` | 계획 |
| 12 | 배포한 모델은 왜 조용히 나빠질까요? | Drift, precision·recall, TCO, SBOM | `ai-in-production-drift-precision-recall-tco-sbom` | 계획 |
