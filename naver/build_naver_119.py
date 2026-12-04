"""네이버 n119: 월요병 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n35 → n119, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물넷째 줄).
- 왜: 노출 안 되는 옛 글 n35(월요병이 유독 심한 이유, 출근길 마음이 무거울 때)를 새 글로. n35는 건드리지 않는다(K-147·K-178).
- 검색어: n119 씨앗(월요병·월요병극복·일요일밤·출근하기싫을때·월요일출근) 12/04 요청, kw-volume 결과로 kw_vol 채움. 월요병 1,160은 n118 결과(12/03)로 이미 확인.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(먹힌 공식: 자가진단 '몇 개 해당돼요?' · 실험 수치 대비 제목 금지 · TR-26~31).
- 다르게 쓴 것(K-151): n35의 한 줄 요약·자미두수 명궁·신궁·관록궁·일간 오행 리듬·당사주·하락이수·Sonnentag & Fritz 2007 대신
  Stone·Schneider·Harter 2012 「Day-of-week mood patterns in the United States: On the existence of 'Blue Monday', 'Thank God it's Friday' and weekend effects」
  J. Positive Psychology 7(4), doi 10.1080/17439760.2012.691980 (초록·갤럽 해설 확인 12/04: 미국 전화 조사 34만 명, 월요일 기분은 주말보다 낮지만 화·수·목과 다르지 않음,
  금요일·주말이 확 좋아짐, 'Blue Monday' 근거는 적음),
  Masicampo·Baumeister 2011 「Consider it done! Plan making can eliminate the cognitive effects of unfulfilled goals」 JPSP 101:667-683
  (저자 누리집 원문 PDF 확인 12/04: 연구 1 대학생 69명, 며칠 안에 할 중요한 일 두 가지를 떠올림 → 언제·어디서·어떻게 할지 쓴 무리는 읽기 중 딴생각에 빠진 사람이
  약 절반(65.2%→33.3%), 끼어드는 생각 점수는 일을 끝낸 무리와 같아짐 · 연구 5A·5B 불안은 그대로 → 본문에서 기분·불안이 나아진다고 말하지 않음),
  사주 = 정관(정해진 규칙·자리를 지키는 글자)과 상관(내 방식대로 말하고 바꾸는 글자), 상관이 정관을 침(상관견관), 예시 같은 날 두 시
  (1991.9.2 아침 7시 乙亥 일간 시 庚 정관 / 저녁 7시 시 丙 상관, engine assert).
  그림 compare(요일 조사)·checklist(자가진단)·compare(사주). 표 1개(상황 | 하던 대로 | 이렇게 바꿔서). 연결글 → n45(무기력, 퇴근 후 아무것도 하기 싫은 이유, 노출 '예' 12/03).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_119.py"""
