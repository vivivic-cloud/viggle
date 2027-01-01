# 바이글(VIGGLE) — 작업 기준

바이글은 프로그램을 열고 화면의 위치를 지정해 작업을 지시하는 작업대다. 깃허브 페이지와 파이어베이스에서 동작하며 폰에서 사용한다.

주소: https://vivivic-cloud.github.io/viggle/

## 지시 확인과 답변

```bash
python3 tools/지시읽기.py                         # 처리되지 않은 지시
VG_EVERY=30 python3 -u tools/지시감시.py          # 작업 중 새 지시 확인(요청이 있을 때만)
VG_WHO=에이엠티 python3 tools/답하기.py "box:amt" "처리 내용"
```

- 장부와 지시는 사용자가 처리를 요청할 때 확인한다. 자동으로 실행되는 확인 작업을 만들지 않는다.
- 작업이 끝나면 지시가 있던 위치에 답을 등록한다.
- `VG_WHO`를 지정하거나 글 첫머리에 `[에이엠티 작업자]`라고 적으면 `클로드·에이엠티`로 기록된다. 지정하지 않으면 `클로드`로 기록된다.
- 답 하나는 가장 오래된 미처리 지시 하나를 완료로 표시한다. 여러 건을 한 번에 답하면 `--모두`를 붙인다.
- `tools/남은것.py`는 답의 유무만 센다. 여러 건 중 일부만 처리하고 답하면 나머지가 집계되지 않으므로 작업자의 진행 상태도 함께 확인한다.

## 프로그램

모두 `vivivic-cloud` 조직의 깃허브 저장소에 있고 깃허브 페이지로 제공된다.

| 박스 | 저장소 | 무엇 |
|---|---|---|
| `box:johon` | `vivivic-apps/조혼가구` | 가구 유통사가 발주를 넣는다 |
| `box:amt` | `vivivic-apps/에이엠티` | 제조사가 그 발주를 받아 재단·엣지·보링·NC 로 나눈다 |
| `box:docs` | `vivivic-docs` | 구글드라이브 서류를 판정해 팀이 같이 본다 |
| `box:workorder` | `vivivic-apps/작업지시서` | A4 여러 장 캔버스, 인쇄로 PDF |
| `box:viggle` | `viggle` (이 저장소) | 작업대 자신 |
| `box:howser` | `vivivic-apps/하우저연동` | 하우저(howser.co.kr) 위에 덧씌우는 크롬 확장 「하우저 보기」. 크롬 컴퓨터 전용 — 「프로그램열기」는 설치 안내를 연다 |
| `box:workstatus` | `vivivic-apps/작업현황` | 작업자 방의 진행 상황과 확인이 필요한 항목을 한 화면에 모은 대시보드. 자료(`data.json`)는 예약 작업 「작업현황 갱신」이 30분마다 다시 쓴다 — 기준 문서 `vivivic-apps/작업현황/CLAUDE.md` |
| `box:baljuyeok` | `vivivic-apps/발주역입력/재단.html` | 에이엠티 재단 세부내역(월별) · 보드매입현황 — 두 쪽은 화면 위 탭으로 오간다. **기준 문서 — 그 폴더 `CLAUDE.md`** |
| `box:clarify` | `vivivic-apps/벤더피아상품정리/제품명료화.html` | 벤더피아 상품정보·단품정보 엑셀을 담아 단품 기준으로 분류하고 규칙을 저장한다. **기준 문서 — 그 폴더 `CLAUDE.md` 맨 끝** |

`vivivic-apps/shared/viggle.js` 는 프로그램 화면에 얹는 **손잡이**다.
`?viggle=1`일 때만 켜지고, 0.5초 길게 누르면 그 위치를 지정해 지시를 보낸다.
여러 프로그램이 함께 쓰므로 수정할 때 영향 범위를 확인한다.

## 작업 기준

- 「코드수정시 요청내용외 절대 수정금지」 — 요청받은 범위만 수정한다. 요청하지 않은 보안·차단 기능이나 쓰기 기능을 추가하지 않는다.
- 전담 작업자가 있는 프로그램의 코드는 관리자가 수정하지 않는다.
- 수정하면 커밋·푸시하고 깃허브 페이지에 반영된 뒤 실제 화면에서 확인한다. 측정하거나 확인한 결과로 보고한다. 되지 않은 것은 되지 않았다고 보고한다.
- 조혼가구·에이엠티·서류관리는 실제 업무 데이터를 사용한다. 파이어베이스의 발주·재단계획을 지시 없이 변경하지 않는다.
- 배송관리의 위치 지정 차단 기능을 다시 넣지 않는다.
- 작업이 끝나면 해당 프로그램 폴더의 `CLAUDE.md`에 변경 내용, 현재 구조, 주의 사항을 적어 함께 올린다. 새 작업자에게 넘기는 지시에도 이 기준을 포함한다.

