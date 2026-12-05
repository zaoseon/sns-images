"""네이버 n120: 호기심 많은 사람 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n25 → n120, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물다섯째 줄).
- 왜: 노출 안 되는 옛 글 n25(배우는 게 취미인 사람, 호기심 많은 사람의 마음)를 새 글로. n25는 건드리지 않는다(K-147·K-178).
- 검색어: n120 씨앗(호기심·호기심많은사람·배우는게취미·편인·정인) 12/05 요청, kw-volume 결과로 kw_vol 채움.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(먹힌 공식: 자가진단 '몇 개 해당돼요?' · 실험 수치 대비 제목 금지 · TR-26~31).
- 다르게 쓴 것(K-151): n25의 한 줄 요약·갑목/을목 일간·쌍둥이/사수자리·수비학 3·5·천문성·아이엔가 잼 실험 대신
  Gruber·Gelman·Ranganath 2014 「States of curiosity modulate hippocampus-dependent learning via the dopaminergic circuit」
  Neuron 84(2):486-496, doi 10.1016/j.neuron.2014.08.060 (PMC4252494 본문 확인 12/05: 퀴즈 문제 뒤 답까지 14초 기다림, 기다리는 중간에
  상관없는 얼굴 사진 · 많이 궁금했던 문제의 답과 그때 본 얼굴을 더 잘 기억 · 하루 뒤 시험에서도 답 기억 차이 남음, 얼굴 효과는 작음 → 본문 '조금 더'),
  Kashdan 외 2018 「The five-dimensional curiosity scale: Capturing the bandwidth of curiosity and identifying four unique subgroups of curious people」
  J. Research in Personality 73:130-149 (다섯 갈래 이름·뜻 확인 12/05: joyous exploration = 새 정보 자체가 즐거움 · deprivation sensitivity = 모르는 빈칸이
  답답해서 풀릴 때까지 매달림 · 그 밖 stress tolerance·social curiosity·thrill seeking. 숫자는 쓰지 않음),
  사주 = 인성(정인 = 하나를 차근차근 익히는 글자 · 편인 = 남들이 잘 안 하는 갈래로 먼저 눈이 가는 글자), 예시 같은 날 두 시
  (1995.4.16 아침 8시 丁丑 일간 시 甲 정인 / 아침 10시 시 乙 편인, engine assert).
  그림 compare(호기심 두 갈래)·checklist(몇 개 해당)·compare(사주). 표 1개(상황 | 하던 대로 | 이렇게 바꿔서). 연결글 → n58(십성 뜻 한눈에, 노출 '예').
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_120.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 정인·편인이 어디 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1995 . 04 . 16 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n120", "120", "m_soft_s"   # 예시 일간 丁 = 불 판 묶음(EL_SET 불). n119 dg_gold_s · n118 p_black_s · n117 y_black_s 와 다른 판(m_soft_s 마지막 n106, y_pink_s n113 · p_red_s n107)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1995, 4, 16, 8))["팔자"]
assert A == {"년주": "乙亥", "월주": "庚辰", "일주": "丁丑", "시주": "甲辰"}, A
assert E.ten_god("丁", A["시주"][0]) == "정인"
B = E.compute_saju(D.datetime(1995, 4, 16, 10))["팔자"]
assert B == {"년주": "乙亥", "월주": "庚辰", "일주": "丁丑", "시주": "乙巳"}, B
assert E.ten_god("丁", B["시주"][0]) == "편인"
print("예시 A 丁丑 일간 · 아침 8시 시 甲 정인 / 예시 B 같은 날 아침 10시 · 시 乙 편인 확인")

# ───────── 본문 (n25 문장을 옮기지 않았다)
GRU = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4252494/"                          # Gruber 외 2014 Neuron 원문(PMC)
KAS = ("https://www.researchgate.net/publication/321471978_The_Five-Dimensional_Curiosity_Scale_Capturing_the_bandwidth_of_curiosity_"
       "and_identifying_four_unique_subgroups_of_curious_people")                    # Kashdan 외 2018 J Res Pers 73:130-149
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
KW = "호기심 많은 사람"
head = ["<b>퇴근길에 또 새 강의를 결제했어요. 지난달 산 두 개는 아직 1강인데, 벌써 3개째예요.</b>",
        f"{KW}은 새로 알게 되는 순간 그 자체가 쉬는 시간인 사람이에요. 그래서 시작한 게 쌓이는 건 게을러서가 아니라, 배우는 맛을 남보다 빨리 느껴서예요.",
        "궁금할 때 머릿속에서 무슨 일이 생기는지 본 실험과, 호기심을 다섯 갈래로 나눈 연구를 같이 봐요."]
toc_q = [f"{KW}은 왜 배우면서 쉴까요?", "궁금할 때 배우면 정말 더 오래 남아요?", "내 호기심은 몇 개 해당돼요?",
         "사주로 보면 누가 새 강의를 더 자주 결제할까요?", "결제만 쌓이지 않게 하려면 어떻게 해요?", "자주 묻는 질문"]
sec1 = P("<b>궁금한 게 풀리는 순간이 그 사람한테는 상이라서예요. 남들이 드라마 한 편으로 쉬듯, 이 사람은 새 강의 목차를 넘기면서 쉬어요.</b>",
         f"<a href=\"{KAS}\">캐시던 연구진(2018)</a>은 호기심을 다섯 갈래로 나눴어요. 그중 새로 알게 되는 것 자체가 즐거운 갈래가 배우는 게 취미인 사람과 가장 닮았어요.") + "[[S]]" + \
       P("다른 한 갈래는 모르는 게 하나 걸리면 풀릴 때까지 답답해서 못 놓는 쪽이에요. 앞쪽은 이것저것 새로 열고, 뒤쪽은 하나를 끝까지 파요.")
sec2 = P("<b>네, 궁금한 상태에서는 답뿐 아니라 그 옆에 있던 것까지 더 잘 남았어요.</b>",
         f"<a href=\"{GRU}\">그루버 연구진(2014)</a>은 사람들에게 퀴즈 문제를 보여 주고 답이 나오기까지 14초를 기다리게 했어요. 기다리는 중간엔 퀴즈와 상관없는 낯선 얼굴 사진을 하나씩 끼워 넣었고요.",
         "많이 궁금했던 문제는 답을 더 잘 기억했고, 그때 스친 얼굴까지 조금 더 잘 알아봤어요. 하루 뒤에 다시 물었을 때도 궁금했던 문제의 답이 더 많이 남아 있었어요.",
         "그러니 새 강의를 결제하는 그 들뜬 순간에 첫 강을 듣는 게 남는 쪽이에요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 결제한 날 바로 30분을 쓸 때예요.</b>",
         "① 결제해 둔 강의 중 1강에서 멈춘 게 두 개가 넘어요.",
         "② 책을 사면 서문까지 읽고 다음 책을 찾아봐요.",
         "③ 뭘 배울지 고르는 시간이 배우는 시간보다 길어요.") + "[[K]]" + \
       P("의지가 약해서가 아니에요. 고르면서 궁금한 마음을 먼저 다 써 버려서, 막상 배우는 날엔 들뜬 마음이 식어 있는 거예요.")
sec4 = P(f"<b>사주에서 배우고 받아들이는 글자를 인성이라고 해요. 이게 정인과 편인 둘로 나뉘는데, 둘 다 십성 가운데 하나예요.</b>",
         "정인이 겉에 있으면 하나를 정해 처음부터 차근차근 익혀요. 자격증처럼 끝이 보이는 공부에서 힘이 나요.",
         "편인이 겉에 있으면 남들이 잘 안 하는 분야에 먼저 눈이 가요. 옛 풀이에선 한 우물보다 여러 갈래를 파는 글자라, 시작한 공부가 쌓이기 쉽다고 봐요.") + "[[C]]" + \
       P("🔎 1995년 4월 16일 아침 8시생은 乙亥·庚辰·丁丑·甲辰이에요. 정(丁) 일간 기준으로 시 자리에 정인 甲이 보여요.",
         "같은 날 아침 10시생은 乙亥·庚辰·丁丑·乙巳로, 시 자리가 편인 乙로 바뀌어요. 정인이면 지금 듣는 과정 하나를 끝까지 잡고, 편인이면 세 개 중 하나만 남기고 나머지는 보관함으로 놓아 두세요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>이렇게 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("새 강의가 눈에 띌 때", "바로 결제하고 닫기", "결제한 날 1강까지 듣기"),
             ("결제한 강의가 세 개일 때", "넷째 강의 찾아보기", "하나만 남기고 나머지는 보관함으로"),
             ("새 책을 샀을 때", "서문 읽고 다음 책 찾기", "제일 궁금한 장 하나부터 펴기"),
             ("배운 걸 남길 때", "새 필기 노트 사기", "오늘 안 것 한 줄을 메모장에")])
         + '</tbody></table>' + BL)
sec5 = P("<b>새로 배울 걸 결제한 날, 30분 안에 첫 강을 틀어 두세요. 궁금한 마음이 제일 큰 날이 바로 그날이에요.</b>",
         "그루버 연구진 실험에서도 궁금한 마음이 올라와 있을 때 들어온 게 더 오래 남았어요. 그 마음은 내일까지 기다려 주지 않으니, 결제 버튼과 1강 재생 버튼을 한자리에 두는 거예요.") + TABLE + \
       P(f"{KW}에게 필요한 건 배울 걸 줄이는 게 아니라, 궁금한 날을 놓치지 않는 거예요.")
sec6 = P("<b>Q. 이것저것 배우다 마는 게 문제인가요?</b>",
         "A. 아니에요. 넓게 알아 둔 게 나중에 서로 이어지기도 해요. 다만 지금 듣는 것 중 하나는 끝까지 가 보세요.") + \
       P("<b>Q. 요즘은 궁금한 게 하나도 없어요.</b>",
         "A. 질문 하나로 시작해 보세요. 실험도 문제부터 보여 주고 답을 기다리게 했어요. 오늘 본 뉴스에서 '이건 왜?' 하나만 적어 두세요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 정인·편인 말고 내 여덟 글자에 어떤 십성이 있는지 궁금하다면, 십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "불", "kick": "호기심", "hook": ["강의 결제만 3개째", "몇 개 해당돼요?"], "sub": "궁금할 때 배우면 남는 실험과 사주 정인·편인",
                                "items": ["몇 개 해당", "30분 규칙", "정인·편인"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "호기심도 갈래가 달라요", ("알면 즐거운 쪽", "모르면 답답한 쪽"),
                    [("움직이는 때", "새 걸 알게 될 때", "모르는 게 걸릴 때"), ("드는 마음", "배우는 게 즐거워요", "풀릴 때까지 답답해요"),
                     ("자주 하는 말", "이것도 재밌겠다", "이건 왜 이렇지?")],
                    "캐시던 연구진 2018 · 호기심 다섯 갈래 중 두 갈래", hi=0)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 호기심은 몇 개 해당돼요?", [("1강에서 멈춘 강의", "두 개가 넘어요"),
                                                         ("서문까지만 읽은 책", "읽고 나면 다음 책 찾기"),
                                                         ("고르는 시간이 더 길어요", "배우는 시간보다 오래")], note="2개 이상이면 결제한 날 30분")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 두 시간 차이로 갈려요", ("끝까지 익히는 형", "새 갈래부터 보는 형"),
                    [("예시", "1995.4.16 아침 8시", "1995.4.16 아침 10시"), ("일간", "정 일간", "정 일간"),
                     ("시 자리", "정인 갑목", "편인 을목"), ("힘이 나는 공부", "끝이 보이는 과정", "남들이 잘 안 하는 분야"),
                     ("이번 주에 할 것", "듣는 과정 하나 끝까지", "세 개 중 하나만 남기기")],
                    "만세력 계산값 · 정인은 차근차근 익히는 글자, 편인은 여러 갈래를 파는 글자", hi=0)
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
    alt = {"S": "호기심 두 갈래 비교 표. 새로 알면 즐거운 쪽은 새 걸 알게 될 때 움직이고, 모르면 답답한 쪽은 모르는 게 걸릴 때 풀릴 때까지 매달려요",
           "K": "호기심 몇 개 해당되는지 세는 세 칸. 1강에서 멈춘 강의, 서문까지만 읽은 책, 고르는 시간이 더 긴 경우. 2개 이상이면 결제한 날 30분을 써요",
           "C": "같은 날 두 시간 차이로 태어난 두 사주 비교 표. 1995년 4월 16일 아침 8시생은 시 자리가 정인, 아침 10시생은 편인이에요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹치나요", "세 풀이", "갑목", "을목", "쌍둥이", "사수", "천문성", "선택 과부하", "잼", "아이엔가",
              "총정리", "기운", "흐름", "에너지", "여유", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ",
              "치료", "진단", "작심삼일") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N120_TITLE", "호기심 많은 사람 특징, 강의 결제만 3개째면 몇 개 해당돼요?")
TAGS = ["호기심", "호기심많은사람", "배우는게취미", "자기계발", "새로운것배우기", "정인", "편인", "인성", "십성", "자오선"]
REL = {"id": "n58", "title": "십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표",
       "phrase": "정인·편인 말고 내 여덟 글자에 어떤 십성이 있는지 궁금하다면, 십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표",
       "url": "https://blog.naver.com/zaoseon/224468727235"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["호기심", "호기심많은사람", "배우는게취미", "편인", "정인"],
          "keyword_src": "n120 씨앗 요청(12/05) · kw-volume 결과로 채움",
          "intent": "이유와 방법을 알고 싶다", "intent_note": "호기심 많은 사람이 배우는 걸로 쉬는 이유, 궁금할 때 배우면 오래 남는지, 몇 개 해당되는지 세기, 사주로 보는 정인·편인, 결제만 쌓이지 않게 하는 법",
          "first3": "퇴근길에 또 새 강의를 결제했어요. 지난달 산 두 개는 아직 1강인데, 벌써 3개째예요. 호기심 많은 사람은 새로 알게 되는 순간 그 자체가 쉬는 시간인 사람이에요.",
          "answer_keys": ["새로 알게 되는 것 자체가 즐거운 갈래와 모르면 답답한 갈래", "궁금한 상태에서 본 것이 하루 뒤에도 더 남음", "세 가지 중 2개 이상", "정인은 하나를 끝까지, 편인은 여러 갈래", "결제한 날 30분 안에 첫 강"],
          "community_q": [], "order": toc_q,
          "images": ["호기심 두 갈래 비교(compare)", "몇 개 해당 세기(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n58", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-21T08:00:00", dt_tbd="CT가 정함(재발행 일정 'n25 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n120 12/05(K-151 새 글, n25 다시 쓰기)", source="build_naver_120.py (n25 → n120 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
