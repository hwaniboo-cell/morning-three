#!/usr/bin/env python3
"""「아침 세 문항」 PWA 빌드 — 콘텐츠 + 템플릿 → index.html / manifest.json / sw.js / icons.
외부 의존 없음. 데이터 분포는 고정 시드로 생성해 합계 100을 보장한다(전부 샘플)."""
import json, os, random

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- content
# (제목, 요약 3줄, 왜 중요한가, 출처 2, 질문, 선택지, 선택지 기준비중)
DAYS = [
 ("2026-12-06", "12월 6일 일요일", [
  ("겨울 전기요금, 이번 달 고지서가 무거운 이유",
   ["난방을 켜는 시간이 늘면서 겨울철 전기 사용량은 1년 중 가장 높은 구간에 들어섭니다.",
    "주택용 전기는 많이 쓸수록 단가가 올라가는 구조라, 조금만 더 써도 고지서 금액이 크게 뛸 수 있습니다.",
    "한전과 정부는 절전 안내와 함께 취약계층 지원 방안을 매년 겨울에 내놓고 있습니다."],
   "우리 집 고지서를 줄이는 일은 결국 '무엇을, 언제 줄일까'를 정하는 일입니다.",
   ["한국전력 전기요금 안내", "산업통상자원부 보도자료"],
   "이번 겨울, 우리 집 난방·전기 사용을 줄이기 위해 가장 먼저 할 일은?",
   ["안 쓰는 방 전등·대기전력 끄기", "난방 온도 1~2도 낮추고 옷 입기", "전기요금제 바꿔보기", "딱히 줄일 생각 없다"],
   [28, 34, 22, 16]),
  ("연말정산 미리보기, 지금 확인하면 달라지는 것",
   ["국세청 홈택스는 연말정산 간소화 서비스로 의료비·교육비·보험료 자료를 한 번에 내려받게 합니다.",
    "미리보기로 예상 세액을 확인하면 남은 달에 무엇을 더 챙겨야 하는지 정할 수 있습니다.",
    "회사에 내는 서류와 시기는 회사마다 달라, 인사 담당 공지를 함께 봐야 합니다."],
   "12월에 확인한 서류 한 장이 2월의 환급액을 바꿉니다.",
   ["국세청 홈택스 안내", "국세청 연말정산 안내"],
   "연말정산 준비, 지금 어디까지 하셨나요?",
   ["간소화 자료까지 확인했다", "대략 알고만 있다", "올해는 아직 아무것도 안 했다", "해당 없다(소득 없음 등)"],
   [24, 30, 34, 12]),
  ("이번 주 한파, 아침에 특히 조심해야 하는 이유",
   ["기상청은 이번 주 초반 기온이 크게 떨어지고 바람이 강해질 수 있다고 예보했습니다.",
    "기온이 급격히 떨어지면 혈관이 수축해 혈압이 오르고, 이른 아침 야외 활동이 부담이 됩니다.",
    "질병관리청은 한파 특보 때 외출 줄이기와 보온, 만성질환자 약 복용을 권고합니다."],
   "같은 추위라도 새벽과 아침이 몸에는 더 무겁습니다.",
   ["기상청 예보", "질병관리청 국가건강정보포털"],
   "한파가 올 때 당신의 아침은?",
   ["해 뜨고 나서 움직인다", "평소처럼 아침 운동 나간다", "실내에서만 지낸다", "출근·집안일로 어쩔 수 없이 나간다"],
   [34, 18, 26, 22]),
 ]),
 ("2026-12-05", "12월 5일 토요일", [
  ("국민연금·퇴직연금, 12월에 챙겨 볼 것",
   ["국민연금은 가입 기간과 납부 예외 여부가 나중에 받는 금액을 좌우합니다.",
    "퇴직연금은 운용 상품과 수수료를 1년에 한 번은 확인하도록 권고됩니다.",
    "연말에는 회사와 개인 모두 납입 한도와 세액공제 여부를 정리하는 시기입니다."],
   "노후 준비는 한 번의 결정보다 매년의 점검이 만듭니다.",
   ["국민연금공단 안내", "금융감독원 퇴직연금 안내"],
   "노후 준비, 지금 가장 신경 쓰는 것은?",
   ["생활비가 얼마나 필요할지", "건강과 의료비", "자녀에게 부담 주지 않기", "아직 생각해 본 적 없다"],
   [30, 32, 22, 16]),
  ("버스·지하철 요금, 오르면 무엇이 바뀌나",
   ["지자체는 대중교통 적자와 인건비·연료비 부담을 이유로 요금 조정을 검토합니다.",
    "요금 인상은 환승 할인, 청소년·경로 할인 같은 제도와 함께 결정되는 경우가 많습니다.",
    "요금이 오르면 승객은 이동 수단을 바꾸거나 횟수를 줄이는 식으로 반응합니다."],
   "한 번 오른 요금은 내려오기 어렵습니다.",
   ["국토교통부 대중교통 안내", "각 지자체 대중교통 정책 발표"],
   "대중교통 요금이 오른다면 당신은?",
   ["그래도 계속 탄다", "가까운 거리는 걷는다", "자가용·자전거로 바꾼다", "이동 자체를 줄인다"],
   [40, 26, 20, 14]),
  ("스마트폰에 붙은 AI, 쓸까 말까",
   ["휴대폰 제조사들이 통화 요약, 사진 편집, 번역 같은 기능을 기본 탑재로 늘리고 있습니다.",
    "일부 기능은 기기 안에서 처리되고, 일부는 서버로 보내 처리해 개인정보 설정을 확인해야 합니다.",
    "익숙해지면 편하지만, 어디까지 맡길지는 사용자가 정하는 문제입니다."],
   "편리함과 내 정보가 오가는 길은 함께 봐야 합니다.",
   ["각 제조사 기능 안내", "개인정보보호위원회 안내"],
   "스마트폰 AI 기능, 당신은?",
   ["자주 쓴다", "써 봤지만 잘 안 쓴다", "기능이 있는지도 모른다", "개인정보가 걱정돼 안 쓴다"],
   [22, 30, 26, 22]),
 ]),
 ("2026-12-04", "12월 4일 금요일", [
  ("전세 계약 전, 서류 한 장이 지켜 주는 것",
   ["전세사기는 보증금을 돌려받지 못하는 피해로 이어져, 계약 전 권리관계 확인이 가장 중요합니다.",
    "등기부등본과 국세·지방세 완납 증명, 보증보험 가입 가능 여부를 함께 확인하도록 권고됩니다.",
    "정부와 지자체는 피해자 지원 창구를 운영하고 있습니다."],
   "계약서에 도장을 찍기 전 확인이 가장 싸게 드는 보험입니다.",
   ["국토교통부 전세사기 예방 안내", "대법원 인터넷등기소 안내"],
   "집을 구할 때 가장 먼저 확인하는 것은?",
   ["등기부등본", "집주인·중개인 신뢰", "보증보험 가입 가능 여부", "주변 시세"],
   [36, 22, 26, 16]),
  ("반려동물과 사는 집, 달라지는 것들",
   ["반려동물 양육 가구가 늘면서 동물등록, 목줄·입마개, 배설물 처리 같은 기본 수칙이 강조됩니다.",
    "아파트 등 공동주택에서는 관리 규약에 따라 반려동물 관련 조항이 다를 수 있습니다.",
    "동물병원 진료비와 보험은 지역·병원마다 차이가 커 비교가 필요합니다."],
   "이웃과 함께 사는 문제라, 규칙을 알수록 분쟁이 줄어듭니다.",
   ["농림축산식품부 동물복지 안내", "각 지자체 동물등록 안내"],
   "반려동물, 당신의 생각은?",
   ["지금 함께 산다", "언젠가 키우고 싶다", "좋아하지만 키울 형편은 아니다", "키우지 않는 편이 좋다"],
   [26, 22, 32, 20]),
  ("겨울 운동, 준비 운동이 더 중요한 이유",
   ["추운 날씨에는 근육과 관절이 굳어 있어 준비 운동 없이 바로 뛰면 부상 위험이 커집니다.",
    "실내 운동으로 바꾸거나 시간을 줄이되, 매일 조금씩 하는 편이 오래 간다는 안내가 많습니다.",
    "만성질환이 있다면 운동 전후 혈압과 컨디션을 확인하는 것이 좋습니다."],
   "1월의 결심은 12월의 준비에서 갈립니다.",
   ["질병관리청 신체활동 안내", "국민건강보험 건강정보"],
   "겨울철 당신의 운동은?",
   ["실내에서 규칙적으로 한다", "날 좋을 때만 밖에서 한다", "겨울엔 거의 안 한다", "일하면서 움직이는 것으로 충분하다"],
   [28, 24, 30, 18]),
 ]),
 ("2026-12-03", "12월 3일 목요일", [
  ("커피 한 잔의 가격, 어디까지 오를까",
   ["원두·우유·임대료·인건비가 함께 오르면 카페 가격은 단계적으로 조정됩니다.",
    "소비자는 가격보다 양과 혜택을 비교하며, 텀블러 할인이나 구독형 할인을 찾는 경우가 늘었습니다.",
    "가격 표시와 원산지 표시는 매장마다 확인할 수 있습니다."],
   "매일 마시는 한 잔은 가계부에서 가장 자주 보는 숫자입니다.",
   ["한국소비자원 가격 정보", "각 브랜드 가격 안내"],
   "커피값이 오르면 당신은?",
   ["그대로 마신다", "집에서 내려 마신다", "값싼 곳으로 바꾼다", "횟수를 줄인다"],
   [30, 26, 20, 24]),
  ("동네 도서관이 조용히 늘리는 것",
   ["공공도서관은 책 대출 외에 강좌, 열람실, 디지털 자료, 어린이 프로그램을 함께 운영합니다.",
    "지자체 예산에 따라 운영 시간과 프로그램이 크게 달라, 가까운 도서관 안내를 확인하는 것이 빠릅니다.",
    "겨울에는 난방이 되는 무료 공간으로도 쓰입니다."],
   "가까운 곳에 이미 있는 자원을 모르고 지나치기 쉽습니다.",
   ["문화체육관광부 도서관 정책", "각 지자체 도서관 안내"],
   "도서관, 최근에 가 보셨나요?",
   ["한 달에 한 번 이상 간다", "가끔 간다", "몇 년째 안 갔다", "근처에 있는지도 모른다"],
   [22, 26, 32, 20]),
  ("잠이 부족하면 다음 날 달라지는 것",
   ["수면이 부족하면 집중력과 판단이 흐려지고, 식욕 조절도 어려워질 수 있습니다.",
    "전문가들은 일정한 시간에 자고 일어나기, 잠들기 전 화면 줄이기를 먼저 권합니다.",
    "코골이·불면이 오래 이어지면 진료를 받아 보는 것이 좋습니다."],
   "잠은 남는 시간이 아니라 몸이 회복하는 시간입니다.",
   ["질병관리청 수면 건강 정보", "국민건강보험 건강정보"],
   "요즘 당신의 잠은?",
   ["잘 자는 편이다", "자다 자주 깬다", "잠들기가 어렵다", "자고 나도 피곤하다"],
   [30, 22, 20, 28]),
 ]),
 ("2026-12-02", "12월 2일 수요일", [
  ("전기차 보조금, 내년 조건이 달라진다면",
   ["정부와 지자체는 매년 전기차 보조금 규모와 조건을 다시 정합니다.",
    "차량 가격, 주행거리, 충전 방식, 지역에 따라 지원 금액이 달라질 수 있습니다.",
    "보조금을 받은 차는 일정 기간 의무 운행 조건이 붙는 경우가 있습니다."],
   "차를 바꿀 시점을 정하는 데 조건 한 줄이 큰 차이를 만듭니다.",
   ["환경부 무공해차 통합누리집", "각 지자체 보조금 공고"],
   "전기차, 당신의 다음 차로?",
   ["이미 전기차를 탄다", "다음 차는 전기차로 바꿀 생각", "하이브리드가 현실적", "당분간 휘발유·경유차"],
   [12, 26, 34, 28]),
  ("12월 교육비, 학원 말고도 새는 곳",
   ["학원비 외에 교재비, 체험학습, 방과후 프로그램, 시험 응시료가 12월에 몰리는 경우가 많습니다.",
    "교육비는 세액공제 대상 여부가 항목마다 달라, 홈택스 자료로 한 번에 확인할 수 있습니다.",
    "가계부를 쓰는 가정은 연말에 항목별로 정리해 두면 다음 해 계획이 쉬워집니다."],
   "한 해를 마무리할 때 새는 돈이 가장 잘 보입니다.",
   ["국세청 교육비 세액공제 안내", "교육부 학부모 지원 안내"],
   "교육비, 가장 부담이 큰 항목은?",
   ["학원·과외비", "교재·준비물", "체험·캠프", "해당 없다"],
   [34, 24, 18, 24]),
  ("장보기, 온라인과 매장 사이에서",
   ["온라인 신선식품 배송이 늘면서 매장은 가까운 거리와 직접 고르는 장점을 앞세웁니다.",
    "가격은 상품과 시기에 따라 달라, 한쪽이 늘 싸다고 말하기 어렵습니다.",
    "배송비와 최소 주문 금액을 합쳐 비교하는 것이 실제 지출에 가깝습니다."],
   "매주 반복하는 일이라 방식만 바꿔도 한 달 지출이 달라집니다.",
   ["한국소비자원 장보기 안내", "각 유통사 안내"],
   "요즘 장은 주로 어디서?",
   ["동네 마트·시장", "대형마트", "온라인 새벽배송", "골고루 섞어서"],
   [30, 22, 30, 18]),
 ]),
 ("2026-12-01", "12월 1일 화요일", [
  ("12월인데 비가 온다, 겨울 날씨가 달라진 이유",
   ["겨울철에도 기온이 오르면 눈 대신 비가 오고, 한파와 이상 고온이 번갈아 나타날 수 있습니다.",
    "기상청은 단기 예보와 함께 주간·월간 전망을 나눠 발표합니다.",
    "농가와 야외 사업장은 날씨 변화에 따라 일정을 조정하곤 합니다."],
   "계절의 규칙이 흔들리면 준비도 같이 달라져야 합니다.",
   ["기상청 기후정보", "기상청 단기·중기 예보"],
   "요즘 겨울 날씨, 어떻게 느끼시나요?",
   ["예전과 많이 달라졌다", "조금 다른 것 같다", "원래 이런 편이다", "잘 모르겠다"],
   [44, 30, 16, 10]),
  ("운전대를 놓는 시점, 어떻게 정할까",
   ["고령 운전자는 시력·반응 속도·야간 운전에서 개인차가 커, 나이만으로 판단하기 어렵습니다.",
    "면허 갱신 때 인지능력 검사와 조건부 면허 제도가 운영되고 있습니다.",
    "대중교통이 부족한 지역에서는 운전이 곧 이동권이라 대안이 함께 필요합니다."],
   "안전과 이동권 사이에서 정답은 사람마다 다릅니다.",
   ["도로교통공단 안내", "경찰청 운전면허 안내"],
   "고령 운전, 당신의 생각은?",
   ["스스로 판단해 그만두는 게 맞다", "가족이 함께 정해야 한다", "검사로 정하는 게 공정하다", "아직 생각해 본 적 없다"],
   [36, 26, 24, 14]),
  ("겨울 여행, 즐거움과 안전 사이",
   ["겨울 여행은 눈길·빙판길 이동과 한파에 대비가 필요합니다.",
    "숙소와 교통편은 취소 규정을 먼저 확인하는 것이 안전합니다.",
    "짧은 국내 여행도 날씨에 따라 일정이 크게 흔들립니다."],
   "준비한 만큼 덜 다치고 더 즐겁습니다.",
   ["한국관광공사 안전 여행 안내", "기상청 예보"],
   "이번 겨울, 여행 계획은?",
   ["이미 예약했다", "생각 중이다", "집에서 쉬는 쪽", "일 때문에 못 간다"],
   [20, 30, 32, 18]),
 ]),
 ("2026-11-30", "11월 30일 월요일", [
  ("골목 가게가 버티는 방법",
   ["소상공인은 임대료·인건비·배달 수수료 같은 고정비 부담을 가장 큰 어려움으로 꼽습니다.",
    "지자체와 정부는 소상공인 지원금, 컨설팅, 공동 물류 같은 사업을 운영합니다.",
    "단골과의 관계, 동네 사람들의 소비가 매출을 지키는 힘이 되기도 합니다."],
   "동네에서 한 번의 소비가 한 가게의 한 달을 바꿉니다.",
   ["소상공인시장진흥공단 안내", "중소벤처기업부 정책 안내"],
   "동네 가게를 위해 당신이 하는 일은?",
   ["가능하면 단골 가게를 쓴다", "가끔 이용한다", "가격·편의가 우선이다", "잘 모르겠다"],
   [40, 28, 22, 10]),
  ("연말 건강검진, 미룬 사람이 확인할 것",
   ["국가건강검진은 출생연도에 따라 올해 대상 여부가 정해집니다.",
    "검진을 미루면 다음 해로 넘어가 대상이 바뀔 수 있어 예약 가능 기간을 확인해야 합니다.",
    "검진 결과는 생활습관을 바꾸는 계기로 쓰도록 권고됩니다."],
   "한 해 미룬 검진은 한 해 늦은 발견이 됩니다.",
   ["국민건강보험공단 건강검진 안내", "질병관리청 국가건강정보포털"],
   "올해 건강검진, 하셨나요?",
   ["올해 다녀왔다", "예약해 두었다", "아직 못 했다", "해당 없다"],
   [40, 16, 30, 14]),
  ("하루에 얼마나 걸어야 할까",
   ["걷기는 준비물 없이 시작할 수 있는 가장 흔한 운동입니다.",
    "전문가들은 한 번에 몰아서보다 하루 동안 조금씩 자주 걷는 편을 권합니다.",
    "무리한 목표보다 이틀에 한 번도 꾸준한 쪽이 오래 간다는 안내가 많습니다."],
   "기록이 쌓이면 몸이 먼저 알아차립니다.",
   ["질병관리청 신체활동 안내", "국민건강보험 걷기 안내"],
   "요즘 하루 평균 걸음은?",
   ["1만 보 이상", "6천~1만 보", "3천~6천 보", "그보다 적다"],
   [14, 26, 34, 26]),
 ]),
]