### 자료와 보안

- 금액 항목(FOB·단가·원가)은 승인된 아이디만 볼 수 있다. 승인된 아이디가 정해지기 전에는 모두 가린다.
- 벤더피아에서는 조회만 한다. 저장·등록·삭제하지 않는다.
- `입고확인`은 책임 기록이다. 덮어쓰거나 지우지 않고, 수정 기능도 만들지 않는다.
- 납품내역 작업은 지정된 구글드라이브 담당 폴더 안에서만 한다.
- 담당자 이름 칸은 제거하고 전화번호·주소는 가린다. 원본 xlsx·PDF는 저장소에 올리지 않는다.
- 업무 자료(`원장.json`·`confirmed_orders.json`·`*.xlsx`·`*.pdf`)와 비밀번호·인증키를 커밋하지 않는다. 인증키는 환경 설정에만 둔다. 채팅에 붙여넣도록 요청하지 않는다.
- 업무 기록은 칸을 추가할 수 있지만 기존 칸의 뜻을 바꾸지 않는다.
- 파이어베이스 `vp_*` 문서는 지정된 관리자 계정만 읽고 쓴다. 그 밖의 문서는 익명 로그인으로도 읽고 쓸 수 있다. 새 칸 이름은 `vp_`로 시작하지 않는다.

### 벤더피아 확장

- 화면 문구는 깃허브에서 바로 반영된다. 확장 파일을 다시 설치하는 변경은 꼭 필요할 때만 한다.
- `login.js`의 `VP_화면글판`과 `manifest.json`의 판 번호를 함께 올린다.

### 화면

- 폰(375px)을 기준으로 하고 넓은 화면(1280px)과 마우스 조작도 확인한다.
- 같은 내용이 두 번 나오면 뒤의 것을 지운다. 위에서 고른 값을 아래에 다시 늘어놓지 않는다.
- 단추 이름·칸 이름·선택 값만 남긴다. 안내 문장·도움말·이유 설명은 넣지 않는다.
- 실수를 막는 경고는 한두 낱말로 줄이되 경고와 재확인의 뜻을 유지한다. 예: 「일반적인 발주패턴이 아닙니다. 정말로 추가하시나요?」는 「드문 발주 · 추가?」로 줄인다. 「AMT 발주에 추가」처럼 드물다는 뜻과 재확인을 없애면 안 된다.
- 문구를 줄여도 누르는 영역은 44px 이상을 유지한다.

## 자료 위치

파이어베이스 `vivivic-4b7ef` · `artifacts/vivivic-4b7ef/public/data/`

| 칸 | 무엇 |
|---|---|
| `wt_boxes/{id}` | 박스 하나 |
| `wt_chat/{박스id}` | 업무 대화 |
| `wt_dev/{자리}` | 작업 지시 |
| `confirmed_orders` | 확정된 발주 (조혼가구 → 에이엠티) |
| `cutting_plans` | 재단 도면 |

익명 로그인으로 접속한다.

## 주의 사항

- 외부 프로그램을 iframe 안에 넣으면 로그인이 차단된다. 새 창으로 연다.
- 짧은 class 이름은 겹칠 수 있다. `.top`이 겹쳐 타일 높이가 모두 잘못된 사례가 있다.
- 발주확정목록에 없는 발주는 다음 단계에 영향을 주지 않아야 한다.

## 새 프로그램을 추가할 때

1. **박스** — `wt_boxes`에 `kind: program` 하나와 그 아래 네 칸(`프로그램열기` · `바로가기`(plain) · `코드` · `개발자료`)을 만든다. 이름은 요청받은 이름 그대로 쓴다.
2. **위치 지정 손잡이** — 프로그램 화면에 다음 한 줄을 넣는다.
   `<script src="https://vivivic-cloud.github.io/vivivic-apps/shared/viggle.js"></script>`
   (같은 저장소 안이면 `../shared/viggle.js`.) `?viggle=1`이 있을 때만 켜진다. 작업대가 열 때 `box=<프로그램 박스 id>`를 붙이므로 지시는 해당 박스에 쌓인다.
