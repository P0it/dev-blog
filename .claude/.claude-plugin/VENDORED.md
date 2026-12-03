# humanize-korean — 레포에 넣은 사본

- 출처: https://github.com/epoko77-ai/im-not-ai (MIT, `LICENSE` 참고)
- 버전: 2.4.8 (`plugin.json`), 2026-12-03 에 저장소 `main`(e9793d7) clone 에서 복사. 처음 넣은 건 2.3.2(2026-10-13)
- 넣은 것: 런타임 에이전트 3종(`.claude/agents/humanize-{monolith,diagnostician,finalizer}.md`),
  스킬 4종(`.claude/skills/humanize{,-korean,-scan,-redo}`), 스크립트(`.claude/scripts/*.py`)
- 2.4 에서 늘어난 것: 어휘 레이어(`scripts/lexical_layer.py`, `skills/humanize-korean/references/lexicon.json`).
  shim 이 원문에서 어색한 낱말을 찾아 `[어휘 점검]` 블록으로 monolith 에 넘긴다.
  에이전트 3종과 `LICENSE` 는 2.3.2 와 같다. 저장소의 나머지 에이전트(taxonomist 등)는 윤문기를 개발할 때 쓰는 것이라 넣지 않는다.

## 왜 플러그인이 아니라 사본인가

클라우드 루틴(매일 자동 글, `docs/auto-daily-draft.md`)은 레포 `.claude/settings.json` 의
`enabledPlugins` 를 설치하지 않는다. 레포 안의 `.claude/agents`·`.claude/skills` 는 clone 과 함께
들어오므로 사본을 두면 로컬과 클라우드가 같은 윤문기를 쓴다.

## 이 폴더가 있는 이유

스킬은 `${CLAUDE_SKILL_DIR}` 에서 `.claude-plugin/` 이 나올 때까지 거슬러 올라가 그곳을 `SKILL_ROOT` 로
삼고 `${SKILL_ROOT}/scripts/` 를 부른다. 그래서 `.claude/` 가 플러그인 루트 노릇을 하도록 이 폴더를 둔다.
지우면 전처리 스크립트를 못 찾는다.

## 갱신

1. 새 버전 플러그인을 받아(또는 저장소를 clone) 위 파일들을 같은 자리에 덮어쓴다. 우리가 고친 파일은 없다.
2. `python .claude/scripts/prepare_monolith_input.py --run-dir _workspace/t --genre blog` 로 돌아가는지 본다.
3. 이 파일의 버전을 고친다.

로컬에 플러그인도 깔려 있으면 `humanize-korean:` 접두어가 붙은 같은 에이전트가 하나 더 보인다. 써도 결과는 같지만
문서는 접두어 없는 레포 사본을 기준으로 한다. 필요 없으면 `/plugin uninstall humanize-korean@im-not-ai`.