def largest_remainder(weights, total=100):
    s = sum(weights)
    raw = [w * total / s for w in weights]
    base = [int(x) for x in raw]
    rest = total - sum(base)
    order = sorted(range(len(raw)), key=lambda i: (raw[i] - base[i]), reverse=True)
    for i in order[:rest]:
        base[i] += 1
    return base


def build_dist(base, seed):
    rnd = random.Random(seed)
    axes = {}
    for axis, jitter in (("age", 6), ("region", 9), ("school", 15)):
        w = [max(4, b + rnd.uniform(-jitter, jitter)) for b in base]
        axes[axis] = largest_remainder(w)
        # ensure every option visible at least 3%
        for i, v in enumerate(axes[axis]):
            if v < 3:
                k = max(range(len(axes[axis])), key=lambda j: axes[axis][j])
                axes[axis][k] -= (3 - v)
                axes[axis][i] = 3
    n = {
        "age": rnd.choice([188, 204, 236, 258, 287, 312, 341, 366]),
        "region": rnd.choice([72, 84, 91, 103, 118, 126]),
        "school": rnd.choice([18, 21, 24, 27, 29, 33, 37]),
    }
    return axes, n


def make_data():
    days = []
    for di, (date, label, items) in enumerate(DAYS):
        out = []
        for ii, (title, summ, why, src, q, opts, base) in enumerate(items):
            axes, n = build_dist(base, seed=f"{date}-{ii}")
            out.append({
                "title": title, "sum": summ, "why": why, "src": src,
                "q": q, "opts": opts, "dist": axes, "n": n,
            })
        days.append({"date": date, "label": label, "items": out})
    return {"days": days, "built": "2026-12-06"}


