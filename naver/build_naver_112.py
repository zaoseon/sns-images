"""네이버 n112: 결정이 느린 사람 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n31 → n112, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 열아홉째 줄, 일정표 12/01 08:00 자리).
- 왜: 노출 안 되는 옛 글 n31(결정 속도가 다른 두 사람, 일단 하자 vs 한 번 더 생각)을 새 글로. n31은 건드리지 않는다(K-147·K-178).
- 검색어: n112 씨앗(결정장애·우유부단·선택장애·신중한성격·결정을못하는사람) 11/29 11:5x 요청, kw-volume 결과로 kw_vol 채움.
  '결정장애' 머리 키워드는 노출 '예' 글 n44(결정장애일까요?)가 맡고 있어 제목 핵심어는 '결정이 느린'으로 두고, n44를 연결글로 건다.
- 새 원칙(CLAUDE.md 0~1-3): 첫 줄은 장면, 정의는 첫 200자 안, 면책·출처 줄·설문지 코너·이모지 머리·목차 줄 없음, 링크는 말 속 낱말에.
- 다르게 쓴 것(K-151): n31의 한 줄 요약·세 풀이(불/물 일간·별자리·숫자 1·5와 2·7)·카너먼·기본적 귀인 오류·최인철 1999·여행 예약 장면 대신
  아이엔가·웰스·슈워츠 2006(Psychological Science 17(2):143-150, DOI 10.1111/j.1467-9280.2006.01677.x, 컬럼비아 원문 PDF 확인:
  11개 대학 졸업반 548명, 최고를 찾는 쪽 첫 연봉 4만 4,515달러 대 3만 7,085달러 = 20% 높음, 결과 만족은 더 낮고 과정 내내 더 비관·지침·불안·막막),
  사주 = 상관(먼저 꺼내 보는 글자)과 정관(기준·순서를 지키는 글자), 예시 같은 날 두 시(1993.4.3 오전 6시 甲寅 일간 시 丁 상관 / 오후 2시 시 辛 정관, engine assert).
  그림 compare(실험)·compare(사주)·checklist. 표 1개(상황 | 빠른 쪽 한마디 | 신중한 쪽 한마디). 연결글 → n44(노출 '예', 11/29 측정 1위).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_112.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 상관·정관이 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1993 . 04 . 03 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n112", "112", "dg_gold_s"   # 예시 일간 甲 = 나무 판 묶음(EL_SET 나무, g_ivory_s 는 checklist 대비 막음·k_neon_s n108·y_olive_s n111). n111 y_olive_s · n110 y_black_d · n109 p_purple_s · n108 k_neon_s 와 다른 판

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1993, 4, 3, 6))["팔자"]
assert A == {"년주": "癸酉", "월주": "乙卯", "일주": "甲寅", "시주": "丁卯"}, A
assert [E.ten_god("甲", A[k][0]) for k in ("년주", "월주", "시주")] == ["정인", "겁재", "상관"]
assert E.compute_saju(D.datetime(1993, 4, 3, 6, 50))["팔자"] == A                  # 같은 卯시 안
B = E.compute_saju(D.datetime(1993, 4, 3, 14))["팔자"]
assert B == {"년주": "癸酉", "월주": "乙卯", "일주": "甲寅", "시주": "辛未"}, B
assert [E.ten_god("甲", B[k][0]) for k in ("년주", "월주", "시주")] == ["정인", "겁재", "정관"]
assert E.compute_saju(D.datetime(1993, 4, 3, 14, 50))["팔자"] == B                 # 같은 未시 안
assert round(44515 / 37085, 2) == 1.2                                                # 논문 표 1: 4만 4,515달러 대 3만 7,085달러 = 20%
print("예시 A 甲寅 일간 · 시 丁 상관 / 예시 B 같은 날 오후 2시 · 시 辛 정관 · 548명·20% 확인")

# ───────── 본문 (n31 문장을 옮기지 않았다)
PDF = "https://business.columbia.edu/sites/default/files-efs/pubfiles/874/874.pdf"   # Iyengar·Wells·Schwartz 2006 원문
DOI = "https://doi.org/10.1111/j.1467-9280.2006.01677.x"                          # 같은 논문 학술지 주소
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                 # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
head = ["<b>노트북 하나 사려고 비교 탭을 열두 개 띄운 밤, 친구는 '그냥 이거 사' 한마디로 끝냈어요.</b>",
        "결정이 느린 사람은 우유부단한 사람이 아니에요. '이 정도면 됐어'보다 '더 나은 게 있을 텐데'가 먼저 떠오르는 사람이에요.",
        "졸업반 548명의 취업을 끝까지 따라가 보니, 끝까지 고른 쪽이 연봉은 20% 더 받고도 만족은 덜했어요."]
toc_q = ["결정이 빠른 사람과 느린 사람, 누가 맞을까요?", "끝까지 고르면 결과가 더 좋을까요?", "둘이 같이 정할 땐 어떻게 맞출까요?",
         "사주로 보면 누가 먼저 정할까요?", "고민이 길어질 땐 어떻게 끝낼까요?", "자주 묻는 질문"]
sec1 = P("<b>둘 다 맞아요. 멈추는 자리가 다를 뿐이에요.</b>",
         "빠른 사람은 마음속 기준 세 개가 채워지면 거기서 멈춰요. 느린 사람은 기준을 다 채운 뒤에도 '혹시 더 좋은 게 있으면 어떡하지' 하고 한 번 더 찾아요.",
         "그래서 같이 고르면 꼭 한 사람이 답답해져요. 한쪽은 '아직이야?', 다른 쪽은 '벌써?' 하면서요.")
sec2 = P("<b>결과는 좋아졌는데, 고르는 동안 마음이 훨씬 힘들었어요.</b>",
         f"미국 컬럼비아대 아이엔가 교수 팀은 11개 대학 졸업반 548명이 첫 직장을 고르는 과정을 몇 달에 걸쳐 따라갔어요. 늘 최고를 찾는 사람들은 <a href=\"{PDF}\">첫 연봉이 20% 높은 곳</a>에 들어갔어요. 평균 4만 4,515달러 대 3만 7,085달러였죠.") + "[[S]]" + \
       P(f"그런데 이 사람들이 <a href=\"{DOI}\">고른 직장에 더 불만</a>이었어요. 고르는 내내 불안하고 지친다는 답도 더 많았고요.",
         "더 나은 걸 찾는 힘이 결과를 끌어올린 거예요. 다만 끝까지 남는 '그때 다른 데 갔으면' 하는 마음이 그 기쁨을 갉아먹어요.")
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>빠른 쪽 한마디</b></td><td {TD};text-align:center"><b>신중한 쪽 한마디</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("여행 숙소 고를 때", "'금요일 밤까지만 보자'", "'후기 별점 4.5 넘는 곳만 볼게'"),
             ("큰 물건 살 때", "'세 개까지만 비교하자'", "'이 셋 중에서 하루만 더 볼게'"),
             ("회사에서 안을 정할 때", "'오늘은 방향만 정하자'", "'숫자는 내일까지 맞춰 올게'"),
             ("정한 뒤에 흔들릴 때", "'이미 정한 거니까 가 보자'", "'다른 건 보지 않기로 해'")])
         + '</tbody></table>' + BL)
sec3 = P("<b>빠른 쪽은 기한을, 신중한 쪽은 기준을 하나씩 내놓으세요.</b>") + TABLE + \
       P("기한만 있으면 신중한 사람이 쫓기고, 기준만 있으면 빠른 사람이 지쳐요. 둘을 같이 꺼내 놓으면 '언제까지, 무엇이 되면' 정하는지가 분명해져요.",
         "결정이 느린 사람에게 '빨리 좀 해' 대신 '목요일까지, 이 두 가지만 확인하자'라고 말해 보세요. 고르는 속도가 눈에 띄게 달라져요.")
sec4 = P(f"<b>사주에서 먼저 꺼내 보는 글자를 상관, 기준과 순서를 지키는 글자를 정관이라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "상관이 겉에 있으면 생각나는 대로 먼저 해 보고 고쳐 가요. 정관이 겉에 있으면 정해 둔 기준을 하나씩 확인한 다음에 움직여요.") + "[[C]]" + \
       P("🔎 1993년 4월 3일 오전 6시생은 癸酉·乙卯·甲寅·丁卯예요. 갑(甲) 일간 기준으로 시 자리에 상관 丁이 보여요. 이 사람은 '일단 해 보자'가 먼저 나와요.",
         "같은 날 오후 2시생은 癸酉·乙卯·甲寅·辛未로, 시 자리가 정관 辛으로 바뀌어요. 이 사람은 '확인할 것부터 보자'가 먼저 나와요.",
         f"같은 날 태어나도 시 하나로 정하는 속도가 갈려요. 태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐, 일과 선택을 보는 자미두수 관록궁까지 같이 읽어요.") + MID
sec5 = P("<b>'이 정도면 됐어' 기준을 먼저 적어 두고, 그걸 넘는 첫 번째에서 멈추세요.</b>") + "[[K]]" + \
       P("기준 없이 찾으면 끝이 안 나요. 비교 탭이 열두 개가 되는 건 마음이 약해서가 아니라 멈출 줄이 없어서예요.",
         "정한 뒤에는 다른 선택지를 닫아 두세요. 장바구니를 비우고, 안 고른 집 사진을 지우는 것만으로도 '그때 그걸 할걸' 하는 마음이 줄어요.")
sec6 = P("<b>Q. 결정이 느리면 기회를 놓치지 않나요?</b>",
         "A. 기한이 없을 때 놓쳐요. 마감 날짜 하나만 정해 두면, 느린 사람이 고른 답이 오히려 더 단단해요.") + \
       P("<b>Q. 결정이 빠르면 후회가 많지 않나요?</b>",
         "A. 이미 정한 걸 다시 보지 않는 사람이라 후회는 오히려 덜해요. 다만 큰 돈이 드는 일은 하루만 묵혀 보세요.")
tail = P("여러분은 탭을 열두 개 여는 쪽인가요, '그냥 이거 사' 하는 쪽인가요?", "댓글에 한 줄만 남겨 주세요.") + \
       '<p><b>👇 결정장애처럼 자꾸 미루게 된다면, 결정장애일까요? 결정을 자꾸 미루는 마음, 육효로 보기</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "나무", "kick": "결정이 느린 사람", "hook": ["끝까지 골랐더니", "연봉 20% 더"], "sub": "졸업생 548명 실험과 사주 상관·정관",
                                "items": ["20%", "548명", "상관·정관"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "C": f"naver_z{KEY}_t2.jpg", "K": f"naver_z{KEY}_k1.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "졸업생 548명, 첫 직장 고르기", ("적당히 고름", "끝까지 고름"),
                    [("누가", "11개 대학 졸업반", "같은 548명 중"), ("첫 연봉", "3만 7,085달러", "4만 4,515달러"),
                     ("연봉 차이", "기준", "20% 높아요"), ("고른 직장 만족", "더 높아요", "더 낮아요")],
                    "아이엔가·웰스·슈워츠 2006 · 고르는 내내 더 불안하고 지쳤다고 답해요", hi=1)
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("먼저 해 봐요", "기준부터 봐요"),
                    [("예시", "1993.4.3 오전 6시", "1993.4.3 오후 2시"), ("일간", "갑 일간", "갑 일간"),
                     ("시 자리", "상관 정화", "정관 신금"), ("먼저 나오는 말", "일단 해 보자", "확인부터 하자"),
                     ("잘 되는 때", "고쳐 가며 할 때", "기준이 분명할 때")],
                    "만세력 계산값 · 상관은 먼저 꺼내 보는 글자, 정관은 기준과 순서를 지키는 글자", hi=0)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "고민을 끝내는 세 단계", [("기준 세 개", "'이 정도면 됐어' 먼저 적기"),
                                                       ("첫 번째에서 멈춤", "셋을 넘는 첫 후보로"),
                                                       ("나머지 닫기", "장바구니·탭 정리")], note="기준을 적고, 멈추고, 닫기")
    import fullbleed as FBL
    plan_p = os.path.join(HERE, "fullbleed_plan.json"); plan = json.load(open(plan_p, encoding="utf-8")) if os.path.exists(plan_p) else {}
    rows = []
    for pos, k in enumerate("SCK", 1):
        f = nm[k][:-4] + "f.jpg"
        if not _have(f):
            r, why = FBL.convert(nm[k], [os.path.join(HERE, "img"), os.path.join(HERE, "img", "m1280")])
            if not r: print("fullbleed 건너뜀", nm[k], why); made.append(nm[k]); continue
        rows.append({"pos": pos, "old": nm[k], "new": f}); made.append(nm[k]); nm[k] = f
        reg_ = json.load(open(DG.REG, encoding="utf-8")); reg_[f] = reg_[rows[-1]["old"]]; json.dump(dict(sorted(reg_.items())), open(DG.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    plan[PID] = rows; json.dump(plan, open(plan_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    made += [v for v in nm.values() if v not in made]
    alt = {"S": "졸업생 548명 실험 비교 표. 끝까지 고른 쪽의 첫 연봉은 4만 4,515달러로 20% 높았지만, 고른 직장 만족은 더 낮았어요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1993년 4월 3일 오전 6시생은 시 자리가 상관, 오후 2시생은 정관이에요",
           "K": "고민을 끝내는 세 단계 칸. 기준 세 개 적기, 셋을 넘는 첫 후보에서 멈추기, 나머지 닫기예요"}
    body = P(*head)   # 목차 줄은 넣지 않는다(n106~n110 과 같게)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹칠까", "세 풀이", "신금", "계수", "처녀자리", "전갈자리", "카너먼", "귀인", "최인철", "불 일간", "물 일간",
              "총정리", "기운", "흐름", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = "결정이 느린 이유, 연봉 20% 더 받고도 덜 만족한 졸업생들"
TAGS = ["결정이느린사람", "우유부단", "신중한성격", "선택장애", "결정장애", "최대화", "상관", "정관", "십성", "자오선"]
REL = {"id": "n44", "title": "결정장애일까요? 결정을 자꾸 미루는 마음, 육효로 보기",
       "phrase": "결정장애처럼 자꾸 미루게 된다면, 결정장애일까요? 결정을 자꾸 미루는 마음, 육효로 보기",
       "url": "https://blog.naver.com/zaoseon/224447848723"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["우유부단", "신중한성격", "선택장애", "결정을못하는사람"],
          "keyword_src": "n112 씨앗 요청(11/29 11:5x) · kw-volume 결과로 채움 · '결정장애'는 n44가 맡아 연결글로",
          "intent": "이유를 알고 싶다", "intent_note": "결정이 느린 이유, 끝까지 고르면 결과가 좋은지, 빠른 사람과 같이 정하는 말, 사주로 보는 상관·정관, 고민 끝내는 법",
          "first3": "노트북 하나 사려고 비교 탭을 열두 개 띄운 밤. 결정이 느린 사람은 '이 정도면 됐어'보다 '더 나은 게 있을 텐데'가 먼저 떠오르는 사람이에요.",
          "answer_keys": ["멈추는 자리가 다를 뿐", "졸업반 548명 최고를 찾는 쪽 연봉 20% 높고 만족은 낮아", "기한과 기준 한마디 표", "상관은 먼저 해 보고 정관은 기준부터"],
          "community_q": [], "order": toc_q,
          "images": ["졸업생 548명 실험 비교(compare)", "같은 날 두 시 사주 비교(compare)", "고민 끝내는 세 단계(checklist)"],
          "related": "n44", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-17T08:00:00", dt_tbd="CT가 정함(재발행 일정 'n31 다시 쓰기' 12/01 08:00 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n112 11/29(K-151 새 글, n31 다시 쓰기)", source="build_naver_112.py (n31 → n112 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
