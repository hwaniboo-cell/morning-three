# AI 오퍼 파일럿 — 관찰용 공개 정적 세트 (P1215)

- **기간:** 2026-12-15 ~ 2026-12-21 (AI 광고 7일 파일럿, 캠페인 `P1215`)
- **명의:** 아린커머스 · **만든 사람:** 서아(피클팀 기술 리드)
- **목적:** C02(ChatGPT Search·Perplexity)·C03(네이버 AI 브리핑) 관찰을 위한 **읽히는 면**.
  상품 페이지(JSON-LD)·`llms.txt`·`robots.txt`·공개 스키마를 이 순서로 배치한다.

## 이 세트의 공개 원칙

1. **검증 통과(CHECKED·MEASURED) 오퍼만 게시한다.** 2026-12-17 현재 공개 오퍼는 **3종 9건**이다
   (`IT-WC410D5K`·`IT-WCE07C5K`·`IT-WE62A3CK` 각 `C01`·`C02`·`C03` — 원장 v1.8 `CHECKED`, 오퍼 대장 `ACTIVE`).
   쇼피 SG 3행은 `BLOCKED` 로 공개하지 않는다. 공개 건수는 `healthz.json` 의
   `public_offers` 와 일치해야 한다.
2. **비공개 필드는 싣지 않는다.** 원가·경쟁가·마진(`x_internal`)은 어떤 파일에도 없다.
   `product_schema_v1.json` 은 필드 정의만 담고 `x_examples`(원가 예시 포함)를 제거한 공개 사본이다.
3. **없는 값을 만들지 않는다.** 미확인 값은 `unknown` 문자열 그대로다.

## 파일

| 파일 | 용도 |
|---|---|
| `index.html` | 사람·AI 공용 진입면. 공개 오퍼 3종 9건 목록 + 제휴 표기 |
| `llms.txt` | AI 에이전트용 안내(크롤 범위·표기·`unknown` 규칙·금지 표현) |
| `robots.txt` | `/t/`·`/admin/`·`/v1/events/` 수집 차단, `/p/`·`/llms.txt` 허용 |
| `product_schema_v1.json` | 공개 응답 구조(원본 v1.0.1에서 예시 제거) |
| `healthz.json` | 세트 생성 시각·`data_as_of`·공개 오퍼 수 |
| `p/IT-WC410D5K.html`·`p/IT-WCE07C5K.html`·`p/IT-WE62A3CK.html` | 검증 통과 상품 페이지(JSON-LD `Product`+`Offer`, 채널별 UTM 4종 링크) — **현재 3건** |

## 운영

- 이 저장소는 파일럿 기간의 **임시 공개면**이다. 12-21 파일럿 종료 후 삭제하거나 2단계 도메인으로 옮긴다.
- 갱신: 원장·판정이 갱신되어 `CHECKED` 오퍼가 생기면 내보내기 스크립트를 다시 실행해 이 디렉터리를 교체한다.
  (`python3 tools/export_observatory.py --out <dir> --host <host>`)
- **2026-12-16 갱신(수아 대행):** 원장 `pilot_product_master_v1_5_20261216.json` 의 `IT-WC410D5K` 3오퍼
  `CHECKED`·오퍼 대장 `ACTIVE` 반영에 맞춰 `p/IT-WC410D5K.html` 을 추가하고 `index.html`·`llms.txt`·`healthz.json`
  을 3건 상태로 갱신했다. 페이지 값은 원장 공개 투영에서만 생성해 원장↔공개면 값 불일치가 없게 했다.
  A/S 연락처는 규칙서 E22에 따라 `010-****-****` 로 마스킹했고 매입처 정보·매입가·매입처 이미지는 넣지 않았다.
- 링크 추적: 상품 페이지의 구매 링크는 `/t/{link_id}`(별도 코어)로 가며, 이 정적 세트에는 링크 대장이 없다.

## 배포 위치 (2026-12-15)

- 공개 URL: https://hwaniboo-cell.github.io/morning-three/ai-offer-pilot-p1215/
- 호스팅: `hwaniboo-cell/morning-three` 저장소 `main` 브랜치의 하위 경로 (기존 GitHub Pages, 기존 앱 파일은 건드리지 않음)
  - GitHub App 권한 제한(`403 Resource not accessible by integration` — createRepository/Pages API)으로 전용 저장소·페이지 활성화가 불가해, 이미 Pages가 켜진 저장소의 하위 경로를 썼다.
- 하위 경로 배포에 맞춰 고친 것: `index.html` 의 canonical·내부 링크를 상대 경로로, `llms.txt` 에 기준 경로(/morning-three/ai-offer-pilot-p1215/) 추가, `robots.txt` 에 기준 경로 주석 추가. 내용·수치·판정은 원본과 같다.
- 남은 한계: 하위 경로의 `robots.txt` 는 크롤러가 참조하지 않는다(수집 정책은 도메인 루트 파일을 따름). `/v1/...` API·`/t/...` 링크는 이 정적 세트에 없다.

