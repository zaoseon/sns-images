"""네이버 n122: 자오선 동지 2주 전 — 연말 약속 줄일 날(대표 12/08 판정문 OWNER_DECISION_ZAOSEON_DONGJI_QUEUE_20261208.md,
fileId 1GlLQNJyN9hKq2ulKbc18VBkBPhdlPfVi · 13:03 "1984년 누구의 어떤 연구이고 왜 그런지도 알려줘야지" · 13:05 "ㅇㅇ").
- 원고: kcos-motion 검수 원고 zaoseon_blog-dongji2026_final.md (관문 3종 막음 0 · ai_review PASS) 문장을 그대로 옮김.
- 출처: Dai·Milkman·Riis 2014 Management Science doi 10.1287/mnsc.2014.1901 (새 출발 효과),
  Rosenthal 외 1984 Arch Gen Psychiatry doi 10.1001/archpsyc.1984.01790120076010 (겨울 우울 첫 보고, 29명).
  이유 한 줄('해가 짧아져 빛 받는 시간이 줄면 하루 리듬이 뒤로 밀림')은 같은 연구진(Lewy·Wehr) 1987 Science 235:352
  위상 지연 가설로 '연구진은 …봤어요' 꼴로만 씀(단정·치료 표현 없음).
- 그림 3장: 상황 카드(calendar) · 자오충 도식(wheel) · 동지 전 2주 예시 화면(calendar). 판 p_purple_s(경자월 子 = 물 판 묶음, 마지막 n109).
  시안(12/08, PREVIEW)과 같은 그리기 코드. 새 이름 zs_dongji2026_s1~s3 (+ fullbleed f판).
- 연결글 → n115(2027년 재물운 돈 새는 달, 12/04 발행 224499457155).
- 날짜: 본문이 '2026년 12월 8일 기준 · 오늘부터 딱 2주'라 12/08 20:00.
사용: SITE=<zaoseon-site> python3 naver/build_naver_122.py"""
import os, sys, json, re, html, shutil, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
os.chdir(HERE)
import datetime as D
import cover_v3 as V, make_page as MP, body_v3 as B, diagrams_k131 as DG, diagrams_k131b as DGB
from diagrams_k131 import Cv, RT, XB, SB, BOX
from diagrams_k131b import X0, W, _soft, _tri
SITE = os.environ.get("SITE", "/home/claude/zaoseon-site")
RAW = "https://raw.githubusercontent.com/zaoseon/sns-images/main/naver/img/"
BL = "<p>&nbsp;</p>"
def P(*ls): return "".join(f"<p>{l}</p>" for l in ls) + BL
def IMG(name, alt): return f'<p><img src="{RAW}{name}" alt="{html.escape(alt, quote=True)}"></p>' + BL
def H(t): return f"<p><b>{t}</b></p>"
MID = ('<table style="width:100%;max-width:440px;margin:0 auto;border-collapse:collapse"><tbody>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>올해 12월이 내 여덟 글자에선 어떤 달인지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 생년월일 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n122", "122", "p_purple_s"

DMN = "https://doi.org/10.1287/mnsc.2014.1901"
ROS = "https://doi.org/10.1001/archpsyc.1984.01790120076010"
head = ["<b>12월 주말마다 약속이 잡혀 있죠? 동지 전 2주가 약속을 줄이기 좋은 때예요.</b>",
        "동지까지 14일, 다시 볼 사람과의 약속 세 개만 고르고 나머지는 1월로 미뤄요."]
head2 = ["· 연말 약속이 많을수록 지치는 이유", "· 2026년 12월이 사주로 유독 바쁜 이유", "· 동지 전 2주 동안 할 한 가지"]
intro = ["동지 2주 전 약속 정리는 12월 주말마다 약속이 잡혀 있는 직장인이 22일 전에 갈 약속과 미룰 약속을 나누는 일이에요. 새해 계획과 다른 건 1월이 아니라 동지 전에 끝낸다는 점이에요.",
         "2026년 12월 8일 기준, 한국천문연구원 절기 날짜로 썼어요. 올해 동지는 12월 22일 화요일, 밤이 가장 긴 날이에요. 오늘부터 딱 2주가 남았어요.",
         "약속을 다 지키고 1월을 몸살로 시작하는 것보다, 지금 고르는 쪽이 덜 아파요."]
toc_q = ["왜 12월은 약속이 많을수록 지칠까요?", "동지 2주 전, 올해 12월은 사주로 어떤 달일까요?",
         "동지가 왜 새로 시작하기 좋은 날일까요?", "오늘 할 한 가지는 뭘까요?"]
sec1 = P("<b>약속 수보다 해가 짧아진 게 먼저예요. 퇴근길이 깜깜한 달에 약속까지 겹치니 몸이 먼저 지쳐요.</b>") + "[[A]]" + \
       P("단톡방에 송년회 날짜 투표가 세 개째 올라와요. 회사 송년회는 수요일, 대학 동기는 금요일, 고등학교 친구들은 크리스마스 전 토요일이에요.",
         "수요일 밤 11시에 집에 들어와 씻지도 못하고 누우면, 토요일 오후는 낮잠으로 지나가요. 오후 5시 15분쯤이면 해가 지니까 퇴근하는 순간 벌써 밤이고요.",
         "그런데도 빠지면 서운해할 얼굴이 먼저 떠올라서 투표엔 또 손을 들어요.") + \
       P("아래 중에 몇 개나 해당하는지 세어 보세요.",
         "1. 12월 주말 중 비어 있는 날이 하루도 없어요",
         "2. 약속 전날 밤마다 취소 문자를 썼다 지운 적이 있어요",
         "3. 단톡방 알림을 꺼 두고 싶은 날이 일주일에 두 번 넘어요") + \
       P("두 개 넘게 해당하면, 약속을 더 버티는 것보다 지금 덜어내는 게 먼저예요. 12월은 연말이라 바쁜 달이지만, 올해는 사주로 봐도 일정이 자꾸 흔들리는 달이에요.")
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>날짜</b></td><td {TD};text-align:center"><b>절기와 달</b></td><td {TD};text-align:center"><b>생기기 쉬운 일</b></td><td {TD};text-align:center"><b>할 일</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c_}</td><td {TD}">{d}</td></tr>' for a, b, c_, d in [
             ("12월 8일~21일", "대설 지나 경자월 앞 절반", "약속이 몰리고 날짜가 자꾸 바뀜", "내년에도 다시 볼 사람과의 약속 세 개만 고르고 나머지는 1월로 미루기"),
             ("12월 22일 화요일", "동지, 밤이 가장 긴 날", "한 해를 돌아보는 마음이 커지고 연락하고 싶은 사람이 떠오름", "내년에 잡을 것 한 줄 쓰기"),
             ("12월 23일~1월 4일", "경자월 뒤 절반", "송년회와 연휴가 겹쳐 몸이 지침", "약속 없는 저녁 이틀을 캘린더에 먼저 막아 두기"),
             ("2027년 2월 4일", "입춘, 정미년 시작", "사주로 보는 새해가 열림", "동지에 쓴 한 줄 다시 보기")])
         + '</tbody></table>' + BL)
