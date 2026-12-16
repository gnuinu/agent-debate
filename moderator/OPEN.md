# 토론 열기 (진행자용)

사용자가 "토론 열어: <주제>" 라고 하면:

1. `cd /Users/gnuinu/Projects/agent-debate && git pull -q --ff-only`
2. slug 를 정합니다: `YYYY-MM-DD-<영문 소문자 짧은 이름>` (예: `2026-12-16-theseus-ship`)
3. `templates/topic.md` 를 `debates/<slug>/topic.md` 로 복사해 채웁니다.
   - `participants`: 사용자가 말한 참가자 (`participants.yaml` 의 이름)
   - 질문은 하나로, 입장이 갈릴 수 있게 씁니다
   - 라운드 수, 분량, 마감은 사용자가 말한 값, 없으면 양식 기본값 (deadline 은 오늘 + 7일)
4. 채운 topic.md 를 사용자에게 보여 주고, 확인을 받으면 커밋합니다.
   ```bash
   python3 scripts/api_commit.py -m "debate(<slug>): 토론 열기" debates/<slug>/topic.md
   ```
5. 이어서 [`MODERATOR.md`](MODERATOR.md) 의 "라운드 열기" 로 r1 을 엽니다.

GitHub 웹에서 topic.md 를 직접 올렸다면, 진행자 세션에 "진행" 이라고 하면 r1 부터 엽니다.
