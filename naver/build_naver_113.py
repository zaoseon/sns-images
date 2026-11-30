"""네이버 n113: 설득력 있는 말 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n27 → n113, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스무째 줄, 일정표 12/01 18:00 자리).
- 왜: 노출 안 되는 옛 글 n27(말로 사람을 움직이는 사람의 공통점, 사주·별자리·숫자로 보는 설득의 힘)을 새 글로. n27은 건드리지 않는다(K-147·K-178).
- 검색어: n113 씨앗(설득력·말잘하는법·말잘하는사람·설득하는법·화술) 11/30 11:5x 요청, kw-volume 결과로 kw_vol 채움.
- 새 원칙(CLAUDE.md 0~1-3): 첫 줄은 장면, 정의는 첫 200자 안, 면책·출처 줄·설문지 코너·이모지 머리·목차 줄 없음, 링크는 말 속 낱말에.
- 다르게 쓴 것(K-151): n27의 한 줄 요약·세 풀이(병화·정화/쌍둥이·천칭/숫자 3·5)·몇 개 겹칠까·이솝 북풍·무어·힐리 과잉 확신 대신
  랭어·블랭크·채노위츠 1978(JPSP 36(6):635-642, DOI 10.1037/0022-3514.36.6.635, 원문 PDF 표 1 확인:
  뉴욕시립대 대학원 도서관 복사기 120명, 5장 부탁 그냥 60%(15명)·'복사해야 해서요' 93%(15명)·'급해서요' 94%(16명) /
  20장 부탁 24%(25명)·24%(25명)·42%(24명)),
  사주 = 정인(이유·근거부터 챙기는 글자)과 식신(알아듣게 풀어 주는 글자), 예시 같은 날 두 시(1994.6.9 오후 2시 丙寅 일간 시 乙 정인 / 저녁 8시 시 戊 식신, engine assert).
  그림 compare(실험)·compare(사주)·checklist. 표 1개(상황 | 이유 없이 | 이유 붙여서). 연결글 → n41(낯가림, 노출 '예' 1위 11/30).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_113.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 정인·식신이 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1994 . 06 . 09 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n113", "113", "y_pink_s"   # 예시 일간 丙 = 불 판 묶음(EL_SET 불). n112 dg_gold_s · n111 y_olive_s · n110 y_black_d · n109 p_purple_s 와 다른 판(불 묶음 중 마지막 사용 n96)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1994, 6, 9, 14))["팔자"]
assert A == {"년주": "甲戌", "월주": "庚午", "일주": "丙寅", "시주": "乙未"}, A
assert [E.ten_god("丙", A[k][0]) for k in ("년주", "월주", "시주")] == ["편인", "편재", "정인"]
assert E.compute_saju(D.datetime(1994, 6, 9, 14, 50))["팔자"] == A                  # 같은 未시 안
B = E.compute_saju(D.datetime(1994, 6, 9, 20))["팔자"]
assert B == {"년주": "甲戌", "월주": "庚午", "일주": "丙寅", "시주": "戊戌"}, B
assert [E.ten_god("丙", B[k][0]) for k in ("년주", "월주", "시주")] == ["편인", "편재", "식신"]
assert E.compute_saju(D.datetime(1994, 6, 9, 20, 50))["팔자"] == B                 # 같은 戌시 안
assert 15 + 15 + 16 + 25 + 25 + 24 == 120                                            # 논문 표 1 칸별 사람 수 = 실험 1의 120명
print("예시 A 丙寅 일간 · 시 乙 정인 / 예시 B 같은 날 저녁 8시 · 시 戊 식신 · 120명·60/93/94·24/24/42 확인")

# ───────── 본문 (n27 문장을 옮기지 않았다)
DOI = "https://doi.org/10.1037/0022-3514.36.6.635"                                  # Langer·Blank·Chanowitz 1978
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                 # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
head = ["<b>복사기 앞에 줄 서 있는데, 뒤에서 누가 '저 다섯 장만 먼저 해도 될까요? 급해서요' 하면 어쩐지 비켜 주게 되잖아요.</b>",
        "설득력 있는 사람은 말을 화려하게 하는 사람이 아니에요. 부탁 끝에 '~해서요' 한마디를 붙여, 듣는 사람이 고개를 끄덕일 자리를 먼저 만들어 주는 사람이에요.",
        "실제로 도서관 복사기 앞에서 이 한마디를 붙였더니, 들어준 사람이 60%에서 94%로 늘었어요."]
toc_q = ["말 잘하는 사람과 설득력 있는 사람은 뭐가 다를까요?", "'왜냐하면' 한마디가 정말 통할까요?", "이유를 붙여도 안 통할 때는 언제일까요?",
         "사주로 보면 누가 이유부터 말할까요?", "부탁할 때 바로 쓸 수 있는 말은요?", "자주 묻는 질문"]
sec1 = P("<b>말 잘하는 사람은 듣기 좋게 말하고, 설득력 있는 사람은 들어줄 이유를 줘요.</b>",
         "회의에서 말이 술술 나오는데도 안건이 안 넘어가는 사람이 있어요. 말수는 적은데 한마디에 '그럼 그렇게 하죠'가 나오는 사람도 있고요.",
         "둘의 차이는 말솜씨보다 순서에 있어요. 뒤 사람은 부탁보다 이유를 먼저, 아니면 바로 뒤에 꼭 붙여요.")
sec2 = P("<b>작은 부탁이라면, 이유가 좀 허술해도 통했어요.</b>",
         "미국 심리학자 엘런 랭어 팀은 뉴욕시립대 대학원 도서관 복사기 앞에서, 먼저 복사하려던 사람 120명에게 끼어들기 부탁을 해 봤어요.",
         "'다섯 장인데 먼저 써도 될까요?'만 말했을 때는 60%가 비켜 줬어요. '급해서요'를 붙이자 94%가 됐고요.") + "[[S]]" + \
       P(f"재미있는 건 '복사를 해야 해서요'처럼 하나 마나 한 이유에도 <a href=\"{DOI}\">93%가 비켜 줬어요</a>. 복사기 앞에 선 사람은 다 복사하러 온 건데도 말이에요.",
         "사람은 작은 부탁 앞에서는 이유의 내용보다 '아, 이유가 있구나' 하는 것만 듣고 고개를 끄덕여요.")
sec3 = P("<b>부탁이 커지면, 사람들이 이유를 진짜로 따져 봤어요.</b>",
         "같은 실험에서 스무 장을 먼저 하겠다고 하자 숫자가 확 달라졌어요. 그냥 부탁도, '복사해야 해서요'도 똑같이 24%였어요.",
         "'급해서요'처럼 말이 되는 이유를 댔을 때만 42%로 올라갔어요. 내 시간을 꽤 내줘야 하는 순간부터는, 이유가 붙었는지가 아니라 이유가 납득되는지를 듣는다는 뜻이에요.",
         "그러니 큰 부탁일수록 '왜 지금, 왜 나한테'가 들어간 진짜 이유를 준비하세요.")
sec4 = P(f"<b>사주에서 이유와 근거부터 챙기는 글자를 정인, 알아듣게 풀어 주는 글자를 식신이라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "정인이 겉에 있으면 '왜 그런지부터 말할게'로 시작해요. 식신이 겉에 있으면 '예를 들면 이런 거야' 하고 쉽게 풀어서 끌고 가요.") + "[[C]]" + \
       P("🔎 1994년 6월 9일 오후 2시생은 甲戌·庚午·丙寅·乙未예요. 병(丙) 일간 기준으로 시 자리에 정인 乙이 보여요. 이 사람은 근거를 하나 깔고 나서 부탁해요.",
         "같은 날 저녁 8시생은 甲戌·庚午·丙寅·戊戌로, 시 자리가 식신 戊로 바뀌어요. 이 사람은 예시와 장면으로 상대를 웃기면서 설득해요.",
         f"같은 날 태어나도 시 하나로 설득하는 방식이 갈려요. 태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐, 일과 사람 사이를 보는 자미두수 관록궁까지 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>이유 없이</b></td><td {TD};text-align:center"><b>이유 붙여서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("회의 일정 미룰 때", "'다음 주로 해도 될까요?'", "'자료가 금요일에 와서요, 다음 주로 해도 될까요?'"),
             ("친구와 약속 바꿀 때", "'토요일 말고 일요일 어때?'", "'토요일엔 이사 돕기로 해서, 일요일 어때?'"),
             ("가족에게 부탁할 때", "'설거지 좀 해 줄래?'", "'내일 6시에 나가야 해서, 설거지 좀 해 줄래?'"),
             ("큰 부탁일 때", "'이번 일 좀 맡아 줄 수 있어?'", "'다음 주에 출장이 겹쳐서, 이번 한 번만 맡아 줄 수 있어?'")])
         + '</tbody></table>' + BL)
sec5 = P("<b>부탁 끝에 '~해서요'를 붙이고, 부탁이 크면 숫자까지 넣으세요.</b>") + TABLE + \
       P("작은 부탁은 이유 한마디로 충분해요. 큰 부탁은 '언제까지, 얼마나'를 같이 말해야 듣는 사람이 계산을 끝내고 마음을 정해요.") + "[[K]]" + \
       P("말솜씨는 하루아침에 안 늘어도, 이유 한 줄 먼저 적기는 오늘 저녁부터 돼요.")
sec6 = P("<b>Q. 이유를 붙이면 변명처럼 들리지 않을까요?</b>",
         "A. 길어지면 그래요. 이유는 한 문장, 부탁도 한 문장이면 충분해요. 세 번씩 되풀이할 때 변명이 돼요.") + \
       P("<b>Q. 말주변이 없어도 설득력을 키울 수 있나요?</b>",
         "A. 네. 복사기 실험의 '급해서요'도 세 글자였어요. 잘 다듬은 말보다 짧고 납득되는 이유 하나가 더 잘 통해요.")
tail = P("여러분은 부탁할 때 이유부터 말하는 쪽인가요, 일단 부탁부터 하는 쪽인가요?", "댓글에 한 줄만 남겨 주세요.") + \
       '<p><b>👇 낯가림 때문에 사람 앞에서 말이 줄어든다면, 낯가림 심한 사람, 3가지 풀이로 본 말이 줄어드는 이유</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "불", "kick": "설득력 있는 말", "hook": ["이유 한마디로", "60%가 94%로"], "sub": "복사기 앞 실험과 사주 정인·식신",
                                "items": ["94%", "120명", "정인·식신"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "C": f"naver_z{KEY}_t2.jpg", "K": f"naver_z{KEY}_k1.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "복사기 앞 끼어들기 부탁 120명", ("5장 부탁", "20장 부탁"),
                    [("그냥 부탁", "60%", "24%"), ("'복사해야 해서요'", "93%", "24%"),
                     ("'급해서요'", "94%", "42%"), ("들은 것", "이유가 붙었나", "이유가 말이 되나")],
                    "랭어·블랭크·채노위츠 1978 · 비켜 준 사람 비율", hi=0)
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("이유부터 말해요", "풀어서 말해요"),
                    [("예시", "1994.6.9 오후 2시", "1994.6.9 저녁 8시"), ("일간", "병 일간", "병 일간"),
                     ("시 자리", "정인 을목", "식신 무토"), ("첫마디", "왜 그런지부터", "예를 들면"),
                     ("통할 때", "큰 부탁할 때", "분위기 풀 때")],
                    "만세력 계산값 · 정인은 근거를 챙기는 글자, 식신은 쉽게 풀어 주는 글자", hi=0)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "부탁 전에 세 가지", [("이유 한 줄", "끝에 '~해서요' 붙이기"),
                                                   ("부탁 크기 재기", "크면 진짜 이유로"),
                                                   ("숫자 하나", "언제까지·얼마나")], note="이유 붙이고, 크기 재고, 숫자 넣기")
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
    alt = {"S": "복사기 끼어들기 실험 비교 표. 5장 부탁은 그냥 60%, 하나 마나 한 이유 93%, 급하다는 이유 94%였고, 20장 부탁은 24%, 24%, 42%였어요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1994년 6월 9일 오후 2시생은 시 자리가 정인, 저녁 8시생은 식신이에요",
           "K": "부탁 전에 세 가지 칸. 이유 한 줄 붙이기, 부탁 크기 재기, 숫자 하나 넣기예요"}
    body = P(*head)   # 목차 줄은 넣지 않는다(n106~n110 과 같게)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹칠까", "세 풀이", "쌍둥이", "천칭", "북풍", "과잉 확신", "무어", "힐리", "이솝",
              "총정리", "기운", "흐름", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = "설득력 있는 사람 특징, '왜냐하면' 한마디에 60%가 94%로"
TAGS = ["설득력", "설득하는법", "말잘하는법", "말잘하는사람", "화술", "부탁하는법", "정인", "식신", "십성", "자오선"]
REL = {"id": "n41", "title": "낯가림 심한 사람, 3가지 풀이로 본 말이 줄어드는 이유",
       "phrase": "낯가림 때문에 사람 앞에서 말이 줄어든다면, 낯가림 심한 사람, 3가지 풀이로 본 말이 줄어드는 이유",
       "url": "https://blog.naver.com/zaoseon/224472767598"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["설득력", "설득하는법", "말잘하는법", "말잘하는사람", "화술"],
          "keyword_src": "n113 씨앗 요청(11/30 11:5x) · kw-volume 결과로 채움",
          "intent": "방법을 알고 싶다", "intent_note": "말 잘하는 것과 설득력의 차이, 이유 한마디의 힘, 큰 부탁에서 달라지는 점, 사주로 보는 정인·식신, 부탁할 때 바로 쓰는 말",
          "first3": "복사기 앞 끼어들기 부탁. 설득력 있는 사람은 부탁 끝에 '~해서요' 한마디를 붙여 고개를 끄덕일 자리를 먼저 만드는 사람이에요. 60%가 94%로.",
          "answer_keys": ["듣기 좋은 말보다 들어줄 이유", "작은 부탁 60%→93·94%", "큰 부탁 24%·24%·42%", "정인은 이유부터 식신은 풀어서", "이유 없이/붙여서 표"],
          "community_q": [], "order": toc_q,
          "images": ["복사기 실험 비교(compare)", "같은 날 두 시 사주 비교(compare)", "부탁 전에 세 가지(checklist)"],
          "related": "n41", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-17T18:00:00", dt_tbd="CT가 정함(재발행 일정 'n27 다시 쓰기' 12/01 18:00 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n113 11/30(K-151 새 글, n27 다시 쓰기)", source="build_naver_113.py (n27 → n113 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
