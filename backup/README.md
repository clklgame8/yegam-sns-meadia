# 예감스튜디오 콘텐츠 작업 백업 (2026-12-09)

새 대화에서 이어서 작업할 때 Claude에게: "깃허브 clklgame8/yegam-sns-meadia 의 backup 폴더 받아서 이어서 작업해" 라고 하면 된다.
설명·규칙·결정 사항은 claude.ai 프로젝트 '보컬트레이닝 광고용'의 문서에 있다 (이 폴더는 '작업 파일' 보관용).

## 복원 방법 (Claude용)
```
git clone https://github.com/clklgame8/yegam-sns-meadia.git
cp -r yegam-sns-meadia/backup/workspace/* /home/claude/
pip install --break-system-packages pillow numpy   # ffmpeg 필요
```
코드 안 경로는 /home/claude/... 기준이라 위처럼 /home/claude 에 풀면 그대로 돈다.

## 들어 있는 것
- workspace/pix/sig/ — 보컬 개념 정리 릴스 장면 코드
  - redesign.py: 01 발성(mat), 03 아포지오(app), 04 고음과노래(hi), 05 소리와음악(music) 장면 + EPS 목록
  - passaggio_v2.py: 02 파사지오 장면, headline/footer/concept_card
  - cta.py: 마지막 카카오 채널 안내 장면
  - kit.py: 렌더·인코딩·효과음 도구
- workspace/pix/ref/restyle.py — 레퍼런스 스타일(위 영상 + 아래 검은 띠 자막)로 최종 렌더
  - 사용: `cd /home/claude/pix/sig && python3 /home/claude/pix/ref/restyle.py mat|pas|app|hi|music`
  - 출력: /home/claude/out/레퍼런스스타일/보컬개념정리_0X_*.mp4
- workspace/pix/card/cards.py (3:4, 1080x1440 앱 직접 업로드용) / cards45.py (4:5, 1080x1350 API 업로드용)
  - 사용: `cd /home/claude/pix/sig && python3 /home/claude/pix/card/cards.py` (cards45.py 동일)
- workspace/pix/thumb/thumbs.py — 릴스 썸네일
- workspace/pix/ (기타 png) — 도트 캐릭터(프로듀서) 이미지·합성본
- workspace/assets/gemini/ — 제미나이로 만든 고급 일러스트(고기·당근·양파·토마토·달걀·소금·스튜) — 사물 그림은 이 화풍 유지
- workspace/fonts2/ — 사용 글꼴 (Black Han Sans 등, OFL)
- output/레퍼런스스타일/ — 완성 릴스 01~05
- output/카드뉴스/, output/카드뉴스_4대5/ — 완성 카드뉴스 01~05, 캡션 파일(올릴때_쓸_글_v3.txt)
- output/썸네일/, output/skills/ (마케팅 책 스킬 6개 .skill)

## 넣지 않은 것
- API 키(ElevenLabs 등)는 넣지 않음 — 새 환경에서 다시 입력
- 중간 프레임, 옛 버전 영상