DATA = make_data()

# ---------------------------------------------------------------- template
HTML = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f6f1e6">
<meta name="description" content="매일 아침 이슈 3건, 이슈마다 한 문항. 답하면 우리 나이대·지역·동창의 분포가 열립니다. 비공개 베타.">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icons/icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="세문항">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<title>아침 세 문항</title>
<style>
:root{
  --paper:#f6f1e6; --paper2:#fffdf7; --ink:#171310; --ink2:#3a332b;
  --sub:#6b6257; --muted:#8b8174; --line:#d9d0bf; --line2:#e8e0d1;
  --accent:#a8342a; --accent-soft:#f0e0da; --track:#e3dac9; --bar:#9c917d;
  --display:"Black Han Sans","Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
  --read:"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,-apple-system,sans-serif;
}
@media (prefers-color-scheme: dark){
  :root{ --paper:#14120f; --paper2:#1d1a16; --ink:#f3ede1; --ink2:#ddd5c6; --sub:#a89e8d;
    --muted:#8f8574; --line:#332e27; --line2:#292520; --accent:#e0776a; --accent-soft:#33221e;
    --track:#332e27; --bar:#6d6453; }
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--read);font-size:16px;line-height:1.5;
  -webkit-font-smoothing:antialiased;overscroll-behavior-y:none}
h1,h2,h3{margin:0;font-weight:400}
p{margin:0}
button{font-family:inherit;font-size:16px;color:inherit;border:0;background:none;padding:0;cursor:pointer}
a{color:var(--accent)}
[hidden]{display:none!important}
.wrap{max-width:430px;margin:0 auto;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;
  background:var(--paper);padding-bottom:calc(64px + env(safe-area-inset-bottom))}
