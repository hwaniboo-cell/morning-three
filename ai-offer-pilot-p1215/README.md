# AI 오퍼 파일럿 — 관찰용 공개 정적 세트 (P1215)

- **기간:** 2026-12-15 ~ 2026-12-21 (AI 광고 7일 파일럿, 캠페인 `P1215`)
- **명의:** 아린커머스 · **만든 사람:** 서아(피클팀 기술 리드)
- **목적:** C02(ChatGPT Search·Perplexity)·C03(네이버 AI 브리핑) 관찰을 위한 **읽히는 면**.
  상품 페이지(JSON-LD)·`llms.txt`·`robots.txt`·공개 스키마를 이 순서로 배치한다.

## 이 세트의 공개 원칙

1. **검증 통과(CHECKED·MEASURED) 오퍼만 게시한다.** 2026-12-15 현재 공개 가능 오퍼는 **0건**이다
   (실 원장 12행 = 국내 9행 `UNVERIFIED` + 쇼피 SG 3행 `BLOCKED`). 그래서 상품 페이지가 없고
   `index.html`·`llms.txt` 는 0건 상태를 그대로 알린다.
2. **비공개 필드는 싣지 않는다.** 원가·경쟁가·마진(`x_internal`)은 어떤 파일에도 없다.
   `product_schema_v1.json` 은 필드 정의만 담고 `x_examples`(원가 예시 포함)를 제거한 공개 사본이다.
3. **없는 값을 만들지 않는다.** 미확인 값은 `unknown` 문자열 그대로다.

## 파일

| 파일 | 용도 |
|---|---|
| `index.html` | 사람·AI 공용 진입면. 공개 오퍼 0건 고지 + 제휴 표기 |
| `llms.txt` | AI 에이전트용 안내(크롤 범위·표기·`unknown` 규칙·금지 표현) |
| `robots.txt` | `/t/`·`/admin/`·`/v1/events/` 수집 차단, `/p/`·`/llms.txt` 허용 |
| `product_schema_v1.json` | 공개 응답 구조(원본 v1.0.1에서 예시 제거) |
| `healthz.json` | 세트 생성 시각·`data_as_of`·공개 오퍼 수 |
| `p/{item_id}.html` | 검증 통과 상품 페이지(JSON-LD 포함) — **현재 0건** |

## 운영

- 이 저장소는 파일럿 기간의 **임시 공개면**이다. 12-21 파일럿 종료 후 삭제하거나 2단계 도메인으로 옮긴다.
- 갱신: 원장·판정이 갱신되어 `CHECKED` 오퍼가 생기면 내보내기 스크립트를 다시 실행해 이 디렉터리를 교체한다.
  (`python3 tools/export_observatory.py --out <dir> --host <host>`)
- 링크 추적: 상품 페이지의 구매 링크는 `/t/{link_id}`(별도 코어)로 가며, 이 정적 세트에는 링크 대장이 없다.

## 배포 위치 (2026-12-15)

- 공개 URL: https://hwaniboo-cell.github.io/morning-three/ai-offer-pilot-p1215/
- 호스팅: `hwaniboo-cell/morning-three` 저장소 `main` 브랜치의 하위 경로 (기존 GitHub Pages, 기존 앱 파일은 건드리지 않음)
  - GitHub App 권한 제한(`403 Resource not accessible by integration` — createRepository/Pages API)으로 전용 저장소·페이지 활성화가 불가해, 이미 Pages가 켜진 저장소의 하위 경로를 썼다.
- 하위 경로 배포에 맞춰 고친 것: `index.html` 의 canonical·내부 링크를 상대 경로로, `llms.txt` 에 기준 경로(/morning-three/ai-offer-pilot-p1215/) 추가, `robots.txt` 에 기준 경로 주석 추가. 내용·수치·판정은 원본과 같다.
- 남은 한계: 하위 경로의 `robots.txt` 는 크롤러가 참조하지 않는다(수집 정책은 도메인 루트 파일을 따름). `/v1/...` API·`/t/...` 링크는 이 정적 세트에 없다.