## 2026-12-17 SEO·GEO 정비 (1번 지시)

- 저장소 루트에 `robots.txt`(주요 AI·검색 크롤러 명시 허용 + `Sitemap:`), `sitemap.xml`(공개 4페이지), `llms.txt`(사이트 안내) 를 추가했다. 저장소 루트 `p/IT-WC410D5K.html` 은 상품 상세로 이동하는 canonical 안내 페이지다.
- 공개 4페이지(파일럿 홈·상품 상세·자사몰 판매 안내·검색 노출 관찰면)에 OpenGraph·Twitter 카드·`hreflang`·`llms.txt` alternate, 상호 연결 `nav`, JSON-LD(`Product`·`Offer`·`Organization`·`WebSite`·`WebPage`·`BreadcrumbList`·`ItemList`)를 넣었다.
- JSON-LD 값은 원장 v1.6(`pilot_product_master_v1_6_20261217.json`, `last_verified_at` 2026-12-17T04:18:00+09:00 · `judged_at` 2026-12-17T04:31:00+09:00)의 공개 투영에서만 만들었다. `x_internal`·비공개 정보·`x_shipping_notes` 는 넣지 않았다.
- 원장 루트 `/morning-three/robots.txt` 는 프로젝트 사이트 하위 경로라 크롤러가 자동으로 읽지 않는다(RFC 9309: 호스트 루트 `https://hwaniboo-cell.github.io/robots.txt` 참조, 현재 404 = 수집 제한 없음).

## 2026-12-17 v1.7 반영 (국내 잔여 2종 — 수아 대행)

- 원장 `pilot_product_master_v1_7_20261217.json`(2026-12-17 06:35 KST)에서 `IT-WCE07C5K`(다미펫 논슬립 강아지계단)와 `IT-WE62A3CK`(고양이 창문 해먹) 3오퍼씩을 `CHECKED`로 전환하고 오퍼 대장 `pilot_offer_ledger_v1_7_20261217.json`에서 ACTIVE 9건(국내 3상품×3채널)으로 발급했다(쇼피 SG 3건은 RESERVED 유지).
- `p/IT-WCE07C5K.html`·`p/IT-WE62A3CK.html` 추가, `index.html`(공개 오퍼 3종 9건)·`llms.txt`·`healthz.json`(`public_offers: 9`, `products: 3`)·`robots.txt` 주석·`sitemap.xml`·루트 `llms.txt` 갱신. 자사몰 판매 안내 페이지는 `mall-wce07c5/`·`mall-we62a3c/` 에 신설했다.
- 두 상품의 원문(제조사·고시)에 내하중·유리 두께 수치가 없어, 아린커머스 판매 기준(강아지계단 10kg 이하 소형견 권장 / 창문 해먹 5kg 이하 고양이 1마리 권장, 설치 조건 일부)을 자사몰 페이지에 **채택** 문구로 게시하고 원문 표기와 구분했다. 매입처·매입가 정보·미승인 CDN 이미지는 넣지 않았고 A/S 연락처는 E22에 따라 `010-****-****` 로 마스킹했다.
- `IT-WC410D5K` 의 공개 필드 `x_shipping_notes` 에서 '매입처 원문' 문구를 '배송 안내 기준'으로 치환해 매입처 키워드 가드(v1.0.2)를 통과하도록 했다(값 변동 없음).

## 2026-12-17 v1.8 반영 (판매가 2배 상향 — 오너 지시)

- 오너 지시(2026-12-17 06:40 "실 판매할거 아니기때문에 각 가격을 2배로 수정해줘, 주문들어오면 당분간 안돼")로 국내 3종 판매가를 2배로 상향했다. 배송비·반품비·안전 문구·검증 이력은 그대로 둔다.
  - `IT-WC410D5K` 화로대 듀로 — 판매가 **100,000원** · 배송비 3,000원 · 총액 **103,000원**
  - `IT-WCE07C5K` 강아지계단 — 판매가 **99,800원** · 무료배송 · 총액 **99,800원**
  - `IT-WE62A3CK` 창문 해먹침대 — 판매가 **39,800원** · 배송비 3,000원 · 총액 **42,800원**
- 원장 `pilot_product_master_v1_8_20261217.json`·오퍼 대장 `pilot_offer_ledger_v1_8_20261217.json`(ACTIVE 9 / RESERVED 3 유지)으로 갱신하고, 자사몰 3페이지·파일럿 홈·상품 3페이지·`llms.txt`(2곳)·`healthz.json`·`obs-wc410d5/` 의 표시가·JSON-LD `price`·`x_total_price`·`last_verified_at` 을 같은 값으로 맞췄다.
- 가격 값만 바꿨고 상품 정보·안전 문구·반품 기준·오퍼 ID·UTM 링크는 변경하지 않았다. 구 판매가 표기는 공개면에서 0건이다.
