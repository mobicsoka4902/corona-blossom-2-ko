# Vol.2 한국어 패치 작업 메모

## 빌드
1. `python tools/apply_polish.py` — `translation/polish/*.tsv`(번호\t고친 문장)를 `translation/ko/`에 반영. `--check`는 검사만.
   검사: `%D$vlN;`·글꼴 마크업이 같은 순서로 남았는지, 괄호 모양, 가나·한자 섞임, 탭.
2. `python tools/make_ko_text.py` — `ko_text.txt`, `ko_scene.txt` 생성 (4424 4424).
3. `python -X utf8 tools/build_v2.py` → `patch/patch2.xp3`, `python -X utf8 tools/verify_v2.py`로 되읽기 검사.

빌드에 필요한데 저장소에 없는 것:
- `v1ref/`: Vol.1 한국어 패치 저장소(https://github.com/mobicsoka4902/corona-blossom-1-ko) 사본. 그쪽 `tools/scripts`, `tools/v11` 모듈과 나눔고딕 암호문(`patch/patch3.xp3`)을 씀.
- `keys/`: 게임 파일에서 뽑은 해시 표(donors.json, ui_keys2.json). 게임 원본에서 나온 것이라 넣지 않음.
- 게임 폴더(`CB2_GAME` 환경 변수, 기본은 Steam 기본 위치).

## 방식
- Vol.2 아카이브 순서 data, vol2, patch, steam. 원래 patch2.xp3가 없어서 한국어 패치 이름을 patch2.xp3로.
  (예전에 나온 Vol.2 한국어 패치도 patch2.xp3라 그대로 덮어씀.)
- 대사 원문은 patch.xp3와 vol2.xp3 두 판의 scn을 따로 풀어 4,424줄이 같은지 확인함.
- 대사는 전역 `convertSceneText(a)`로 변환됨. `ko_core2.tjs`(3편 `ko_core3.tjs`와 같음)가 원래 함수를 `incontextof`로 그대로 부른 뒤
  결과의 `language` 배열에 ko 칸을 덧붙임. `a`를 복사하거나 고쳐서 넘기면 backlog에서 "already invalidated" 오류가 남.
- 한국어는 `ko_scene.txt`(화자\t일본어\t영어\t한국어 이름\t본문\t본문(%D 뺀 것))에서 화자+일본어+영어로 찾음.
  같은 열쇠에 번역이 둘 이상이면 마지막 것이 쓰이므로 열쇠가 같은 줄은 번역을 하나로 맞춤(현재 충돌 0건).
- config.pimg·langselect.pimg와 multilang.tjs는 3편과 해시·내용이 같아서 3편 방식 그대로.
- 한국어 UI는 영어 UI 그림을 씀. 언어 이름표 "한국어"만 config/langselect pimg의 중국어 레이어를 바꾼 `*_kolabel.pimg`로.
- 1·2·3편은 암호 방식이 같아서 1편 패치의 NanumGothic.ttf 암호문을 그대로 씀.

## 용어
- 3편 패치와 맞춤: フラクタリウム 프랙타륨, フラクタシル 프랙타실, ユニたん 유니땅, あるねん 아르넹, 親方 사장님, 이름 뒤 "짱"은 뺌.
- 아르네가 나오는 일부 장면(b01_05, b01_08, b01_13)은 성적인 뉘앙스를 빼고 옮김.

## 게임 안 시험
- 엔진 로그: `%APPDATA%\frontwing\corona blossom vol.2\krkr.console.log` (UTF-16)
- exe에 인수를 붙여 실행하면 Steam 확인 창이 떠서 실행이 막힘.
- 강제 종료하면 언어 설정이 저장 안 됨. 파일 메뉴 → 종료로 끝낼 것.
- Ctrl로 안 읽은 대사를 넘기면 Steam 도전 과제가 풀림.

## v1.1.0: 그림 UI 한국어화 (2026-12-11)
- 한국어 UI는 영어 UI 대신 중국어 UI 줄을 복제(`LangSel("ko")`)하고, `GetUIFile`이 `*_ko.pimg`를 찾게 함 (1편 v1.1.0과 같은 방식, 이름표 훅도 1편 `ko_core.tjs` 것)
- 2편 pimg 중 1편과 해시·크기가 같은 것(config_cn·dialog_cn·file_edit_cn·backlog·langselect·config·config_jp 등)은 1편 한국어 패치의 `*_ko.pimg` 암호문을 그대로 씀
- 다른 것(title·extra)은 2편 원본의 중국어 레이어만 `images/`의 한국어 그림으로 바꿈(`ko_pimg()`, 원래 해시 그대로 새 TLG를 파일 끝에). 평문 첫 바이트는 특수 XOR로 깨지므로 'P'로 고쳐서 넣음
- 타이틀 로고는 1편 한국어 로고와 같은 그림, 부제는 `tools/v11/draw_title.py`(맑은 고딕 Bold 16, 원본 vol 배지 그대로)
- 키는 `keys/ui_keys2.json` (저장소에 안 올림)