sec2 = P("<b>해와 달이 정면으로 부딪히는 달이에요. 잡아 둔 약속이 엎어지고 날짜가 바뀌기 쉬워요.</b>") + "[[B]]" + \
       P("자오선은 사주·점성술·수비학·자미두수·당사주·하락이수, 여섯 운명학을 겹쳐 보고 같은 말이 나오는 달부터 짚어요. 여기서는 사주와 수비학 두 가지만 펼쳐 볼게요.") + \
       P("사주는 절기로 달을 나눠요. 올해 12월 7일 대설부터 내년 1월 5일 소한 전까지가 경자월이에요. 그런데 올해는 병오년이에요.",
         "해의 글자 오(午)와 달의 글자 자(子)는 정반대 자리라, 사주에선 이걸 자오충이라고 불러요. 이런 달엔 이동이 늘고, 정해 둔 일정이 뒤집히기 쉽다고 봐요. 자오선이라는 이름도 이 두 글자에서 왔어요.") + \
       P("수비학으로 보면 2026년은 2+0+2+6=10, 1+0=1이에요. 여기에 12월의 12를 더하면 13, 1+3=4가 나와요. 4는 벌인 일을 줄이고 기반을 다지는 수예요.",
         "사주는 일정이 흔들린다고 하고, 숫자는 덜어내라고 해요. 두 쪽이 같은 말을 하는 셈이에요. 둘이 겹치는 곳이 이번 12월에 할 일이에요. 약속을 늘리는 달이 아니라 줄이는 달이에요.") + \
       TABLE + \
       P("지킬 약속은 내년에도 다시 볼 사람과의 약속 세 개예요. 의리로만 가는 자리는 이번엔 빠져도 괜찮아요. 부딪히는 달에 모든 약속을 지키려고 하면 날짜를 바꾸는 연락만 늘어나요.") + MID