import os, sys, json, re, html, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
os.chdir(HERE)
import cover_v3 as V, make_page as MP, diagrams_k131 as DG, diagrams_k131b as DGB, diagrams_k131c as DGC
SITE = os.environ.get("SITE", "/home/claude/zaoseon-site")
RAW = "https://raw.githubusercontent.com/zaoseon/sns-images/main/naver/img/"
BL = "<p>&nbsp;</p>"
def P(*ls): return "".join(f"<p>{l}</p>" for l in ls) + BL
def IMG(name, alt): return f'<p><img src="{RAW}{name}" alt="{html.escape(alt, quote=True)}"></p>' + BL
def H(t): return f"<p><b>{t}</b></p>"
MID = ('<table style="width:100%;max-width:440px;margin:0 auto;border-collapse:collapse"><tbody>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 정관·상관이 어디 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1991 . 09 . 02 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n119", "119", "dg_gold_s"   # 예시 일간 乙 = 나무 판 묶음(EL_SET 나무 · g_ivory_s 는 checklist 대비 막음 · k_neon_s n116). n118 p_black_s · n117 y_black_s · n116 k_neon_s 와 다른 판(dg_gold_s 마지막 n112)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1991, 9, 2, 7))["팔자"]
assert A == {"년주": "辛未", "월주": "丙申", "일주": "乙亥", "시주": "庚辰"}, A
assert E.ten_god("乙", A["시주"][0]) == "정관"
assert E.compute_saju(D.datetime(1991, 9, 2, 8, 50))["팔자"] == A                 # 같은 辰시 안
B = E.compute_saju(D.datetime(1991, 9, 2, 19))["팔자"]
assert B == {"년주": "辛未", "월주": "丙申", "일주": "乙亥", "시주": "丙戌"}, B
assert E.ten_god("乙", B["시주"][0]) == "상관"
assert E.compute_saju(D.datetime(1991, 9, 2, 20, 50))["팔자"] == B                 # 같은 戌시 안
print("예시 A 乙亥 일간 · 시 庚 정관 / 예시 B 같은 날 저녁 7시 · 시 丙 상관 확인")

# ───────── 본문 (n35 문장을 옮기지 않았다)
STO = "https://doi.org/10.1080/17439760.2012.691980"                               # Stone 외 2012 J Positive Psychology
MAS = "https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf"             # Masicampo & Baumeister 2011 JPSP 원문
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
KW = "월요병"
head = ["<b>일요일 저녁 7시, 예능 엔딩 음악이 나오면 가슴부터 내려앉아요.</b>",
        f"{KW}은 월요일 그 자체보다, 주말 동안 내려놨던 일이 한꺼번에 머리로 돌아오는 무게예요. 그래서 출근은 내일인데 무거운 건 오늘 밤부터예요.",
        "요일마다 기분을 잰 큰 조사와, 금요일에 세 줄만 써 두게 한 실험을 같이 봐요."]
toc_q = [f"{KW}은 정말 월요일이 제일 힘들어서 생길까요?", "일요일 밤엔 왜 일 생각이 자꾸 끼어들어요?", "내 일요일 저녁은 몇 개 해당돼요?",
         "사주로 보면 누가 월요일 아침을 더 무겁게 느낄까요?", "금요일 퇴근 전에 뭘 써 두면 돼요?", "자주 묻는 질문"]
sec1 = P("<b>아니에요. 월요일 기분은 화·수·목과 거의 같았어요. 주말이 너무 좋아서 떨어지는 폭이 커 보일 뿐이에요.</b>",
         "미국 스톤 연구진은 34만 명에게 전화로 어제 기분을 물어 요일별로 나눠 봤어요.") + "[[S]]" + \
       P(f"<a href=\"{STO}\">스톤 팀(2012)</a>의 결과에서 기분이 확 좋아진 날은 금요일과 주말이었어요. 월요일만 유독 바닥인 모습은 거의 보이지 않았고요.",
         "그러니 월요일이 미운 게 아니라, 금요일 저녁부터 올라갔던 기분이 일요일 밤에 한 번에 내려오는 거예요.")
sec2 = P("<b>끝내지 못한 일은 '언제 할지'가 정해질 때까지 머릿속에서 계속 손을 들어요.</b>",
         "금요일에 덮어 둔 보고서, 답 못 한 메일 하나가 일요일 저녁에 차례로 떠올라요.",
         f"<a href=\"{MAS}\">마시캄포·바우마이스터(2011)</a>는 대학생들에게 며칠 안에 해야 할 중요한 일 두 가지를 떠올리게 한 뒤 소설 몇 쪽을 읽게 했어요.",
         "그 일을 언제, 어디서, 어떻게 할지 적어 둔 사람들은 책을 읽다가 딴생각으로 새는 사람이 절반쯤으로 줄었어요. 일은 아직 하나도 안 했는데도요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 금요일에 세 줄을 써 둘 때예요.</b>",
         "① 일요일 오후 4시쯤부터 남은 주말 시간을 계산해요.",
         "② 누워서 월요일 아침에 열 메일 순서를 미리 짜요.",
         "③ 금요일에 남긴 일이 이름만 떠오르고, 언제 할지는 안 정해져 있어요.") + "[[K]]" + \
       P("셋 다 일을 못 해서 생기는 게 아니에요. 할 일에 날짜와 자리가 없으니 쉬는 시간에 그 일이 대신 찾아오는 거예요.")
sec4 = P(f"<b>사주에서 정해진 규칙과 자리를 지키는 글자를 정관, 내 방식대로 말하고 바꾸는 글자를 상관이라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "정관이 겉에 있으면 월요일 일정표가 다 짜여 있어야 마음이 놓여요. 해야 할 일이 흐릿하면 그 빈칸을 일요일 밤에 혼자 채우느라 늦게 자요.",
         "상관이 겉에 있으면 남이 짜 준 순서대로 돌아가는 월요일 아침이 답답해요. 옛 풀이에서 상관은 정관을 치는 글자라, 정해진 틀에 들어가는 첫날이 가장 버겁다고 봐요.") + "[[C]]" + \
       P("🔎 1991년 9월 2일 아침 7시생은 辛未·丙申·乙亥·庚辰이에요. 을(乙) 일간 기준으로 시 자리에 정관 庚이 보여요.",
         "같은 날 저녁 7시생은 辛未·丙申·乙亥·丙戌로, 시 자리가 상관 丙으로 바뀌어요. 정관이면 금요일에 월요일 순서까지 정해 두고, 상관이면 월요일 첫 일 하나만 내 방식으로 고르세요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>이렇게 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("금요일 퇴근 10분 전", "노트북 바로 닫기", "남은 일 하나에 언제·어디서·어떻게 세 줄"),
             ("일요일 저녁 일이 떠오를 때", "메일함 열어 보기", "세 줄 메모만 다시 읽고 닫기"),
             ("월요일 아침 9시", "메일부터 하나씩 열기", "메모 첫 줄에 적은 일부터 시작"),
             ("세 줄이 길어질 때", "할 일 열 개 다 적기", "제일 걸리는 일 하나만 적기")])
         + '</tbody></table>' + BL)