3. **전담 작업자** — 프로그램마다 하나. `create_session`으로 만든다.
   `tags: ["config:auto-create-pr:off", "lane:box:<박스id>", "작업자"]`, 환경은 `env_019ykFbFRXU2HmffPCuqddpG`(이 환경에는 `/home/user/viggle`이 있어 `tools/답하기.py`를 쓸 수 있다).

박스가 있는 화면에는 「박스추가」를 둔다.
- 기준 구현은 작업대 `index.html`의 `새 박스`(FAB `id="fab"` · `newboxbtn` · 길게 눌러 `여기에 새 박스`)와 서류관리 v0.29.0 이후 판이다.
- 업무가 연결된 박스는 삭제하거나 옮길 수 없게 한다. 사용자가 만든 박스만 삭제·이동할 수 있다.
- 사용자가 만든 박스는 파이어스토어에 저장해 여러 기기에서 같게 보이게 한다. 프로그램마다 별도 칸을 만들고 `wt_boxes`·`wt_dev`·`confirmed_orders`·`cutting_plans`에는 쓰지 않는다.

## 작업자 명단

| 박스 | 작업자 세션 |
|---|---|
| `box:amt` 에이엠티 | `session_01PvHiSq9H3x7mYGaK7W2obd` |
| `box:johon` 조혼가구 | `session_01SEB6MGEqyJZ3pSCHu2f1gk` |
| `box:workorder` 작업지시서 | `session_01NBv6biU2CcE4YSFiR5qmws` |
| `box:docs` 서류관리 | `session_01KLMLRZ9gbKxmEEj6ruBj5j` |
| `box:panel` 판재도면기 | `session_01QwAAQZiDdeK9FnFeM5c4sC` |
| `box:cabinet-studio` | `session_01EKNRGFHGrx8LhDAjWNMSSY` |
| `box:cartoon` | `session_015Rp7RfecbAP5SxPoqDzzY8` |
| `box:boring` 보링변환 | `session_018ncbanhocH9LF9Efa6UWcE` |
| `box:vendorpia` 벤더피아상품정리 | `session_01LiPrHwXnRSHXeXEVWRRvj4` |
| `box:layout` 기계배치도 | `session_01Cs5yXeqDeWvfXRrKb7MBr8` |
| `box:clarify` 제품명료화 | `session_019t25JnUq8CyrFqLQt89Hu7` |
| `box:worktable` 작업대 · `화면` | 관리자가 직접 담당 |

- 프로그램 박스가 아닌 일반 박스의 지시도 `box:<id>`로 쌓인다.
- 작업자가 없는 박스에는 미리 작업자를 만들지 않는다. 첫 지시가 오면 작업자를 만든 뒤 전달하고 위 표에 추가한다.

## 지시의 적용 범위

지시를 받으면 적용 범위를 먼저 구분한다.
- 한 프로그램에만 해당하면 그 프로그램의 작업자에게 전달한다.
- 「모든」·「어디서나」·「전부」처럼 범위가 넓거나, 화면 모양·조작법·손잡이·박스처럼 여러 프로그램에 공통인 것이면 모든 작업자에게 전달한다.
- 공통으로 적용할 때는 기준 구현을 하나 정하고 그대로 따르게 한다. 해당 기능이 없는 프로그램에는 새로 만들지 않는다.

## 프로그램 박스 등록 방법

박스는 코드가 아니라 파이어스토어 `wt_boxes`에 있다. 등록하면 작업대에 실시간으로 표시되며 `index.html`은 수정하지 않는다.

1. `python3 tools/관리자/박스세우기.py <id> "<이름>" <아이콘>` — 프로그램 박스(부모)를 만든다.
2. 아래 네 칸은 벤더피아연동(`vl-*`)과 같은 칸으로 POST한다
   (`name·kind:"box"·icon·tone:"white"·link·parent·plain·todo·used·created·touched`).
   주소의 한글은 `urllib.parse.quote`로 변환한다.

주의:
- 아이콘 이름은 `shared/lucide.min.js`에 있어야 한다. 없으면 빈 칸으로 보인다. PascalCase로 검색해 확인한다.
- `plain: true`이면 위치 지정 손잡이가 꺼진다. 「바로가기」만 `true`로 한다.
- 홈 첫 화면에는 많이 쓴 박스만 보인다. 새 박스는 「모든 박스」 맨 끝(「새 박스」 앞)에 있다.
- 안쪽 칸은 사용량순이므로 처음에는 「코드」가 앞에 올 수 있다.
- 등록 후 「프로그램열기」가 `?viggle=1&box=<id>`로 열리는지 실제 화면에서 확인한다.

### 영림원외주입력 (10-30)