/* masthead */
.mast{position:sticky;top:0;z-index:20;background:var(--paper);border-bottom:1.5px solid var(--ink);padding:10px 18px 8px}
.mast-row{display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.brand{font-family:var(--display);font-size:21px;letter-spacing:.02em}
.brand em{font-style:normal;color:var(--accent)}
.mast-meta{font-size:12px;color:var(--sub);letter-spacing:.02em}
.prog{display:flex;align-items:center;gap:8px;margin-top:8px}
.prog-bar{flex:1;height:5px;background:var(--track);border-radius:3px;overflow:hidden}
.prog-bar i{display:block;height:100%;background:var(--accent);width:0;transition:width .3s}
.prog-txt{font-size:12px;color:var(--sub);font-variant-numeric:tabular-nums}
/* screens */
.screen{padding:16px 18px calc(57px + 24px + env(safe-area-inset-bottom));flex:1}
.rule{height:1px;background:var(--line);margin:14px 0}
.kicker{font-size:11.5px;letter-spacing:.14em;color:var(--accent);text-transform:uppercase;margin-bottom:4px}
.lede{font-size:13.5px;color:var(--sub);margin:2px 0 14px}
/* issue card */
.card{background:var(--paper2);border:1px solid var(--line);border-radius:2px;padding:14px 14px 12px;margin-bottom:12px;
  display:block;width:100%;text-align:left}
.card:active{background:var(--accent-soft)}
.card-top{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.num{font-family:var(--display);font-size:13px;color:var(--accent);border:1px solid var(--accent);
  width:22px;height:22px;display:grid;place-items:center;border-radius:50%;flex:0 0 auto}
.card h3{font-size:17.5px;line-height:1.36;letter-spacing:-.01em;font-weight:700}
.card .sum{font-size:14px;color:var(--ink2);margin-top:6px}
.card .sum span{display:block}
.card .why{font-size:13px;color:var(--sub);margin-top:8px;padding-left:9px;border-left:2px solid var(--accent)}
.meta{font-size:12px;color:var(--muted);margin-top:8px}
.done-tag{font-size:11.5px;color:var(--accent);border:1px solid var(--accent);border-radius:99px;padding:1px 7px}
/* question view */
.qhead{display:flex;align-items:center;gap:10px;margin-bottom:10px}
.back{min-width:44px;min-height:44px;display:flex;align-items:center;gap:4px;font-size:14px;color:var(--sub);margin-left:-8px}
.qtitle{font-size:21px;line-height:1.34;font-weight:800;letter-spacing:-.015em;margin-bottom:10px}
.qsum{font-size:15px;color:var(--ink2)}
.qsum p+p{margin-top:5px}
.why-box{background:var(--paper2);border:1px solid var(--line2);padding:11px 12px;margin:14px 0 0;font-size:14px}
.why-box b{display:block;font-size:11.5px;letter-spacing:.1em;color:var(--accent);margin-bottom:3px}
.ask{font-size:18px;font-weight:800;line-height:1.4;margin:20px 0 4px;letter-spacing:-.01em}
.opt{display:flex;gap:11px;align-items:center;width:100%;min-height:56px;text-align:left;padding:14px 13px;
  border:1.5px solid var(--line);background:var(--paper2);border-radius:3px;margin-top:10px;font-size:16px}
.opt .mk{flex:0 0 auto;width:22px;height:22px;border-radius:50%;border:1.5px solid var(--muted);display:grid;place-items:center;font-size:11px}
.opt[aria-pressed="true"]{border-color:var(--accent);background:var(--accent-soft)}
.opt[aria-pressed="true"] .mk{border-color:var(--accent);background:var(--accent);color:#fff}
.lock{display:flex;gap:8px;align-items:flex-start;font-size:13px;color:var(--sub);margin-top:16px;
  padding:11px 12px;border:1px dashed var(--line);border-radius:2px}
.cta{display:block;width:100%;min-height:56px;background:var(--ink);color:var(--paper);border-radius:3px;
  font-size:16.5px;font-weight:700;margin-top:16px}
.cta:disabled{opacity:.32}
.cta.ghost{background:none;color:var(--ink);border:1.5px solid var(--ink);font-weight:600}
.cta.sticky{position:sticky;bottom:calc(72px + env(safe-area-inset-bottom));z-index:5;
  box-shadow:0 0 0 9px var(--paper)}
/* result */
.res-top{text-align:center;padding:4px 0 10px}
.res-k{font-size:11.5px;letter-spacing:.14em;color:var(--accent)}
.res-h{font-size:20px;font-weight:800;line-height:1.4;margin-top:6px}
.mine{display:inline-block;margin-top:10px;font-size:14px;background:var(--accent-soft);border:1px solid var(--accent);
  color:var(--ink);padding:7px 12px;border-radius:2px}
.axis{margin-top:18px}
.axis-h{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.5px solid var(--ink);padding-bottom:5px}
.axis-h b{font-size:15px}
.axis-h span{font-size:11.5px;color:var(--sub)}
.row{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;margin-top:9px}
.row .lab{font-size:13.5px;color:var(--ink2);line-height:1.3}
.row.mine-row .lab{color:var(--ink);font-weight:700}
.row .pct{font-size:13.5px;font-variant-numeric:tabular-nums;color:var(--sub);min-width:42px;text-align:right}
.row.mine-row .pct{color:var(--accent);font-weight:700}
.bar{grid-column:1/-1;height:7px;background:var(--track);border-radius:2px;overflow:hidden;margin-top:-3px}
.bar i{display:block;height:100%;background:var(--bar)}
.row.mine-row .bar i{background:var(--accent)}
.notice{margin-top:20px;padding:12px;background:var(--paper2);border:1px solid var(--line);font-size:13px;color:var(--sub);line-height:1.55}
.notice b{color:var(--ink)}
/* past */
.day{display:block;width:100%;text-align:left;border:1px solid var(--line);background:var(--paper2);
  padding:12px 13px;margin-bottom:10px;border-radius:2px}
.day-h{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:700;margin-bottom:6px}
.day-h span{font-size:11.5px;color:var(--sub);font-weight:400}
.day-row{display:flex;gap:8px;align-items:flex-start;font-size:13px;color:var(--ink2);margin-top:5px}
.day-row i{font-style:normal;color:var(--muted);flex:0 0 auto;font-size:11px;width:14px}
.day-row.done b{color:var(--accent);font-size:11px;flex:0 0 auto}
/* settings */
.field{margin-bottom:16px}
.field label{display:block;font-size:13px;color:var(--sub);margin-bottom:5px}
.field input,.field select{width:100%;min-height:50px;font-family:inherit;font-size:16px;color:var(--ink);
  background:var(--paper2);border:1px solid var(--line);border-radius:2px;padding:0 12px;appearance:none}
.field .hint{font-size:12px;color:var(--muted);margin-top:4px}
.sect-h{font-family:var(--display);font-size:15px;margin:20px 0 8px;padding-bottom:5px;border-bottom:1.5px solid var(--ink)}
.stat{display:flex;gap:10px;margin:10px 0 4px}
.stat div{flex:1;border:1px solid var(--line);background:var(--paper2);padding:11px;text-align:center;border-radius:2px}
.stat b{display:block;font-family:var(--display);font-size:24px;color:var(--accent)}
.stat span{font-size:12px;color:var(--sub)}
.legal{font-size:12px;color:var(--muted);line-height:1.6}
.legal p+p{margin-top:4px}
/* nav */
.nav{position:fixed;bottom:0;left:0;right:0;z-index:30;background:var(--paper);border-top:1px solid var(--line);
  padding-bottom:env(safe-area-inset-bottom)}
.nav-in{max-width:430px;margin:0 auto;display:flex}
.nav button{flex:1;min-height:56px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;
  font-size:12px;color:var(--sub)}
.nav button svg{width:21px;height:21px;stroke:currentColor;fill:none;stroke-width:1.7}
.nav button[aria-current="page"]{color:var(--accent)}
/* first run */
.sheet{position:fixed;inset:0;z-index:60;background:rgba(20,17,13,.55);display:flex;align-items:flex-end}
.sheet-in{background:var(--paper);width:100%;max-width:430px;margin:0 auto;padding:22px 20px calc(22px + env(safe-area-inset-bottom));
  border-top:3px solid var(--accent);border-radius:6px 6px 0 0}
.sheet h2{font-family:var(--display);font-size:20px;margin-bottom:10px}
.sheet p{font-size:14px;color:var(--ink2);margin-bottom:8px;line-height:1.6}
.sheet p.small{font-size:12.5px;color:var(--sub)}
.toast{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(78px + env(safe-area-inset-bottom));
  background:var(--ink);color:var(--paper);font-size:13.5px;padding:9px 14px;border-radius:99px;z-index:70;opacity:0;
  transition:opacity .25s;pointer-events:none}
.toast.on{opacity:.96}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media (min-width:600px){ body{background:#e7e0d2}
  @media (prefers-color-scheme: dark){ body{background:#0b0a08} }
  .wrap,.nav{border-left:1px solid var(--line);border-right:1px solid var(--line)}
}
</style>
</head>
<body>
<div class="wrap">
  <header class="mast">
    <div class="mast-row">
      <div class="brand">아침 <em>세</em> 문항</div>
      <div class="mast-meta" id="mastDate">—</div>
    </div>
    <div class="prog">
      <div class="prog-bar"><i id="progFill"></i></div>
      <div class="prog-txt" id="progTxt">0/3</div>
    </div>
  </header>

  <main class="screen" id="screen"></main>

  <nav class="nav"><div class="nav-in">
    <button id="navToday" aria-current="page" onclick="go('today')">
      <svg viewBox="0 0 24 24"><path d="M4 5h16v14H4z"/><path d="M4 9h16M8 3v4M16 3v4"/></svg>오늘
    </button>
    <button id="navPast" onclick="go('past')">
      <svg viewBox="0 0 24 24"><path d="M12 8v4l3 2"/><circle cx="12" cy="12" r="8"/></svg>지난 문항
    </button>
    <button id="navSet" onclick="go('settings')">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19 12a7 7 0 0 0-.1-1l2-1.5-2-3.5-2.4 1a7 7 0 0 0-1.7-1L14.5 3h-4l-.4 2.5a7 7 0 0 0-1.7 1L6 5.5l-2 3.5L6 11a7 7 0 0 0 0 2l-2 1.5 2 3.5 2.4-1a7 7 0 0 0 1.7 1l.4 2.5h4l.4-2.5a7 7 0 0 0 1.7-1l2.4 1 2-3.5-2-1.5c.1-.3.1-.7.1-1z"/></svg>설정
    </button>
  </div></nav>
</div>

<div class="toast" id="toast"></div>

<div class="sheet" id="sheet" hidden>
  <div class="sheet-in">
    <div class="kicker">비공개 베타 · 샘플 데이터</div>
    <h2>아침 세 문항에 오신 것을 환영합니다</h2>
    <p>매일 아침 이슈 3건을 3분에 읽고, 이슈마다 한 문항에 답합니다. 답하면 <b>우리 나이대 · 우리 지역 · 우리 동창</b>이 각각 무엇을 골랐는지 열립니다.</p>
    <p class="small"><b>지금 보이는 분포는 실제 사용자 집계가 아니라 샘플 데이터입니다.</b> 이슈 요약도 편집 예시이며, 실제 서비스에서는 매일 새로 씁니다. 답과 설정은 이 기기에만 저장되고 서버로 보내지 않습니다.</p>
    <p class="small">정치·선거 관련 문항은 다루지 않습니다. 결과는 참고용 표본이며 여론조사가 아닙니다.</p>
    <button class="cta" onclick="closeSheet()">확인하고 시작하기</button>
  </div>
</div>

<div class="sheet" id="resetSheet" hidden>
  <div class="sheet-in">
    <h2>정말 초기화할까요?</h2>
    <p>이 기기에 저장된 내 답, 나이대·지역·학교 설정, 연속 참여 기록이 모두 지워집니다. 되돌릴 수 없습니다.</p>
    <button class="cta" onclick="doReset()">모두 지우기</button>
    <button class="cta ghost" onclick="document.getElementById('resetSheet').hidden=true">취소</button>
  </div>
</div>

<script>
const DATA = __DATA__;
const KEY = 'm3.';
const AXES = [
  {k:'age',    name:'나이대',  lbl:'우리 나이대'},
  {k:'region', name:'지역',    lbl:'우리 지역'},
  {k:'school', name:'동창',    lbl:'우리 동창'}
];

const $ = (id) => document.getElementById(id);
function isoLocal(d){
  const p2 = (n) => String(n).padStart(2, '0');
  return d.getFullYear() + '-' + p2(d.getMonth() + 1) + '-' + p2(d.getDate());
}
function dateAt(offset){                    // 기기 시간대(한국) 기준 오늘에서 offset일 전
  const d = new Date();
  d.setHours(12, 0, 0, 0);
  d.setDate(d.getDate() - offset);
  return isoLocal(d);
}
const DATES = Array.from({length: DATA.days.length}, (_, i) => dateAt(i));  // DATES[0] = 오늘
const todayDate = DATES[0];
/* 날짜와 문항 묶음을 한 번 정하면 그대로 고정한다(지난 답이 다른 문항에 붙지 않도록). */
let DAYMAP = (() => {
  try { return JSON.parse(ls('daymap') || '{}'); } catch (e) { return {}; }
})();
function ensureDaymap(){
  const used = new Set(Object.values(DAYMAP));
  DATES.forEach(d => {
    if (d in DAYMAP) return;
    let idx = 0;
    while (used.has(idx)) idx++;
    if (idx < DATA.days.length){ DAYMAP[d] = idx; used.add(idx); }
  });
  Object.keys(DAYMAP).forEach(k => { if (DATES.indexOf(k) < 0) delete DAYMAP[k]; });
  ls('daymap', JSON.stringify(DAYMAP));
}
let view = {name:'today'};
let pending = null;

function ls(k, v){
  try{
    if (v === undefined) return localStorage.getItem(KEY + k);
    localStorage.setItem(KEY + k, v);
  }catch(e){ return null; }
}
function lsDel(k){ try{ localStorage.removeItem(KEY + k); }catch(e){} }
function profile(){ return {
  age: ls('profile.age') || '',
  region: ls('profile.region') || '',
  school: ls('profile.school') || ''
}; }
function answerOf(date, i){ const v = ls('answer.' + date + '.' + i); return v === null ? null : parseInt(v, 10); }
function dayOf(date){
  return (date in DAYMAP) ? DATA.days[DAYMAP[date]] : null;
}
function answeredCount(date){
  const d = dayOf(date);
  return d ? d.items.filter((_, i) => answerOf(date, i) !== null).length : 0;
}
function curDate(){ return view.date || todayDate; }
function axisName(axis){
  const p = profile();
  if (axis.k === 'age')    return p.age ? '우리 나이대 · ' + p.age : axis.lbl;
  if (axis.k === 'region') return p.region ? p.region : axis.lbl;
  return p.school ? p.school + ' 동창' : axis.lbl;
}
function streak(){
  let s = 0;
  for (let i = 0; i < DATES.length; i++){
    const d = dayOf(DATES[i]);
    if (!d) break;
    const n = answeredCount(DATES[i]);
    if (n === 3) s++;
    else if (i === 0) continue;     // 오늘 아직 안 했으면 어제부터 센다
    else break;
  }
  return s;
}
function esc(s){ return String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
function fmtDate(kr){
  const [y, m, d] = kr.split('-');
  return y + '년 ' + (+m) + '월 ' + (+d) + '일';
}
function wd(kr){
  const w = ['일','월','화','수','목','금','토'][new Date(kr + 'T00:00:00').getDay()];
  return w + '요일';
}
function toast(msg){
  const t = $('toast'); t.textContent = msg; t.classList.add('on');
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove('on'), 1800);
}
function closeSheet(){
  $('sheet').hidden = true; ls('onboarded', '1'); render();
}

/* ---- render ---- */
function render(){
  updateMast();
  if (view.name === 'today') return renderToday();
  if (view.name === 'q')     return renderQuestion();
  if (view.name === 'result')return renderResult();
  if (view.name === 'past')  return renderPast();
  if (view.name === 'settings') return renderSettings();
  if (view.name === 'privacy')  return renderPrivacy();
}
function updateMast(){
  const date = view.date || todayDate;
  $('mastDate').textContent = (+date.slice(5,7)) + '월 ' + (+date.slice(8,10)) + '일 ' + wd(date);
  const n = answeredCount(date);
  $('progTxt').textContent = n + '/3';
  $('progFill').style.width = (n / 3 * 100) + '%';
  ['navToday','navPast','navSet'].forEach(id => $(id).removeAttribute('aria-current'));
  if (view.name === 'today' || view.name === 'q' || view.name === 'result') $('navToday').setAttribute('aria-current','page');
  if (view.name === 'past') $('navPast').setAttribute('aria-current','page');
  if (view.name === 'settings' || view.name === 'privacy') $('navSet').setAttribute('aria-current','page');
}
function cardHTML(item, i, date){
  const a = answerOf(date, i);
  return '<button class="card" onclick="openQ(\'' + date + '\',' + i + ')">' +
    '<div class="card-top"><span class="num">' + (i+1) + '</span>' +
    (a !== null ? '<span class="done-tag">답함</span>' : '') +
    '<span class="meta" style="margin:0 0 0 auto">약 1분 · 출처 ' + item.src.length + '건</span></div>' +
    '<h3>' + esc(item.title) + '</h3>' +
    '<div class="sum">' + item.sum.slice(0, 1).map(s => '<span>' + esc(s) + '</span>').join('') + '</div>' +
    '<div class="meta">' + (a !== null ? '내 답: ' + esc(item.opts[a]) : '눌러서 읽고 답하기 →') + '</div></button>';
}
function renderToday(){
  const day = dayOf(todayDate);
  const n = answeredCount(todayDate);
  let h = '';
  h += '<div class="kicker">오늘의 세 문항</div>';
  h += '<div class="lede">' + fmtDate(todayDate) + ' ' + wd(todayDate) + ' · 3분이면 끝납니다</div>';
  if (n === 3){
    h += '<div class="notice" style="margin:0 0 14px"><b>오늘 3문항을 모두 마쳤습니다.</b> 연속 ' + streak() +
         '일째입니다. 내일 아침에 새 문항이 열립니다.</div>';
  }
  day.items.forEach((it, i) => { h += cardHTML(it, i, todayDate); });
  h += '<div class="rule"></div>';
  h += '<div class="legal"><p>정치·선거 관련 문항은 다루지 않습니다.</p>' +
       '<p>결과는 참고용 표본이며 여론조사가 아닙니다. 분포는 실제 집계가 아닌 <b>샘플 데이터</b>입니다.</p>' +
       '<p>답과 설정은 이 기기에만 저장되며 서버로 보내지 않습니다. <a href="privacy.html" onclick="go(\'privacy\',\'today\');return false">개인정보처리방침</a></p></div>';
  $('screen').innerHTML = h;
}
function renderQuestion(){
  const item = dayOf(view.date).items[view.i];
  const a = answerOf(view.date, view.i);
  const sel = view.sel;
  let h = '<div class="qhead"><button class="back" onclick="go(\'' + (view.from || 'today') + '\')">← ' + (view.from === 'past' ? '지난 문항' : '오늘') + '</button>' +
          '<span class="meta" style="margin:0">' + (view.i+1) + ' / 3 · ' + fmtDate(view.date) + '</span></div>';
  h += '<div class="qtitle">' + esc(item.title) + '</div>';
  h += '<div class="qsum">' + item.sum.map(s => '<p>' + esc(s) + '</p>').join('') + '</div>';
  h += '<div class="why-box"><b>왜 중요한가</b>' + esc(item.why) + '</div>';
  h += '<div class="meta">출처: ' + item.src.map(esc).join(' · ') + ' <span style="color:var(--muted)">(표기는 예시)</span></div>';
  h += '<div class="ask">' + esc(item.q) + '</div>';
  item.opts.forEach((o, i) => {
    h += '<button class="opt" aria-pressed="' + (sel === i ? 'true' : 'false') + '" onclick="pick(' + i + ')">' +
      '<span class="mk">' + (sel === i ? '✓' : '') + '</span><span>' + esc(o) + '</span></button>';
  });
  h += '<div class="lock"><span>🔒</span><span>답하기 전에는 결과를 볼 수 없습니다. 답을 고르면 우리 나이대·지역·동창의 분포가 열립니다.</span></div>';
  if (a !== null){
    h += '<button class="cta sticky" onclick="openResult(\'' + view.date + '\',' + view.i + ')">이미 답한 문항 · 결과 보기</button>';
  } else {
    h += '<button class="cta sticky" id="submit" ' + (sel === undefined ? 'disabled' : '') + ' onclick="submitAnswer()">답하고 결과 보기</button>';
  }
  h += '<div class="legal" style="margin-top:14px"><p>이슈 요약과 분포는 편집·샘플 예시입니다.</p></div>';
  $('screen').innerHTML = h;
  window.scrollTo(0, 0);
}
function pick(i){ view.sel = i; renderQuestion(); }
function submitAnswer(){
  if (view.sel === undefined) return;
  ls('answer.' + view.date + '.' + view.i, String(view.sel));
  const before = answeredCount(view.date);
  view.sel = undefined;
  openResult(view.date, view.i);
  if (before < 3 && answeredCount(view.date) === 3) toast('오늘의 3문항을 모두 마쳤습니다');
}
function openQ(date, i){
  const from = view.name === 'past' ? 'past' : 'today';
  view = {name:'q', date, i, from, sel:undefined};
  render();
}
function openResult(date, i){ view = {name:'result', date, i, from: view.from}; render(); window.scrollTo(0,0); }
function barRow(item, axisIdx, oi, mine){
  const axis = AXES[axisIdx];
  const pct = item.dist[axis.k][oi];
  return '<div class="row' + (mine ? ' mine-row' : '') + '">' +
    '<div class="lab">' + (mine ? '✓ ' : '') + esc(item.opts[oi]) + '</div>' +
    '<div class="pct">' + pct + '%</div>' +
    '<div class="bar"><i style="width:' + pct + '%"></i></div></div>';
}
function renderResult(){
  const item = dayOf(view.date).items[view.i];
  const a = answerOf(view.date, view.i);
  if (a === null){ view.name = 'q'; view.sel = undefined; return renderQuestion(); }
  const back = view.from === 'past' ? 'past' : 'today';
  const backLabel = back === 'past' ? '← 지난 문항' : '← 오늘';
  let h = '<div class="qhead"><button class="back" onclick="go(\'' + back + '\')">' + backLabel + '</button>' +
          '<span class="meta" style="margin:0">' + fmtDate(view.date) + ' · ' + (view.i+1) + '번</span></div>';
  h += '<div class="res-top"><div class="res-k">결과가 열렸습니다</div>' +
       '<div class="res-h">' + esc(item.q) + '</div>' +
       '<div class="mine">내 답 · ' + esc(item.opts[a]) + '</div></div>';
  AXES.forEach((axis, ai) => {
    h += '<div class="axis"><div class="axis-h"><b>' + esc(axisName(axis)) + '</b>' +
         '<span>샘플 ' + item.n[axis.k] + '명 중</span></div>';
    item.opts.forEach((o, oi) => { h += barRow(item, ai, oi, oi === a); });
    h += '</div>';
  });
  const next = view.i < 2 ? '<button class="cta sticky" onclick="openQ(\'' + view.date + '\',' + (view.i + 1) + ')">다음 문항으로</button>'
                          : '<button class="cta sticky" onclick="go(\'today\')">오늘 화면으로</button>';
  h += next;
  h += '<div class="notice"><b>지금 보이는 분포는 실제 사용자 집계가 아니라 샘플 데이터입니다.</b> ' +
       '응답자 수도 예시이며, 실제 서비스에서 이 자리에 실제 참여자 수가 표시됩니다. ' +
       '결과는 참고용 표본이며 여론조사가 아닙니다.</div>';
  h += '<div class="legal" style="margin-top:12px"><p>' + esc(item.src.join(' · ')) + ' (출처 표기는 예시)</p>' +
       '<p><a href="#" onclick="openQ(\'' + view.date + '\',' + view.i + ');return false">이슈 다시 읽기</a></p></div>';
  $('screen').innerHTML = h;
}
function renderPast(){
  let h = '<div class="kicker">지난 문항</div><div class="lede">최근 7일 · 내가 고른 답과 그날의 분포</div>';
  DATES.forEach(date => {
    const d = dayOf(date);
    if (!d) return;
    const n = answeredCount(date);
    h += '<button class="day" onclick="openQ(\'' + date + '\',0)">' +
      '<div class="day-h">' + (+date.slice(5,7)) + '월 ' + (+date.slice(8,10)) + '일 ' + wd(date) +
      (date === todayDate ? ' · 오늘' : '') + '<span>' + n + '/3 답함</span></div>';
    d.items.forEach((it, i) => {
      const a = answerOf(date, i);
      h += '<div class="day-row' + (a !== null ? ' done' : '') + '"><i>' + (i+1) + '</i><span>' + esc(it.title) + '</span>' +
           (a !== null ? '<b>✓</b>' : '<b style="color:var(--muted)">·</b>') + '</div>';
    });
    h += '</button>';
  });
  h += '<div class="legal" style="margin-top:6px"><p>지난 문항의 분포도 같은 샘플 데이터입니다. 실제 서비스에서는 그날의 실제 참여 결과가 남습니다.</p></div>';
  $('screen').innerHTML = h;
}
function renderSettings(){
  const p = profile();
  const ages = ['', '20대', '30대', '40대', '50대', '60대', '70대 이상'];
  let h = '<div class="kicker">설정</div><div class="lede">모두 선택 사항입니다. 비워 두면 분포 이름이 “우리 나이대 · 우리 지역 · 우리 동창”으로만 표시됩니다.</div>';
  h += '<div class="stat"><div><b>' + answeredCount(todayDate) + '/3</b><span>오늘 답한 문항</span></div>' +
       '<div><b>' + streak() + '</b><span>연속 참여일</span></div></div>';
  h += '<div class="sect-h">나의 축</div>';
  h += '<div class="field"><label for="fAge">나이대</label><select id="fAge">' +
       ages.map(a => '<option value="' + a + '"' + (p.age === a ? ' selected' : '') + '>' + (a || '선택 안 함') + '</option>').join('') +
       '</select></div>';
  h += '<div class="field"><label for="fRegion">지역</label><input id="fRegion" type="text" value="' + esc(p.region) + '" placeholder="예: 전북 전주시">' +
       '<div class="hint">시·군 단위로 적으면 “우리 지역” 분포 이름이 됩니다.</div></div>';
  h += '<div class="field"><label for="fSchool">학교(동창)</label><input id="fSchool" type="text" value="' + esc(p.school) + '" placeholder="예: ○○초등학교">' +
       '<div class="hint">졸업한 학교 이름만 기기에 저장합니다. 실명 인맥을 만들지 않습니다.</div></div>';
  h += '<button class="cta" onclick="saveProfile()">저장하기</button>';
  h += '<div class="sect-h">앱 정보</div>';
  h += '<div class="legal"><p>버전 1.0 · 2026년 12월 · 비공개 베타</p>' +
       '<p>이슈 요약은 편집 예시이고, 분포는 실제 집계가 아닌 샘플 데이터입니다.</p>' +
       '<p>오프라인에서도 열립니다. 새 문항은 앱을 새로 열 때 갱신됩니다.</p>' +
       '<p><a href="privacy.html" onclick="go(\'privacy\',\'settings\');return false">개인정보처리방침</a></p></div>';
  h += '<div class="sect-h">데이터</div>';
  h += '<button class="cta ghost" onclick="document.getElementById(\'resetSheet\').hidden=false">내 답·설정 초기화</button>';
  h += '<div class="legal" style="margin-top:14px"><p>정치·선거 관련 문항은 다루지 않습니다. 결과는 참고용 표본이며 여론조사가 아닙니다.</p></div>';
  $('screen').innerHTML = h;
  window.scrollTo(0,0);
}
function saveProfile(){
  const a = $('fAge').value.trim(), r = $('fRegion').value.trim(), s = $('fSchool').value.trim();
  if (a) ls('profile.age', a); else lsDel('profile.age');
  if (r) ls('profile.region', r); else lsDel('profile.region');
  if (s) ls('profile.school', s); else lsDel('profile.school');
  toast('저장했습니다'); render();
}
function doReset(){
  const kill = [];
  try{
    for (let i = 0; i < localStorage.length; i++){
      const k = localStorage.key(i);
      if (k && k.indexOf(KEY) === 0) kill.push(k);
    }
    kill.forEach(k => localStorage.removeItem(k));
  }catch(e){}
  $('resetSheet').hidden = true;
  view = {name:'today'};
  $('sheet').hidden = false;
  render();
  toast('모두 지웠습니다');
}
function renderPrivacy(){
  const back = view.privFrom === 'today' ? 'today' : 'settings';
  let h = '<div class="qhead"><button class="back" onclick="go(\'' + back + '\')">← ' + (back === 'today' ? '오늘' : '설정') + '</button></div>';
  h += '<div class="kicker">개인정보처리방침</div>';
  h += '<div class="sect-h" style="margin-top:10px">무엇을 저장하나요</div>';
  h += '<div class="legal" style="font-size:13.5px;color:var(--ink2)">' +
       '<p>나이대·지역·학교 이름(모두 선택), 문항별 답, 연속 참여 기록을 <b>이 기기의 브라우저 저장소(localStorage)</b>에만 저장합니다.</p>' +
       '<p>서버로 보내지 않고, 계정도 만들지 않으며, 이름·전화번호·주민등록번호·위치를 수집하지 않습니다.</p></div>';
  h += '<div class="sect-h">얼마나 보관하나요</div>';
  h += '<div class="legal" style="font-size:13.5px;color:var(--ink2)"><p>지우고 싶을 때까지 기기에 남습니다. 설정 → “내 답·설정 초기화”를 누르면 즉시 모두 삭제됩니다. 앱을 삭제하거나 브라우저 저장소를 지워도 함께 사라집니다.</p></div>';
  h += '<div class="sect-h">분포는 어떻게 계산되나요</div>';
  h += '<div class="legal" style="font-size:13.5px;color:var(--ink2)"><p>지금 버전의 분포는 실제 이용자 집계가 아니라 <b>샘플 데이터</b>입니다. 정식 서비스에서는 기기에 저장된 답을 모아 집계하며, 그때도 확률 표본이 아니므로 오차범위를 표시하지 않고 “참여자 N명 중 X%”로만 씁니다.</p></div>';
  h += '<div class="sect-h">다루지 않는 것</div>';
  h += '<div class="legal" style="font-size:13.5px;color:var(--ink2)"><p>정치·선거·정당·후보 관련 문항은 다루지 않습니다. 결과는 참고용 표본이며 여론조사가 아닙니다.</p></div>';
  h += '<div class="sect-h">문의처</div>';
  h += '<div class="legal" style="font-size:13.5px;color:var(--ink2)"><p>아침 세 문항 운영 · ryankiminkorea@gmail.com</p>' +
       '<p>시행일 2026년 12월 6일. 내용이 바뀌면 이 화면에서 알립니다.</p></div>';
  $('screen').innerHTML = h;
  window.scrollTo(0,0);
}
function go(name, privFrom){
  view = {name, privFrom};
  render();
  window.scrollTo(0,0);
}

/* ---- start ---- */
(function(){
  const q = new URLSearchParams(location.search);
  if (q.get('screen') === 'result' || q.get('screen') === 'question') { /* 테스트용 진입 */ }
  ensureDaymap();
  render();
  if (!ls('onboarded')) $('sheet').hidden = false;
  if ('serviceWorker' in navigator && location.protocol === 'https:'){
    navigator.serviceWorker.register('sw.js').catch(() => {});
  }
})();
</script>
</body>
</html>
"""

HTML = HTML.replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))

MANIFEST = {
    "name": "아침 세 문항",
    "short_name": "세문항",
    "description": "매일 아침 이슈 3건, 이슈마다 한 문항. 답하면 우리 나이대·지역·동창의 분포가 열립니다.",
    "lang": "ko",
    "dir": "ltr",
    "start_url": "./?src=pwa",
    "scope": "./",
    "display": "standalone",
    "display_override": ["standalone", "minimal-ui"],
    "orientation": "portrait",
    "background_color": "#f6f1e6",
    "theme_color": "#f6f1e6",
    "categories": ["news", "lifestyle"],
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}

SW = """/* 아침 세 문항 — 앱 셸 캐시 (오프라인에서도 열림) */
const CACHE = 'm3-v2';
const ASSETS = ['./', './index.html', './privacy.html', './manifest.json', './icons/icon-192.png', './icons/icon-512.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then((res) => {
      const copy = res.clone();
      caches.open(CACHE).then((c) => c.put('./index.html', copy)).catch(() => {});
      return res;
    }).catch(() => caches.match('./index.html').then((r) => r || caches.match('./'))));
    return;
  }
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((res) => {
    const copy = res.clone();
    caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
    return res;
  }).catch(() => hit)));
});
"""


PRIVACY_HTML = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#f6f1e6">
<title>개인정보처리방침 · 아침 세 문항</title>
<style>
:root{--paper:#f6f1e6;--ink:#171310;--ink2:#3a332b;--sub:#6b6257;--line:#d9d0bf;--accent:#a8342a}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;font-size:16px;line-height:1.65}
main{max-width:640px;margin:0 auto;padding:28px 20px 60px}
a{color:var(--accent)}
.k{font-size:12px;letter-spacing:.14em;color:var(--accent)}
h1{font-size:24px;line-height:1.35;margin:8px 0 6px}
h2{font-size:16px;margin:26px 0 8px;padding-bottom:5px;border-bottom:1.5px solid var(--ink)}
p{margin:0 0 8px;color:var(--ink2)}
ul{margin:4px 0 8px;padding-left:20px;color:var(--ink2)}
li{margin-bottom:4px}
.meta{font-size:13px;color:var(--sub)}
.back{display:inline-block;margin-top:28px;font-size:14px}
</style></head><body><main>
<div class="k">아침 세 문항 · 비공개 베타</div>
<h1>개인정보처리방침</h1>
<p class="meta">시행일 2026년 12월 6일 · 버전 1.0</p>

<h2>1. 수집하는 항목</h2>
<ul>
<li>나이대, 지역(시·군), 학교 이름 — 모두 <b>선택</b> 입력이며, 비워 두어도 앱을 쓸 수 있습니다.</li>
<li>문항별 답(선택지 번호), 연속 참여 일수.</li>
</ul>
<p>이름, 전화번호, 주민등록번호, 위치, 연락처, 사진은 수집하지 않습니다.</p>

<h2>2. 저장 위치와 전송</h2>
<p>위 항목은 <b>사용자 기기의 브라우저 저장소(localStorage)에만</b> 저장됩니다. 서버로 전송하지 않고, 계정을 만들지 않으며, 로그인도 없습니다. 광고·분석 도구를 넣지 않았습니다.</p>
<p>이 앱은 GitHub Pages로 정적 파일을 제공하며, 접속 시 호스팅 사업자(GitHub)가 통상적인 접속 기록(IP 등)을 남길 수 있습니다. 이는 앱이 수집하는 정보가 아닙니다.</p>

<h2>3. 보관 기간과 삭제</h2>
<p>기기에 저장된 값은 사용자가 지울 때까지 남습니다. 앱의 <b>설정 → 내 답·설정 초기화</b>를 누르면 즉시 모두 삭제됩니다. 브라우저 저장소를 지우거나 앱을 삭제해도 함께 사라집니다. 서버에 보관하는 값이 없으므로 별도의 삭제 요청은 필요하지 않습니다.</p>

<h2>4. 분포 표시에 대하여</h2>
<p>현재 버전이 보여 주는 분포는 실제 이용자 집계가 아니라 <b>샘플 데이터</b>입니다. 실제 서비스에서는 이용자가 남긴 답을 모아 집계하며, 확률 표본이 아니므로 오차범위를 표시하지 않고 "참여자 N명 중 X%"로만 표기합니다. 결과는 참고용 표본이며 여론조사가 아닙니다.</p>

<h2>5. 다루지 않는 내용</h2>
<p>정치·선거·정당·후보 관련 문항은 다루지 않습니다.</p>

<h2>6. 문의처</h2>
<p>아침 세 문항 운영 · <a href="mailto:ryankiminkorea@gmail.com">ryankiminkorea@gmail.com</a></p>

<a class="back" href="./">← 아침 세 문항으로</a>
</main></body></html>
"""