sec3 = P("<b>날짜에 이름이 붙은 날, 사람은 새로 시작하기가 쉬워져요. 동지는 옛날부터 작은 설이라 불린 날이에요.</b>") + "[[C]]" + \
       P(f"<a href=\"{DMN}\">2014년 다이와 밀크먼, 리스 연구</a>를 보면 새해 첫날이나 생일, 월요일처럼 구분이 되는 날 뒤에 '다이어트' 검색과 헬스장 방문, 목표를 지키겠다는 서약이 늘었어요.",
         "날짜가 바뀌는 순간 지난 실수가 지난 칸으로 넘어가는 거예요. 1월 1일만 그런 날이 아니에요. 팥죽을 먹으며 한 살 더 먹는다고 하던 동지도 그런 날이에요.") + \
       P(f"해가 짧아지는 겨울마다 기분이 처지고 잠이 늘어나는 사람들은 <a href=\"{ROS}\">1984년 로젠탈 연구</a>에서 처음 묶여 보고됐어요.",
         "연구진은 해가 짧아져 낮에 빛을 받는 시간이 줄면, 몸의 하루 리듬이 뒤로 밀려서 그렇다고 봤어요.",
         "동지는 짧아지던 낮이 다시 길어지기 시작하는 날이에요. 그러니 동지를 기준일로 정해 두고, 약속은 그 전 2주 동안 덜어내면 돼요.")
sec4 = P("<b>다 챙기고 싶은 마음, 알아요. 빠지면 서운해할 얼굴이 몇 명 떠오르는 것도요. 그래도 이번 달엔 다 가지 않아도 돼요.</b>") + \
       P("오늘 밤 캘린더를 열어 12월 약속 중 세 개에만 별표를 치세요. 별표 없는 약속 하나는 오늘 안에 \"이번엔 못 가고, 1월에 따로 보자\"고 짧게 보내세요.",
         "미루는 연락은 길게 쓰지 말고 그날 안에 보내세요. 날짜를 새로 잡아 주면 상대도 덜 서운해해요.",
         "동지 날 밤엔 팥죽 한 그릇 앞에서 내년에 잡을 것 한 줄만 적어 두세요. 입춘에 그 한 줄을 다시 꺼내 보면 돼요.",
         "올해 남은 2주는 많이 만나는 것보다 덜 지치는 쪽을 고르세요. 그래야 1월에 만날 사람을 웃으며 만나요.")
tail = P("지금 남은 12월 약속이 몇 개인지, 댓글에 숫자로만 남겨 주세요.") + \
       '<p><b>👇 2027년 재물운에서 돈이 새는 달도 미리 보고 싶다면, 2027년 재물운 돈 새는 달, 월급이 사흘 만에 바닥나는 이유</b></p>'
secs = [sec1, sec2, sec3, sec4]

# ───────── 그림(시안 dongji_imgs.py 와 같은 코드, 정식 저장)
def _star(cv, x, y, R, col):
    pts = []
    for k in range(10):
        r = R if k % 2 == 0 else R * 0.45
        a = math.radians(-90 + 36 * k)
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    _tri(cv, pts, col)

