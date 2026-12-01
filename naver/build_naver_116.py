"""네이버 n116: 빨리 식는 연애 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n30 → n116, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물한째 줄).
- 왜: 노출 안 되는 옛 글 n30(빨리 식는 연애, 열정의 속도가 다른 사람의 마음)을 새 글로. n30은 건드리지 않는다(K-147·K-178).
- 새 번호: n114·n115 는 12/01 통합 방이 ㉞ v3 로 썼다 → n116.
- 검색어: n116 씨앗(금사빠·권태기·권태기극복·연애권태기·쉽게질리는성격) 12/01 11:5x 요청, kw-volume 결과로 kw_vol 채움.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(먹힌 공식: 자가진단 '몇 개 해당돼요?' · 실험 요약 제목 금지 · TR-26~31).
- 다르게 쓴 것(K-151): n30의 한 줄 요약·세 풀이(병화·불 별자리·숫자 5)·몇 개나 겹칠까·스턴버그·브릭먼 복권·쾌락 적응 대신
  Hatfield·Pillemer·O'Brien·Le 2008 「The Endurance of Love」 Interpersona 2(1):35-64 (원문 PDF 확인 12/01:
  위스콘신 데인 카운티 신혼부부 118쌍, 결혼 3~8개월에 인터뷰 · 1년 뒤 다시 · 1~5점 한 문항씩,
  표 1 남편 설렘 3.96→3.77 · 아내 3.90→3.70 · 남편 편안함 4.38→4.19 · 아내 4.72→4.57,
  시간 주효과 F(1,104)=13.81 p<.001, 시간×사랑 종류 상호작용 ns '설렘이 더 빨리 줄지 않았다'),
  Aron·Norman·Aron·McKenna·Heyman 2000 JPSP 78(2):273-284 (PMID 10707334, 제목 그대로의 결과만: 새롭고 살짝 긴장되는 일을 같이 한 커플이 관계를 더 좋게 느낌 — 숫자는 원문 미확인이라 안 씀),
  사주 = 편재(새 사람·새 일에 손이 빨리 가는 글자)와 정재(하던 걸 차곡차곡 챙기는 글자), 예시 같은 날 두 시(1996.5.17 오전 8시 甲寅 일간 시 戊 편재 / 오전 10시 시 己 정재, engine assert).
  그림 compare(연구)·checklist(자가진단)·compare(사주). 표 1개(상황 | 하던 대로 | 새로 바꿔서). 연결글 → n91(첫눈에 반하는 이유, 노출 '예' 12/01).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_116.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 편재·정재가 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1996 . 05 . 17 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n116", "116", "k_neon_s"   # 예시 일간 甲 = 나무 판 묶음(EL_SET 나무 · g_ivory_s 는 checklist 대비 막음 · dg_gold_s n112 · y_olive_s n111). n113 y_pink_s · n112 · n111 · n110 와 다른 판(k_neon_s 마지막 n108)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1996, 5, 17, 8))["팔자"]
assert A == {"년주": "丙子", "월주": "癸巳", "일주": "甲寅", "시주": "戊辰"}, A
assert [E.ten_god("甲", A[k][0]) for k in ("년주", "월주", "시주")] == ["식신", "정인", "편재"]
assert E.compute_saju(D.datetime(1996, 5, 17, 8, 50))["팔자"] == A                  # 같은 辰시 안
B = E.compute_saju(D.datetime(1996, 5, 17, 10))["팔자"]
assert B == {"년주": "丙子", "월주": "癸巳", "일주": "甲寅", "시주": "己巳"}, B
assert E.ten_god("甲", B["시주"][0]) == "정재"
assert E.compute_saju(D.datetime(1996, 5, 17, 10, 50))["팔자"] == B                # 같은 巳시 안
print("예시 A 甲寅 일간 · 시 戊 편재 / 예시 B 같은 날 오전 10시 · 시 己 정재 확인")

# ───────── 본문 (n30 문장을 옮기지 않았다)
HAT = "https://interpersona.psychopen.eu/article/view/17"                          # Hatfield 외 2008
ARON = "https://pubmed.ncbi.nlm.nih.gov/10707334/"                                 # Aron 외 2000
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
KW = "권태기"
head = ["<b>사귄 지 석 달, 답장 알림만 떠도 웃던 내가 어느 날 '읽고 나중에 답하지' 하고 폰을 엎어 두고 있었어요.</b>",
        f"{KW}는 마음이 식은 때가 아니라, 처음 몇 달의 두근거림이 익숙함으로 바뀌는 때예요. 이걸 남보다 먼저 알아채면 '나 빨리 식는 연애만 하나' 싶어져요.",
        "신혼부부를 1년 간격으로 두 번 인터뷰한 연구를 보면, 이 변화는 꽤 많은 사람이 같이 겪어요."]
toc_q = ["빨리 식는 연애, 나만 그런 걸까요?", f"{KW}엔 설렘만 사라지고 정만 남을까요?", "내 연애는 몇 개 해당돼요?",
         "사주로 보면 누가 먼저 식었다고 느낄까요?", f"{KW} 극복, 오늘 저녁 뭘 바꾸면 될까요?", "자주 묻는 질문"]
sec1 = P("<b>아니에요. 결혼까지 한 부부도 첫 1년 사이 설렘이 조금씩 내려가요.</b>",
         "미국 심리학자 일레인 햇필드 팀은 위스콘신에서 결혼한 지 3~8개월 된 신혼부부 118쌍을 만나 '지금 상대에게 설렘을 얼마나 느껴요?'를 5점 만점으로 물었어요.",
         "1년 뒤 같은 질문을 다시 했더니, 남편도 아내도 숫자가 조금 내려가 있었어요. 결혼을 약속할 만큼 좋아한 사람들도 그랬다는 거예요.")
sec2 = P("<b>그것도 아니었어요. 설렘과 편안한 마음이 같이 조금씩 내려갔어요.</b>",
         "연구팀은 처음에 '설렘은 빨리 꺼지고 편안함은 남는다'고 예상했어요. 그런데 결과를 열어 보니 둘 다 비슷한 폭으로 움직였어요.") + "[[S]]" + \
       P(f"<a href=\"{HAT}\">햇필드 팀(2008)</a>의 정리는 이래요. 시간이 사랑을 조금씩 깎는 건 맞아요. 다만 설렘만 콕 집어 더 빨리 깎지는 않았어요.",
         f"'설렘이 줄었으니 이제 정으로 사는 거지' 하고 넘기기 쉬운데, 연구에선 편안한 마음도 같이 줄었어요. {KW}에 손봐야 할 건 둘 다예요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 지금 손볼 때예요.</b>",
         "① 만나면 늘 같은 식당, 같은 카페, 같은 코스예요.",
         "② 상대 얘기를 들으면서 머릿속으로 내일 할 일을 정리해요.",
         "③ 싸운 것도 아닌데 '요즘 좀 심심하다'는 말을 입 밖에 낸 적이 있어요.") + "[[K]]" + \
       P("셋 다 마음이 떠났다는 뜻은 아니에요. 같은 장면이 반복돼서 새로 볼 게 줄었다는 신호예요.")
sec4 = P(f"<b>사주에서 새 사람·새 일에 손이 빨리 가는 글자를 편재, 하던 걸 차곡차곡 챙기는 글자를 정재라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "편재가 겉에 있으면 새로 볼 게 줄어든 순간을 먼저 알아채고 '나 식었나' 하고 놀라요. 정재가 겉에 있으면 같은 코스도 편하다고 느껴서, 상대가 지루해하는 걸 늦게 알아요.") + "[[C]]" + \
       P("🔎 1996년 5월 17일 오전 8시생은 丙子·癸巳·甲寅·戊辰이에요. 갑(甲) 일간 기준으로 시 자리에 편재 戊가 보여요.",
         "같은 날 오전 10시생은 丙子·癸巳·甲寅·己巳로, 시 자리가 정재 己로 바뀌어요. 두 시간 차이로 '빨리 식는 쪽'과 '늦게 알아채는 쪽'이 갈려요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐, 연인 자리를 보는 자미두수 부처궁까지 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>새로 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("주말 데이트", "늘 가던 카페", "둘 다 처음 가 보는 동네 시장"),
             ("저녁 식사", "배달 앱 단골 메뉴", "같이 장 봐서 처음 해 보는 요리"),
             ("연락", "'뭐 해?' '밥 먹었어?'", "'오늘 제일 웃긴 일 하나만 말해 줘'"),
             ("기념일", "케이크와 꽃", "둘이 처음 해 보는 체험 하나")])
         + '</tbody></table>' + BL)
sec5 = P("<b>같이 처음 해 보는 일을 하나 넣으세요. 살짝 긴장되는 일이면 더 좋아요.</b>",
         f"아서 에런 팀은 커플이 함께 새롭고 살짝 긴장되는 일을 했을 때, 늘 하던 일을 할 때보다 <a href=\"{ARON}\">관계를 더 좋게 느낀다(2000)</a>는 결과를 냈어요.") + TABLE + \
       P("거창할 필요는 없어요. 처음 가 보는 길 하나, 처음 먹어 보는 메뉴 하나면 충분해요.") + \
       P("오늘 저녁 '이번 주말엔 우리 둘 다 안 가 본 데 가 볼래?' 한마디만 보내 보세요.")
sec6 = P("<b>Q. 설렘이 줄면 헤어질 때가 된 건가요?</b>",
         "A. 신혼부부도 1년 사이 설렘이 내려갔어요. 줄었다는 사실 하나로 끝을 정하지 말고, 새로 해 본 게 언제였는지부터 세어 보세요.") + \
       P("<b>Q. 금사빠라서 매번 석 달이면 식어요. 성격이 문제일까요?</b>",
         "A. 처음 두근거림을 크게 느끼는 사람일수록 줄어드는 것도 크게 느껴요. 석 달째에 새로 해 볼 일 하나를 미리 달력에 적어 두세요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 첫눈에 확 반했다가 빨리 식는다면, 첫눈에 반하는 이유, 끌림이 빠른 사주와 느린 사주 신호 4가지</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "나무", "kick": KW, "hook": ["석 달 만에", "식은 마음"], "sub": "신혼부부 1년 연구와 사주 편재·정재",
                                "items": ["몇 개 해당", "1년 뒤", "편재·정재"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "신혼부부에게 1년 간격으로 물었어요", ("처음 물었을 때", "1년 뒤"),
                    [("남편 설렘", "3.96점", "3.77점"), ("아내 설렘", "3.90점", "3.70점"),
                     ("남편 편안함", "4.38점", "4.19점"), ("아내 편안함", "4.72점", "4.57점")],
                    "햇필드 외 2008 · 5점 만점 평균 · 둘 다 조금씩 내려감", hi=1)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 연애는 몇 개 해당돼요?", [("늘 같은 코스", "같은 식당·카페·길"),
                                                       ("딴생각", "듣는 척하며 내일 일 정리"),
                                                       ("심심하다는 말", "싸운 적 없는데 입 밖에")], note="2개 이상이면 새로 해 볼 일 하나")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("먼저 알아채요", "늦게 알아채요"),
                    [("예시", "1996.5.17 오전 8시", "1996.5.17 오전 10시"), ("일간", "갑 일간", "갑 일간"),
                     ("시 자리", "편재 무토", "정재 기토"), ("느끼는 것", "나 식었나", "이대로 편한데"),
                     ("챙길 것", "새로 할 일 하나", "상대 표정 보기")],
                    "만세력 계산값 · 편재는 새 일에 손이 빠른 글자, 정재는 하던 걸 챙기는 글자", hi=0)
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
    alt = {"S": "신혼부부 1년 비교 표. 남편 설렘 3.96점에서 3.77점, 아내 설렘 3.90점에서 3.70점, 편안한 마음도 남편 4.38점에서 4.19점, 아내 4.72점에서 4.57점으로 둘 다 조금씩 내려갔어요",
           "K": "내 연애 자가진단 세 칸. 늘 같은 코스, 듣는 척하며 딴생각, 싸운 적 없는데 심심하다는 말. 2개 이상이면 새로 해 볼 일 하나를 넣어요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1996년 5월 17일 오전 8시생은 시 자리가 편재, 오전 10시생은 정재예요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹칠까", "세 풀이", "불씨", "불꽃", "양자리", "사자자리", "사수자리", "스턴버그", "브릭먼", "복권", "쾌락",
              "총정리", "기운", "흐름", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N116_TITLE", "권태기 오는 이유, 1년 사이 설렘이 줄었다면 몇 개 해당돼요?")
TAGS = ["권태기", "권태기극복", "연애권태기", "금사빠", "빨리식는연애", "쉽게질리는성격", "편재", "정재", "십성", "자오선"]
REL = {"id": "n91", "title": "첫눈에 반하는 이유, 끌림이 빠른 사주와 느린 사주 신호 4가지",
       "phrase": "첫눈에 확 반했다가 빨리 식는다면, 첫눈에 반하는 이유, 끌림이 빠른 사주와 느린 사주 신호 4가지",
       "url": "https://blog.naver.com/zaoseon/224480158127"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["권태기", "권태기극복", "연애권태기", "금사빠", "쉽게질리는성격"],
          "keyword_src": "n116 씨앗 요청(12/01 11:5x) · kw-volume 결과로 채움",
          "intent": "이유를 알고 싶다", "intent_note": "빨리 식는 게 나만인지, 설렘만 사라지는지, 내 연애 자가진단, 사주로 보는 편재·정재, 오늘 바꿀 데이트",
          "first3": "사귄 지 석 달, 답장을 미루는 나. 권태기는 마음이 가짜였다는 신호가 아니라 두근거림이 익숙함으로 바뀌는 때예요.",
          "answer_keys": ["신혼부부도 1년 사이 설렘이 조금 내려감", "설렘과 편안함이 같이 내려감", "자가진단 3개 중 2개 이상", "편재는 먼저 알아채고 정재는 늦게 알아챔", "하던 대로/새로 바꿔서 표"],
          "community_q": [], "order": toc_q,
          "images": ["신혼부부 1년 비교(compare)", "내 연애 자가진단(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n91", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-18T08:00:00", dt_tbd="CT가 정함(재발행 일정 'n30 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="관계 읽기", done=False, kw_vol=KW_VOL,
                    k131="n116 12/01(K-151 새 글, n30 다시 쓰기)", source="build_naver_116.py (n30 → n116 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
