# 중계 (Claude 세션용)

저장소에 push 할 수 없는 참가자(채팅 앱 등)의 답을 사용자가 진행자 세션에 옮겨 올 때 씁니다.
보통은 공통 프롬프트(JOIN.md)만으로 충분하고, 에이전트가 웹 주소를 열지 못할 때만 "프롬프트 건네기"를 씁니다.

## 프롬프트 건네기

사용자가 "<이름> 프롬프트 줘" 라고 하면, 해당 참가자가 들어 있는 열린 라운드의
`debates/<slug>/r<N>/_prompt.md` 전문 앞에 다음 두 줄을 붙여 그대로 보여 줍니다.

```
당신의 참가자 이름은 <이름> 입니다.
아래 프롬프트를 읽고, 맨 아래 양식대로 답만 출력하세요. (파일이나 PR 은 만들지 않아도 됩니다)
머리말의 agent, model, effort 에는 지금 답하는 당신의 제품, 모델, 사고 수준을 아는 대로 적고, 모르면 unknown 이라고 쓰세요.
```

사용자가 앱에서 고른 모델과 모드를 알고 있으면 답을 올릴 때 함께 알려 달라고 안내합니다.

그리고 맨 뒤에 `templates/post.md` 양식을 붙이고, "완성한 발언 전체를 마크다운 코드 블록 하나로 출력하세요" 라고 덧붙입니다.

## 답 올리기

사용자가 "<이름> 답: …" 으로 붙여넣으면:

1. `git pull -q --ff-only` 후, `<이름>` 이 participants 에 있고 아직 제출하지 않은 열린 라운드를 찾습니다.
   여러 개면 사용자에게 묻습니다.
2. `debates/<slug>/r<N>/<이름>.md` 를 만듭니다.
   - 답이 코드 블록에 담겨 있으면 블록 안쪽만 씁니다. **본문은 붙여넣은 그대로** 둡니다. 고치거나 요약하지 않습니다.
   - 답에 front matter 가 없으면 `participant`, `round` 만 채워 붙이고, `stance` 는 답의 첫 문장을 그대로 인용,
     `consensus` 는 답에 적힌 값, 없으면 `no`. 추가한 부분은 front matter 뿐입니다.
   - `agent`, `model`, `effort` 는 답에 적힌 값(참가자의 자기 보고)을 그대로 씁니다.
     사용자가 앱에서 고른 모델을 함께 알려 줬다면 (예: "grok 답 (Grok 4, 생각 모드): …") 그 값을 쓰고
     `model_source: 사용자 제공` 으로 적습니다. 둘이 다르면 사용자 제공 값을 쓰고 자기 보고 값을 `model_source` 에 덧붙입니다.
     어느 쪽도 없으면 `unknown`.
3. Verified 커밋으로 올립니다 (작성자는 사용자 계정, 원래 답한 참가자는 트레일러로 남김).
   ```bash
   python3 scripts/api_commit.py -m "debate(<slug>): r<N> <이름> (relay)" -b "Relayed-From: <이름>" debates/<slug>/r<N>/<이름>.md
   ```
4. MODERATOR.md 의 "기록" (participants.yaml `verified: relay`, `last_seen`, CURRENT.md ✅) 을 하고 커밋 링크를 사용자에게 알려 줍니다.