def agenda(name, c, head, rows, top_note="", foot="", typ="calendar"):
    """rows = [(날짜, 요일, 약속, 보조글, 표시)] 표시 None|'star'|'cut'|'day' — 등록 종류 typ(그림1 calendar · 그림3 checklist, K-131 같은 도식 두 번 피함)"""
    top = 170 + (90 if top_note else 0); rh = 150; gap = 22
    H_ = int(top + len(rows) * (rh + gap) + (110 if foot else 40)); cv = Cv(H_, c.bg); B._head(cv, c, head)
    if top_note:
        cv.rr([X0, 150, X0 + cv.tw(top_note, XB, 44) + 60, 220], 35, fill=c.acc)
        cv.text(X0 + 30, 185, top_note, XB, 44, c.pillfg, "lm")
    y = top
    for d, wd, t, s, mk in rows:
        day = mk == "day"
        cv.rr([X0, y, RT - 10, y + rh], 30, fill=c.acc if day else _soft(c))
        fg = c.pillfg if day else c.fg; sub = c.pillfg if day else c.gray
        cv.text(X0 + 40, y + 58, d, XB, 52, fg, "lm")
        cv.text(X0 + 40, y + 112, wd, SB, 42, sub, "lm")
        tx = X0 + 260
        cv.text(tx, y + (52 if s else rh / 2), t, XB, 48, fg, "lm")
        if s: cv.text(tx, y + 108, s, SB, 42, sub, "lm")
        if mk == "star":
            _star(cv, RT - 90, y + rh / 2, 44, c.acc)
        elif mk == "cut":
            w_ = cv.tw(t, XB, 48)
            cv.line(tx - 6, y + 74, tx + w_ + 6, y + 74, c.fg, 7)
            p = "1월로"; pw = cv.tw(p, XB, 44) + 50
            cv.rr([RT - 40 - pw, y + rh / 2 - 34, RT - 40, y + rh / 2 + 34], 34, outline=c.fg, w=BOX)
            cv.text(RT - 40 - pw / 2, y + rh / 2, p, XB, 44, c.fg, "mm")
        y += rh + gap
    if foot: cv.text(X0, H_ - 60, foot, SB, cv.fit(foot, SB, 42, W, 42), c.gray, "lm")
    DG._done(cv, c, name, typ)

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "물", "kick": "동지 2주 전", "hook": ["연말 약속", "줄일 날은 언제?"], "sub": "올해 동지 12월 22일, 2주 남았어요",
                                "items": ["약속 세 개", "자오충", "새 출발"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"A": "zs_dongji2026_s1.jpg", "B": "zs_dongji2026_s2.jpg", "C": "zs_dongji2026_s3.jpg"}
    if not _have(nm["A"]):
        agenda(nm["A"], c, "12월 약속이 줄줄이 잡혔어요", [
            ("12.9", "수요일", "회사 송년회", "밤 11시에 집 도착", None),
            ("12.11", "금요일", "대학 동기 모임", "단톡방 투표 세 번째", None),
            ("12.16", "수요일", "거래처 송년회", "", None),
            ("12.19", "토요일", "고등학교 친구들", "크리스마스 전 모임", None),
        ], foot="퇴근하면 벌써 깜깜한데, 약속은 주마다 잡혀 있어요")
    if not _have(nm["B"]):
        DG.wheel(nm["B"], c, "말의 해, 쥐의 달이 마주 봐요", [(0, 6, "thick")], hi=(0, 6),
                 legend=[("hi", "2026 병오년은 말, 12월 경자월은 쥐"), ("thick", "정반대 자리라 부딪혀요(자오충)")],
                 note="경자월 = 12월 7일 대설부터 1월 5일 소한 전까지")
    if not _have(nm["C"]):
        agenda(nm["C"], c, "동지 전 2주, 이렇게 골라요", [
            ("12.9", "수요일", "회사 송년회", "갈 약속", "star"),
            ("12.11", "금요일", "대학 동기 모임", "갈 약속", "star"),
            ("12.16", "수요일", "거래처 송년회", "", "cut"),
            ("12.19", "토요일", "고등학교 친구들", "갈 약속", "star"),
            ("12.22", "화요일", "동지", "내년에 잡을 것 한 줄 쓰기", "day"),
        ], top_note="12월 8일 ~ 22일", foot="미루는 연락은 그날 안에, 짧게 보내요", typ="checklist")
    import fullbleed as FBL
    plan_p = os.path.join(HERE, "fullbleed_plan.json"); plan = json.load(open(plan_p, encoding="utf-8")) if os.path.exists(plan_p) else {}
    rows = []
    for pos, k in enumerate("ABC", 1):
        f = nm[k][:-4] + "f.jpg"
        if not _have(f):
            r, why = FBL.convert(nm[k], [os.path.join(HERE, "img"), os.path.join(HERE, "img", "m1280")])
            if not r: print("fullbleed 건너뜀", nm[k], why); made.append(nm[k]); continue
        rows.append({"pos": pos, "old": nm[k], "new": f}); made.append(nm[k]); nm[k] = f
        reg_ = json.load(open(DG.REG, encoding="utf-8")); reg_[f] = reg_[rows[-1]["old"]]; json.dump(dict(sorted(reg_.items())), open(DG.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    plan[PID] = rows; json.dump(plan, open(plan_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    made += [v for v in nm.values() if v not in made]
    alt = {"A": "12월 약속이 줄줄이 잡힌 캘린더. 수요일 회사 송년회, 금요일 대학 동기 모임, 수요일 거래처 송년회, 토요일 고등학교 친구들",
           "B": "12띠 원에서 2026 병오년의 말과 12월 경자월의 쥐가 정반대 자리에서 부딪히는 자오충 도식",
           "C": "12월 8일부터 22일까지 약속 목록. 갈 약속 세 개에 별표, 거래처 송년회는 줄을 긋고 1월로, 22일 동지엔 내년에 잡을 것 한 줄 쓰기"}
    body = P(*head) + P(*head2) + P(*intro)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "ABC": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "치료", "진단", "반드시", "무조건", "%") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    assert not re.search(r"(?<![동씻])지도", re.sub(r"<[^>]+>", " ", body)), "지도"   # '동지도·씻지도'는 낱말 지도가 아님
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = "동지 2주 전, 연말 약속 줄일 날은 언제일까요?"
TAGS = ["동지", "2026동지", "동짓날", "동지팥죽", "연말약속", "송년회", "자오충", "경자월", "12월사주", "자오선"]
REL = {"id": "n115", "title": "2027년 재물운 돈 새는 달, 월급이 사흘 만에 바닥나는 이유",
       "phrase": "2027년 재물운에서 돈이 새는 달도 미리 보고 싶다면, 2027년 재물운 돈 새는 달, 월급이 사흘 만에 바닥나는 이유",
       "url": "https://blog.naver.com/zaoseon/224499457155"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get("plan_동지") or {}).get("씨앗") or {}
INTENT = {"keywords": ["동지", "2026동지", "동짓날", "동지팥죽", "동지운세"],
          "keyword_src": "kw_volume.json plan_동지 씨앗(12/06 20:43)",
          "intent": "내 상황이 맞나", "intent_note": "12월 약속이 많아 지친 이유, 2026년 12월 자오충, 동지 새 출발, 오늘 별표 세 개",
          "first3": "12월 주말마다 약속이 잡혀 있죠? 동지 전 2주가 약속을 줄이기 좋은 때예요. 동지까지 14일, 다시 볼 사람과의 약속 세 개만 고르고 나머지는 1월로 미뤄요.",
          "answer_keys": ["동지 전 2주가 약속을 줄이기 좋은 때", "약속 세 개만 고르고", "나머지는 1월로 미뤄요"],
          "community_q": [], "order": toc_q,
          "images": ["상황 카드(calendar)", "자오충 도식(wheel)", "동지 전 2주 고르기 화면(checklist)"],
          "related": "n115", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2026-12-08T20:00:00", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="절기 이야기", done=False, kw_vol=KW_VOL,
                    k131="n122 12/08(대표 판정문 OWNER_DECISION_ZAOSEON_DONGJI_QUEUE_20261208)", source="build_naver_122.py (kcos-motion 검수 원고 dongji2026_final)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