def make_icons():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)
    font_path = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"
    paper, ink, accent = (246, 241, 230), (23, 19, 16), (168, 52, 42)

    def icon(size, maskable=False):
        S = size * 4  # supersample
        img = Image.new("RGB", (S, S), paper)
        d = ImageDraw.Draw(img)
        # 인쇄물 같은 테두리
        m = int(S * (0.10 if maskable else 0.055))
        d.rectangle([m, m, S - m, S - m], outline=ink, width=max(2, S // 110))
        # 큰 '세'
        f = ImageFont.truetype(font_path, int(S * (0.44 if maskable else 0.50)))
        t = "세"
        bbox = d.textbbox((0, 0), t, font=f)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        d.text(((S - tw) / 2 - bbox[0], (S - th) / 2 - bbox[1] - S * 0.045), t, font=f, fill=ink)
        # 아래 세 개의 빨간 눈금 = 세 문항
        n, gap = 3, int(S * 0.028)
        bw = int(S * (0.105 if maskable else 0.12))
        total = n * bw + (n - 1) * gap
        x0 = (S - total) / 2
        y = int(S * 0.74) if not maskable else int(S * 0.75)
        for i in range(n):
            d.rectangle([x0 + i * (bw + gap), y, x0 + i * (bw + gap) + bw, y + int(S * 0.028)], fill=accent)
        return img.resize((size, size), Image.LANCZOS)

    icon(192).save(os.path.join(OUT, "icons", "icon-192.png"))
    icon(512).save(os.path.join(OUT, "icons", "icon-512.png"))
    icon(512, maskable=True).save(os.path.join(OUT, "icons", "icon-maskable-512.png"))


if __name__ == "__main__":
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(HTML)
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(MANIFEST, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8") as f:
        f.write(SW)
    make_icons()
    with open(os.path.join(OUT, "privacy.html"), "w", encoding="utf-8") as f:
        f.write(PRIVACY_HTML)
    total = sum(len(d["items"]) for d in DATA["days"])
    print("days", len(DATA["days"]), "items", total)
    for d in DATA["days"]:
        for it in d["items"]:
            for k, v in it["dist"].items():
                assert sum(v) == 100, (d["date"], it["title"], k, v)
    print("index.html bytes", os.path.getsize(os.path.join(OUT, "index.html")))
