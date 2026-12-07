import json
from datetime import date

TODAY = date(2026, 12, 8)
UPDATED = "2026-12-08T07:00:00+09:00"
LABEL = "2026-12-08"

def expired(deadline):
    if not deadline or deadline == "상시":
        return False
    y, m, d = [int(x) for x in str(deadline).split("-")]
    return date(y, m, d) < TODAY

def load(name, key):
    with open(f"data/{name}.json", encoding="utf-8") as f:
        return json.load(f)

def save(name, data):
    with open(f"data/{name}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

report = {}

# ---------------- events ----------------
ev = load("events", "events")
before = len(ev["events"])
removed = [i for i in ev["events"] if expired(i.get("deadline"))]
ev["events"] = [i for i in ev["events"] if not expired(i.get("deadline"))]
report["events_removed"] = [(i["id"], i["deadline"], i["title"]) for i in removed]

ids = {i["id"] for i in ev["events"]}

new_events = [
    {
        "id": "ipa-comm-level-2026",
        "brand": "인천항만공사",
        "channel": "공식 설문(QR)",
        "title": "스타벅스 커피 기프티콘 (400명)",
        "event_name": "2026년 인천항 소통수준 검사",
        "value_note": "스타벅스 커피 기프티콘 400명 추첨",
        "prize_category": "coffee",
        "category": "official",
        "deadline": "2026-12-11",
        "start": "2026-11-30",
        "summary": "인천항과의 소통 점수를 매기는 짧은 설문이에요. 공지에 걸린 QR로 접속해 몇 문항만 답하면 되고, 참여자 중 400명을 추첨해 커피 기프티콘을 줍니다.",
        "conditions": "이벤트명 2026년 인천항 소통수준 검사 / 주최 인천항만공사 / 기간 2026.11.30~12.11 / 대상 대한민국 국민 누구나 / 경품 커피 기프티콘 400명 추첨 / 참여 공지의 QR코드나 프로필 링크로 접속해 설문 응답(문항 적음, 3분 내외) / 비고 공지에 붙은 QR 이미지를 휴대폰 카메라로 스캔하면 설문으로 연결",
        "restriction": "누구나",
        "restriction_type": None,
        "url": "https://www.icpa.or.kr/article/view.do?articleKey=33324&boardKey=213&menuKey=3988",
        "image": "./images/event-ipa-comm-level.png",
        "icon": None,
        "verified_at": "2026-12-08",
        "entry_easy": True,
    },
    {
        "id": "ipa-web-satisfaction-2026",
        "brand": "인천항만공사",
        "channel": "공식 설문(서던포스트RNC)",
        "title": "스타벅스 커피 기프티콘 (200명)",
        "event_name": "2026년 대국민 웹서비스 고객만족도 조사",
        "value_note": "스타벅스 커피 기프티콘 200명 추첨 (12.17 일괄 발송)",
        "prize_category": "coffee",
        "category": "official",
        "deadline": "2026-12-13",
        "start": "2026-11-30",
        "summary": "인천항만공사 홈페이지 만족도 조사예요. 30문항 내외로 5~8분이면 끝나고, 참여자 중 200명을 추첨해 스타벅스 커피 기프티콘을 12월 17일 일괄 발송합니다.",
        "conditions": "조사명 2026년 대국민 웹서비스 고객만족도 조사 / 주최 인천항만공사(수행 서던포스트RNC) / 기간 2026.11.30~12.13 / 대상 누구나·로그인 불필요 / 경품 스타벅스 커피 기프티콘 200명 추첨, 2026.12.17 일괄 발송 / 분량 30문항 내외 약 5~8분 / 참여 인천항만공사·인천항 여객터미널·iCON·SMART 포털 중 한 곳의 설문 링크",
        "restriction": "누구나",
        "restriction_type": None,
        "url": "https://srv.sthp.kr/survey/20260453/",
        "image": "./images/event-ipa-web-satisfaction.png",
        "icon": None,
        "verified_at": "2026-12-08",
        "entry_easy": False,
    },
    {
        "id": "ips-newservice-coffee-2026",
        "brand": "행정안전부 국민비서",
        "channel": "국민비서 누리집·앱",
        "title": "모바일 커피 쿠폰 (1,000명)",
        "event_name": "국민비서 신규서비스 이벤트",
        "value_note": "모바일 커피 쿠폰 1,000명 추첨",
        "prize_category": "coffee",
        "category": "official",
        "deadline": "2026-12-13",
        "start": "2026-11-25",
        "summary": "국민비서에 새로 가입하고 신규 알림 서비스를 신청하면 응모돼요. 1,000명을 추첨해 모바일 커피 쿠폰을 주고, 당첨자는 12월 18일 국민비서 공지에 올라옵니다.",
        "conditions": "이벤트명 국민비서 신규서비스 이벤트 / 주최 행정안전부 / 기간 2026.11.25~12.13 / 대상 국민비서 신규 가입자(앱 채널만 바꾼 경우는 신규가입 불인정) / 경품 모바일 커피 쿠폰 1,000명 / 발표 2026.12.18 국민비서 누리집 공지 / 참여 국민비서 메뉴 접속 후 회원가입하고 식품 회수·스포츠강좌·학교 납부금 등 신규 알림 신청",
        "restriction": "국민비서 신규 가입자",
        "restriction_type": "target",
        "url": "https://www.ips.go.kr/cht/ptl/bbs/selectNtcFrom.ndo?nttSn=2065",
        "image": "./images/event-national-secretary-coupon.png",
        "icon": None,
        "verified_at": "2026-12-08",
        "entry_easy": False,
    },
]
for item in new_events:
    if item["id"] not in ids:
        ev["events"].append(item)
        ids.add(item["id"])
        report.setdefault("events_added", []).append((item["id"], item["title"], item["deadline"]))

# EBS: official page says 투표 11.17~12.18, announcement window 12.10~15
for item in ev["events"]:
    if item["id"] == "ebs-viewer-award":
        old = item["deadline"]
        item["deadline"] = "2026-12-18"
        item["conditions"] = (
            "이벤트명 2026 EBS 시청자상 투표 / 주최 EBS / 투표 2026.11.17~12.18(공식 페이지 표기) "
            "/ 대상 누구나(EBS 로그인) / 후보작 AI 고전 역사를 바꾼 100책·시대목격·어린 철학자·최후의 인류 "
            "/ 경품 교촌 허니콤보+콜라 10명·메가MGC커피 텀블러 10명·배스킨라빈스 세트 10명·투썸 파티팩 10명·파리바게뜨 롤케이크 5명 "
            "/ 당첨자 발표·배송지 입력 12.10~12.15, 경품 발송 12.17 (안내문에는 투표 종료일보다 이른 발표 일정이 적혀 있어 응모 전 공지 재확인 권장)"
        )
        item["summary"] = (
            "올해 EBS 시청자상 후보 4편 가운데 한 편에 투표하면 45명을 추첨해 치킨·케이크·커피 굿즈를 보내요. "
            "EBS 홈페이지에서 후보작을 고르고 투표 버튼을 누르면 끝이고, 공식 페이지 기준 투표는 12월 18일까지입니다."
        )
        item["verified_at"] = "2026-12-08"
        report["ebs"] = {"old_deadline": old, "new_deadline": item["deadline"]}

ev["updated"] = UPDATED
ev["updated_label"] = LABEL
report["events_final"] = len(ev["events"])
save("events", ev)

# ---------------- contests ----------------
co = load("contests", "contests")
removed = [i for i in co["contests"] if expired(i.get("deadline"))]
co["contests"] = [i for i in co["contests"] if not expired(i.get("deadline"))]
report["contests_removed"] = [(i["id"], i["deadline"], i["title"]) for i in removed]
report["contests_final"] = len(co["contests"])
co["updated"] = UPDATED
co["updated_label"] = LABEL
save("contests", co)

# ---------------- ideas ----------------
id_ = load("ideas", "ideas")
removed = [i for i in id_["ideas"] if expired(i.get("deadline"))]
id_["ideas"] = [i for i in id_["ideas"] if not expired(i.get("deadline"))]
report["ideas_removed"] = [(i["id"], i["deadline"], i["title"]) for i in removed]
ids_i = {i["id"] for i in id_["ideas"]}
if "recycling-plastic-idea-2026" not in ids_i:
    id_["ideas"].append({
        "id": "recycling-plastic-idea-2026",
        "brand": "기후에너지환경부",
        "channel": "국민생각함",
        "title": "80만원+α · 불필요한 플라스틱·재활용 걸림돌 개선",
        "event_name": "내 생각대로 돌아가는 자원순환 아이디어 국민공모(제2회)",
        "prize_note": "기후부장관상 3명 각 80만원 · 한국환경공단 이사장상 3명 각 50만원 · 한국포장재재활용사업공제조합 이사장상 3명 각 20만원",
        "category": "policy",
        "deadline": "2026-12-31",
        "start": "2026-08-15",
        "summary": "생활에서 꼭 필요하지 않은데 쓰이는 플라스틱 제품·포장, 또는 재활용을 어렵게 만드는 포장을 찾아 개선 아이디어를 내는 공모예요. 제2회 접수는 12월 31일까지이고 국민생각함 양식에 맞춰 내면 장관상 80만원 등 9건을 시상합니다.",
        "conditions": "공모명 내 생각대로 돌아가는 자원순환 아이디어 국민공모(제2회) / 주최 기후에너지환경부 / 제2회 접수 2026.8.15~12.31 / 대상 국민 누구나 / 부문 ① 불필요한 플라스틱(대체 가능한데 쓰는 제품·포장) ② 재활용 걸림돌(재질·구조가 복잡해 분리배출이 어려운 제품·포장) / 제출 국민생각함에서 개선제안 양식(hwpx·odt) 내려받아 작성 후 참여하기로 첨부 / 심사 실현가능성 40·개선대상 제품의 양 30·개선효과 30, 전문가 15인 / 시상 기후부장관상 3점 각 80만원, 환경공단 이사장상 3점 각 50만원, 포장재공제조합 이사장상 3점 각 20만원(반기 시상)",
        "restriction": "누구나 (국민생각함 로그인)",
        "restriction_type": None,
        "url": "https://www.epeople.go.kr/cmmn/idea/redirect.do?ideaRegNo=1AE-2606-0001092",
        "image": "./images/idea-recycling-plastic-2026.png",
        "verified_at": "2026-12-08",
    })
    report.setdefault("ideas_added", []).append(("recycling-plastic-idea-2026", "80만원+α · 불필요한 플라스틱·재활용 걸림돌 개선", "2026-12-31"))
id_["updated"] = UPDATED
id_["updated_label"] = LABEL
report["ideas_final"] = len(id_["ideas"])
save("ideas", id_)

# ---------------- benefits ----------------
be = load("benefits", "benefits")
removed = [i for i in be["benefits"] if expired(i.get("deadline"))]
be["benefits"] = [i for i in be["benefits"] if not expired(i.get("deadline"))]
report["benefits_removed"] = [(i["id"], i["deadline"], i["title"]) for i in removed]
ids_b = {i["id"] for i in be["benefits"]}
new_benefits = [
    {
        "id": "meshy-free",
        "brand": "Meshy",
        "channel": "공식 요금 페이지",
        "title": "월 100 크레딧 무료 · 3D 생성",
        "benefit_category": "ai",
        "deadline": "상시",
        "start": "2026-12-08",
        "credit": True,
        "summary": "카드 등록 없이 매달 100크레딧으로 텍스트·이미지를 3D 모델로 만들 수 있는 무료 플랜이에요. 월 최대 10개 에셋까지 만들 수 있고, 출처를 표시하면 상업적으로도 쓸 수 있습니다.",
        "conditions": "서비스 Meshy(AI 3D 생성) / 제공 Meshy / 무료 범위 Free 플랜 월 100크레딧(매월 1일 00:00 UTC 리셋, 이월 없음), 월 최대 10개 에셋·10회 다운로드, 동시 1개 작업·낮은 대기열, Meshy 6 Lite 모델·애니메이션 20종 / 카드 등록 불필요 / 라이선스 CC BY 4.0(출처 표시 시 상업적 이용 가능) / 유료 Pro는 월 1,000크레딧·비공개 모델·상업적 이용",
        "restriction": "누구나 (무료 Free 플랜)",
        "restriction_type": None,
        "url": "https://www.meshy.ai/ko/pricing",
        "image": "./images/benefit-meshy-free.png",
        "verified_at": "2026-12-08",
    },
    {
        "id": "tripo-free",
        "brand": "Tripo AI",
        "channel": "공식 요금 페이지",
        "title": "월 200 크레딧 무료 · 3D 모델",
        "benefit_category": "ai",
        "deadline": "상시",
        "start": "2026-12-08",
        "credit": True,
        "summary": "무료 플랜으로 매달 200크레딧을 받아 3D 모델을 약 13개까지 만들 수 있어요. 카드 없이 시작하고, MCP로 AI 에이전트에서도 3D를 생성할 수 있습니다.",
        "conditions": "서비스 Tripo AI(Tripo Studio) / 제공 Tripo / 무료 범위 Free 플랜 월 200크레딧(모델 약 13개), 월 15회 내보내기(H2.5), 모델 보관 10개, 동시 1개 작업·표준 대기열, 편집 이력 1일 / 모델 공개·비상업적 이용만(상업적 이용은 Pro) / 카드 등록 불필요 / Studio와 MCP가 크레딧 공유",
        "restriction": "누구나 (무료 Free 플랜)",
        "restriction_type": None,
        "url": "https://www.tripo3d.ai/pricing",
        "image": "./images/benefit-tripo-free.png",
        "verified_at": "2026-12-08",
    },
]
for item in new_benefits:
    if item["id"] not in ids_b:
        be["benefits"].append(item)
        ids_b.add(item["id"])
        report.setdefault("benefits_added", []).append((item["id"], item["title"], item["deadline"]))
be["updated"] = UPDATED
be["updated_label"] = LABEL
report["benefits_final"] = len(be["benefits"])
save("benefits", be)

print(json.dumps(report, ensure_ascii=False, indent=1))