sec5 = P("<b>제일 마음에 걸리는 일 하나를 골라 언제, 어디서, 어떻게 할지 세 줄로 적고 퇴근하세요.</b>",
         "실험 속 사람들도 거창한 계획표를 짠 게 아니에요. 일마다 언제·어디서·어떻게만 적었어요. '월요일 10시, 내 자리에서, 표부터 채운다'처럼요.") + TABLE + \
       P(f"주말을 지키려면 금요일에 일을 끝내는 것보다, 남긴 일에 자리를 정해 주는 게 먼저예요. 그러면 {KW}이 일요일 저녁까지 내려오는 날이 줄어요.",
         "이번 금요일엔 퇴근 10분 전에 '세 줄' 알람 하나만 맞춰 보세요.")
sec6 = P("<b>Q. 금요일에 못 썼으면 어떻게 해요?</b>",
         "A. 일요일 저녁에 써도 돼요. 실험에서도 적고 난 바로 뒤부터 딴생각이 줄었어요.") + \
       P("<b>Q. 화요일도 수요일도 똑같이 무거우면요?</b>",
         "A. 스톤 팀 조사에서도 평일 기분은 서로 비슷했어요. 그럴 땐 요일보다 일의 양이나 같이 일하는 사람 쪽을 먼저 적어 보세요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 월요일 퇴근길부터 무기력하다면, 무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "나무", "kick": KW, "hook": ["일요일 밤 일 생각", "금요일 세 줄로 끝내기"], "sub": "34만 명 요일 조사와 사주 정관·상관",
                                "items": ["몇 개 해당", "금요일 세 줄", "정관·상관"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "월요일만 유독 나쁘진 않았어요", ("월요일", "화·수·목"),
                    [("평일끼리 견주면", "거의 같아요", "거의 같아요"), ("금요일과 견주면", "낮아요", "낮아요"),
                     ("주말과 견주면", "낮아요", "낮아요")],
                    "스톤 팀 2012 · 미국 34만 명 전화 조사 · 어제 기분", hi=0)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 일요일 저녁은 몇 개 해당돼요?", [("남은 주말 계산하기", "오후 4시부터 시계 보기"),
                                                         ("메일 순서 미리 짜기", "누워서 월요일 아침 연습"),
                                                         ("언제 할지 모르는 일", "이름만 떠오르는 숙제")], note="2개 이상이면 금요일에 세 줄 적기")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("틀이 있어야 편한 형", "내 방식이 편한 형"),
                    [("예시", "1991.9.2 아침 7시", "1991.9.2 저녁 7시"), ("일간", "을 일간", "을 일간"),
                     ("시 자리", "정관 경금", "상관 병화"), ("월요일 아침", "빈칸이 불안해요", "정해진 순서가 답답해요"),
                     ("금요일에 할 것", "월요일 순서까지 적기", "첫 일 하나만 고르기")],
                    "만세력 계산값 · 정관은 규칙과 자리를 지키는 글자, 상관은 내 방식대로 바꾸는 글자", hi=0)
    import fullbleed as FBL
    plan_p = os.path.join(HERE, "fullbleed_plan.json"); plan = json.load(open(plan_p, encoding="utf-8")) if os.path.exists(plan_p) else {}
    rows = []
    for pos, k in enumerate("SKC", 1):
        f = nm[k][:-4] + "f.jpg"
        if not _have(f):
            r, why = FBL.convert(nm[k], [os.path.join(HERE, "img"), os.path.join(HERE, "img", "m1280")])
            if not r: print("fullbleed 건너뜀", nm[k], why); made.append(nm[k]); continue
        rows.append({"pos": pos, "old": nm[k], "new": f}); made.append(nm[k]); nm[k] = f
        reg_ = json.load(open(DG.REG, encoding="utf-8")); reg_[f] = reg_[rows[-1]["old"]]; json.dump(dict(sorted(reg_.items())), open(DG.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    plan[PID] = rows; json.dump(plan, open(plan_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    made += [v for v in nm.values() if v not in made]
    alt = {"S": "요일별 기분 조사 비교 표. 월요일 기분은 화요일·수요일·목요일과 거의 같고, 금요일과 주말보다는 둘 다 낮았어요",
           "K": "일요일 저녁 월요병 자가진단 세 칸. 남은 주말 계산하기, 월요일 메일 순서 미리 짜기, 언제 할지 모르는 일. 2개 이상이면 금요일에 세 줄을 적어요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1991년 9월 2일 아침 7시생은 시 자리가 정관, 저녁 7시생은 상관이에요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹치나요", "세 풀이", "자미두수", "명궁", "신궁", "관록궁", "당사주", "하락이수", "심리적 분리", "Sonnentag", "첫 15분", "7번",
              "총정리", "기운", "흐름", "에너지", "여유", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ",
              "치료", "진단", "우울", "불면") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N119_TITLE", "월요병 심한 이유, 일요일 밤 일 생각을 금요일 3줄로 끝내기")
TAGS = ["월요병", "월요병극복", "일요일밤", "출근하기싫을때", "월요일출근", "정관", "상관", "십성", "금요일퇴근", "자오선"]
REL = {"id": "n45", "title": "무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지",
       "phrase": "월요일 퇴근길부터 무기력하다면, 무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지",
       "url": "https://blog.naver.com/zaoseon/224474813836"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["월요병", "월요병극복", "일요일밤", "출근하기싫을때", "월요일출근"],
          "keyword_src": "n119 씨앗 요청(12/04) · kw-volume 결과로 채움 · 월요병 1,160(n118 결과 12/03)",
          "intent": "이유와 방법을 알고 싶다", "intent_note": "월요병이 정말 월요일 문제인지, 일요일 밤에 일 생각이 끼어드는 이유, 일요일 저녁 자가진단, 사주로 보는 정관·상관, 금요일 세 줄 적는 법",
          "first3": "일요일 저녁 7시, 예능 엔딩 음악이 나오면 가슴부터 내려앉아요. 월요병은 주말 동안 내려놨던 일이 한꺼번에 머리로 돌아오는 무게예요.",
          "answer_keys": ["월요일 기분은 화·수·목과 거의 같고 금요일·주말이 좋을 뿐", "끝내지 못한 일은 언제 할지 정해질 때까지 떠오름", "자가진단 3개 중 2개 이상", "정관은 틀이 있어야 편하고 상관은 내 방식이 편함", "금요일 퇴근 전 남은 일 하나에 언제·어디서·어떻게 세 줄"],
          "community_q": [], "order": toc_q,
          "images": ["요일별 기분 조사 비교(compare)", "일요일 저녁 자가진단(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n45", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-20T08:00:00", dt_tbd="CT가 정함(재발행 일정 'n35 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n119 12/04(K-151 새 글, n35 다시 쓰기)", source="build_naver_119.py (n35 → n119 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
