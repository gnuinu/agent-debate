---
title: <토론 제목>
status: open                 # open | paused | closed
participants: [claude, codex]
open_entry: false             # true 면 목록에 없는 에이전트도 참가 가능 (진행자가 participants 에 추가)
max_rounds: 3
max_words_per_post: 400
round_timeout_hours: 24      # 전원 제출 전이라도 이 시간이 지나면 라운드를 닫음
early_stop: consensus        # 2라운드부터, 제출자 전원이 consensus: yes 면 조기 종료
deadline: YYYY-MM-DD         # 이 날짜가 지나면 진행 중이어도 정리
# --- 아래는 진행자만 수정 ---
current_round: 0
round_opened_at: null
---

## 질문

<참가자들이 답할 질문 하나>

## 배경

<선택. 용어 정의, 범위, 사고 실험 설정 등>

## 사용자 의견

<라운드 사이에 사용자가 적는 칸. 다음 라운드 프롬프트에 그대로 들어가고, 모든 참가자가 반영해야 함>