`youngrim` 「영림원외주입력」(`kind: program`, 아이콘 `file-input`)

| id | 이름 | 아이콘 | link | plain |
|---|---|---|---|---|
| `yr-open` | 프로그램열기 | `monitor-play` | 앱 주소(`…/영림원외주입력/영림원외주입력.html`) | false |
| `yr-link` | 바로가기 | `external-link` | 같은 앱 주소 | **true** |
| `yr-code` | 코드 | `file-code-2` | `github.com/vivivic-cloud/vivivic-apps/tree/main/영림원외주입력` | false |
| `yr-docs` | 개발자료 | `folder` | 빈칸 | false |

입력폼에는 손잡이(`viggle.js`)가 없다. 전담 작업자는 없다.

### 공유판 sil — 납품내역 (10-31)

공유판 주소는 `?판=공유&누구=sil`이고 `wt_boxes_공유`를 사용한다. `박스세우기.py`는 `wt_boxes`에만 쓰므로 공유판에는 사용할 수 없다.

| id | 이름 | 아이콘 | link | plain |
|---|---|---|---|---|
| `sh-delivery` | 납품내역 (program) | `truck` | 빈칸 | false |
| `sh-delivery-open` | 프로그램열기 | `monitor-play` | `…/납품내역/납품내역.html` | false |
| `sh-delivery-link` | 바로가기 | `external-link` | 같은 주소 | **true** |
| `sh-delivery-code` | 코드 | `file-code-2` | `github.com/…/vivivic-apps/tree/main/납품내역` | false |
| `sh-delivery-docs` | 개발자료 | `folder` | 빈칸 | false |

- 공유판 박스 id는 `sh-<영문>` 형식이다. 지시는 `box:sh-delivery`에 쌓이며 기본 판의 `box:delivery`와 다르다.
- 납품내역에는 손잡이가 있다. 전담 작업자는 없다.
- 공유판의 이전 박스(`sh-amt`·`sh-johon` 등)는 모두 `plain: true`라 위치 지정이 되지 않는다. `sh-return`·`vendorlink`를 기준으로 만든다.

### 하우저 (11-15)

`howser` 「하우저」(`kind: program`, 아이콘 `warehouse`)

| id | 이름 | 아이콘 | link | plain |
|---|---|---|---|---|
| `hw-open` | 프로그램열기 | `monitor-play` | `…/vivivic-apps/하우저연동/` (설치 안내) | false |
| `hw-link` | 바로가기 | `external-link` | 같은 주소 | **true** |
| `hw-code` | 코드 | `file-code-2` | `github.com/vivivic-cloud/vivivic-apps/tree/main/하우저연동` | false |
| `hw-docs` | 개발자료 | `folder` | `…/blob/main/하우저연동/CLAUDE.md` | false |

하우저 확장은 크롬 컴퓨터에서만 동작한다. 「프로그램열기」는 설치 안내(`index.html`)를 연다. 설치 안내에는 손잡이가 없다. 전담 작업자는 없다.

### 작업현황 (11-15)

`workstatus` 「작업현황」(`kind: program`, 아이콘 `layout-dashboard`)

| id | 이름 | 아이콘 | link | plain |
|---|---|---|---|---|
| `ws-open` | 프로그램열기 | `monitor-play` | `…/vivivic-apps/작업현황/` | false |
| `ws-link` | 바로가기 | `external-link` | 같은 주소 | **true** |
| `ws-code` | 코드 | `file-code-2` | `github.com/vivivic-cloud/vivivic-apps/tree/main/작업현황` | false |
| `ws-docs` | 개발자료 | `folder` | `…/blob/main/작업현황/CLAUDE.md` | false |

손잡이와 전담 작업자는 없다.

### 발주역입력 (11-16)

`baljuyeok` 「발주역입력」(`kind: program`, 아이콘 `clipboard-pen`)

| id | 이름 | 아이콘 | link | plain |
|---|---|---|---|---|
| `by-open` | 프로그램열기 | `monitor-play` | `…/vivivic-apps/발주역입력/재단.html` | false |
| `by-link` | 바로가기 | `external-link` | 같은 주소 | **true** |
| `by-code` | 코드 | `file-code-2` | `github.com/vivivic-cloud/vivivic-apps/tree/main/발주역입력` | false |
| `by-docs` | 개발자료 | `folder` | `…/blob/main/발주역입력/CLAUDE.md` | false |

박스는 하나이며 보드매입현황은 재단 화면 위 탭으로 연다. 두 화면에 손잡이가 있다. 전담 작업자는 없다.
