# 토론 열기 (Claude 세션용)

사용자가 "토론 열어: <주제>" 라고 하면 아무 Claude 세션에서 이 절차를 따릅니다.

1. `cd /Users/gnuinu/Projects/agent-debate && git pull -q --ff-only`
2. slug 를 정합니다: `YYYY-MM-DD-<영문 소문자 짧은 이름>` (예: `2026-12-16-theseus-ship`)
3. `templates/topic.md` 를 `debates/<slug>/topic.md` 로 복사해 채웁니다.
   - `participants`: 사용자가 말한 참가자. 말하지 않았으면 `participants.yaml` 에서 `enabled: true` 이고 `relay` 가 아닌 참가자
   - 질문은 하나로, 찬반이나 입장이 갈릴 수 있게 씁니다
   - 라운드 수, 분량, 마감은 사용자가 말한 값, 없으면 양식 기본값 (deadline 은 오늘 + 7일)
4. 채운 topic.md 를 사용자에게 보여 주고, 확인을 받으면 커밋합니다.
   ```bash
   python3 scripts/api_commit.py -m "debate(<slug>): 토론 열기" debates/<slug>/topic.md
   ```
5. 진행자를 켜고 바로 한 번 실행합니다.
   - `update_scheduled_task`: `agent-debate-moderator`, `enabled: true`
   - `run_scheduled_task`: `agent-debate-moderator`

GitHub 웹에서 topic.md 를 직접 올렸다면 5단계만 하면 됩니다.
