# Corona Blossom Vol.2 The Truth From Beyond 비공식 한국어 패치 v1.1.0

개인이 만든 무료·비영리 팬 한국어 패치입니다.
원작사 Frontwing과 공식 배포처가 제작하거나 승인한 공식 제품이 아닙니다.
게임 및 원작 관련 권리는 해당 권리자에게 있습니다.

> 게임 본편이 필요합니다. Steam에서 정품을 구매해 주세요.

## 원작 게임

Frontwing이 만든 비주얼 노벨 「코로나 블라썸」 시리즈의 두 번째 이야기입니다. 선택지 없이 이야기를 따라 읽는 키네틱 노벨입니다.

- Steam: https://store.steampowered.com/app/531730/
- 시리즈: Vol.1 Gift From the Galaxy / Vol.2 The Truth From Beyond / Vol.3 Journey to the Stars (이 패치는 Vol.2용)
- Vol.1 한국어 패치: https://github.com/mobicsoka4902/corona-blossom-1-ko
- Vol.3 한국어 패치: https://github.com/mobicsoka4902/corona-blossom-3-ko

## 번역 범위

- 본편 대사 전체 (16개 파일, 4,424줄)
- 글자로 된 UI: 메뉴바, 설정 도움말, 시스템 메시지
- 그림으로 된 UI: 타이틀 로고·부제("저 너머에서 온 진실"), 설정 7개 탭, 저장·불러오기, 대화상자, 대사 기록, EXTRA, INFORMATION, 언어 선택 화면 (1편 한국어 패치와 같은 그림)
- 설정 화면과 첫 실행 언어 선택 화면의 언어 이름표 "한국어"
- 한글 글꼴: 나눔고딕

한국어는 **네 번째 언어로 따로** 들어갑니다. 일본어·영어·중국어는 원본 그대로 쓸 수 있고,
본문과 보조 문장을 서로 다른 언어로 함께 띄우는 기능(예: 한국어 + 일본어)도 그대로 쓸 수 있습니다.

## 번역 방식

이 패치의 번역은 AI(Claude)로 만든 뒤, 전체를 한 번 더 다듬고 게임 화면에서 확인했습니다.
용어와 이름은 Vol.1·Vol.3 한국어 패치와 맞췄습니다.
어색하거나 틀린 문장이 있으면 Issues로 알려 주세요.

## 지원 환경

- Steam판 (Windows)
- 확인한 환경: Windows 11, Steam판
- 다른 판매처 판본(일본 패키지판 등)은 확인하지 않았습니다.

## 설치

1. [`patch/patch2.xp3`](patch/patch2.xp3)를 받습니다. (Releases에서도 받을 수 있습니다.)
2. 게임 폴더에 넣습니다.
   보통 `C:\Program Files (x86)\Steam\steamapps\common\Corona Blossom Vol. 2 The Truth From Beyond\`
   (`data.xp3`, `vol2.xp3`, `patch.xp3`가 있는 폴더)
   Steam 라이브러리에서 게임 우클릭 → 관리 → 로컬 파일 보기로도 열 수 있습니다.
   예전에 받은 다른 Vol.2 한국어 패치(`patch2.xp3`)가 있으면 이 파일로 덮어씁니다.
3. 게임을 켜고 언어를 **한국어**로 고릅니다.
   - SYSTEM → Display Settings → Language Display에서 UI / Main Text를 한국어로
   - 또는 창 위 메뉴바의 본문 언어 메뉴 → 한국어
4. 언어 설정은 게임을 **파일 메뉴 → 종료**로 끝낼 때 저장됩니다.

### 삭제

게임 폴더의 `patch2.xp3`만 지우면 원래대로 돌아갑니다.

## 알려진 문제·번역하지 않은 부분

- 타이틀 화면의 버튼(CONTINUE·START 등)과 일부 영어 머리글은 원래 모든 언어에서 영어라 그대로 둡니다.
- 이벤트 그림 속 글자는 일본어 원본 그대로입니다.

## 게임에서 확인한 화면

- 메뉴바 본문 언어 메뉴의 "한국어", 설정 화면 언어 표시(UI / Main Text 한국어), 메뉴바·도움말 창 한국어 문구
- 본편 대사·이름·대사 기록: 첫 파일 앞부분을 화면으로 확인, 나머지는 빌드 후 되읽기 검사(모든 파일, 대사 4,424줄)로 확인

## 폴더 구성

| 폴더 | 내용 |
|---|---|
| `patch/` | 완성 패치 파일 `patch2.xp3` |
| `translation/` | `src/b01_XX.tsv`: 줄번호·화자·일본어·영어, `ko/b01_XX.tsv`: 줄번호와 한국어, `polish/`: 다듬기에서 고친 줄, `ko_text.txt`·`ko_scene.txt`: 게임에 들어가는 한국어 대사 표, `ui/`: UI 문구, `glossary.json`: 이름·용어 |
| `images/` | 타이틀·EXTRA 등 한국어 그림(PNG), 언어 이름표·언어 선택 팝업 그림 |
| `tools/` | 패치를 만드는 파이썬 스크립트, 엔진에 끼워 넣는 `ko_core2.tjs`, 작업 메모(`BUILD_NOTES.md`) |

## 패치 파일 정보

- `patch2.xp3` — 26,592,784 bytes, MD5 `a4897293f4c3be851bfebec43c8fb377`

## 변경 기록

- v1.1.0 — 그림으로 된 UI(타이틀·설정·저장·EXTRA 등) 한국어화
- v1.0.1 — 오역 수정(전체 정독 결과 반영, 대사 2줄)
- v1.0.0 — 첫 공개판
