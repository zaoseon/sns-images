"""네이버 n121: 작심삼일 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n36 → n121, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물여섯째 줄).
- 왜: 노출 안 되는 옛 글 n36(작심삼일, 시작만 하고 끝을 못 내는 사람의 공통점)을 새 글로. n36은 건드리지 않는다(K-147·K-178, 클립 걸린 글).
- 검색어: n121 씨앗(작심삼일·작심삼일극복·끈기없는사람·습관만들기·66일습관) 12/06 요청, kw-volume 결과로 kw_vol 채움.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(자가진단 '몇 개 해당돼요?' · 실험 수치 대비 제목 금지 · TR-26~31 · 'N가지 공통점' 설명형 금지).
- 다르게 쓴 것(K-151): n36의 결론부터·한 줄 요약·당사주 네 칸·불 일간·고정 마음가짐 대신
  Lally·van Jaarsveld·Potts·Wardle 2010 「How are habits formed: Modelling habit formation in the real world」
  Eur. J. Soc. Psychol. 40:998-1009, doi 10.1002/ejsp.674 (core.ac.uk 원문 확인 12/06: 대학원생 위주 96명, 84일 매일 기록,
  예 '점심에 과일 한 조각'·'점심에 물 한 병'·'저녁 전 15분 달리기', 저절로 하게 되기까지 가운데값 66일·18~254일,
  '한 번 건너뛴 것은 습관 쌓임에 크게 영향 없음'),
  Gollwitzer·Brandstätter 1997 「Implementation intentions and effective goal pursuit」 JPSP 73(1):186-199
  (스탠퍼드 SPARQ 원문 PDF 확인 12/06: 1연구 뮌헨대 여학생, 방학 중 어려운 계획 — 언제·어디서 시작할지 정한 경우 62% 끝냄,
  안 정한 경우 22%. 본문은 '열에 여섯'·'다섯에 하나 남짓'으로, 'N% 대 M%' 쓰지 않음),
  사주 = 정재(같은 시간·자리에서 조금씩 쌓는 글자)·겁재(옆에서 같이 달릴 때 힘이 나는 글자), 예시 같은 날 두 시
  (1993.5.5 아침 6시 丙戌 일간 시 辛 정재 / 저녁 6시 시 丁 겁재, engine assert).
  그림 compare(첫날·사흘째)·checklist(몇 개 해당)·compare(사주). 표 1개(상황 | 하던 대로 | 이렇게 바꿔서). 연결글 → n58(십성 뜻 한눈에, 발행).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_121.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 정재·겁재가 어디 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1993 . 05 . 05 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n121", "121", "p_red_s"   # 예시 일간 丙 = 불 판 묶음(EL_SET 불). n120 m_soft_s · n119 dg_gold_s · n118 p_black_s 와 다른 판(p_red_s 마지막 n107)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1993, 5, 5, 6))["팔자"]
assert A == {"년주": "癸酉", "월주": "丙辰", "일주": "丙戌", "시주": "辛卯"}, A
assert E.ten_god("丙", A["시주"][0]) == "정재"
B = E.compute_saju(D.datetime(1993, 5, 5, 18))["팔자"]
assert B == {"년주": "癸酉", "월주": "丙辰", "일주": "丙戌", "시주": "丁酉"}, B
assert E.ten_god("丙", B["시주"][0]) == "겁재"
print("예시 A 丙戌 일간 · 아침 6시 시 辛 정재 / 예시 B 같은 날 저녁 6시 · 시 丁 겁재 확인")

# ───────── 본문 (n36 문장을 옮기지 않았다)
LAL = "https://core.ac.uk/download/70653523.pdf"                                     # Lally 외 2010 EJSP 원문
GOL = ("https://sparq.stanford.edu/sites/g/files/sbiybj19021/files/media/file/"
       "gollwitzer_brandstatter_1997_-_implementation_intentions_effective_goal_pursuit.pdf")   # Gollwitzer·Brandstätter 1997 JPSP 원문
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
KW = "작심삼일"
head = ["<b>새해 첫 주에 끊은 헬스장, 3일째 저녁에 '오늘만 쉬자' 하고 소파에 누웠어요.</b>",
        f"{KW}은 아직 몸에 붙지 않은 일을 매번 새로 결심해야 하는 사흘이에요. 의지가 약한 게 아니라, 결심이 제일 무거워지는 날이 하필 사흘째라서 그래요.",
        "습관이 몸에 붙기까지 며칠이 걸리는지 본 실험과, 계획을 끝까지 가게 만든 한 줄을 같이 봐요."]
toc_q = [f"{KW}은 왜 사흘째에 무너질까요?", "습관이 몸에 붙기까지 정말 오래 걸려요?", f"내 {KW}은 몇 개 해당돼요?",
         "사주로 보면 누가 혼자서도 오래 갈까요?", f"{KW}을 끝내려면 어떻게 해요?", "자주 묻는 질문"]
sec1 = P("<b>첫날은 새로 시작한 설렘이 밀어 주는데, 사흘째부터는 식은 마음으로 똑같이 결심해야 해서예요.</b>",
         "아직 습관이 아닌 일은 할 때마다 할까 말까를 새로 정해야 해요. 퇴근하고 지친 저녁에 그 고민을 이기기가 제일 어렵고요.") + "[[S]]" + \
       P("그러니 사흘째에 멈췄다고 '난 원래 이래' 하고 접을 일은 아니에요. 아직 몸에 붙기 전 구간을 지나는 중인 거예요.")
sec2 = P("<b>네, 생각보다 오래 걸려요. 대신 하루 빠졌다고 처음부터 다시 쌓는 건 아니었어요.</b>",
         f"<a href=\"{LAL}\">랠리 연구진(2010)</a>은 대학원생 96명에게 점심에 과일 한 조각, 저녁 먹기 전 15분 달리기처럼 매일 할 일 하나를 고르게 하고 84일 동안 날마다 적게 했어요.",
         "생각하지 않아도 저절로 하게 되기까지 가운데값이 66일이었고, 사람에 따라 18일에서 254일까지 걸렸어요.",
         "하루를 건너뛴 날이 있어도 그 뒤로 쌓이는 모양은 거의 그대로였어요. 3일째 쉬었다면 4일째에 다시 하면 이어지는 거예요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 결심보다 시간과 자리를 먼저 정할 때예요.</b>",
         "① 시작하는 날은 정했는데, 몇 시에 어디서 할지는 안 정했어요.",
         "② 하루 빠지면 그 주는 통째로 접어요.",
         "③ 다시 시작할 때마다 월요일이나 1일을 기다려요.") + "[[K]]" + \
       P("게을러서가 아니에요. 할 때마다 다시 결심해야 하는 짜임이라, 지친 날 한 번에 끊기는 거예요.")
sec4 = P("<b>사주에서 조금씩 쌓아 가는 글자를 정재, 옆 사람과 나란히 달릴 때 힘이 나는 글자를 겁재라고 해요. 둘 다 십성 가운데 하나예요.</b>",
         "정재가 겉에 있으면 같은 시간, 같은 자리에서 조금씩 쌓는 일에 강해요. 혼자 하는 매일 기록이 잘 맞아요.",
         "겁재가 겉에 있으면 시작하는 힘이 세고, 누가 옆에서 같이 할 때 오래 가요. 옛 풀이에선 혼자 하면 사흘째에 식기 쉽다고 봐요.") + "[[C]]" + \
       P("🔎 1993년 5월 5일 아침 6시생은 癸酉·丙辰·丙戌·辛卯예요. 병(丙) 일간 기준으로 시 자리에 정재 辛이 보여요.",
         "같은 날 저녁 6시생은 癸酉·丙辰·丙戌·丁酉로, 시 자리가 겁재 丁으로 바뀌어요. 정재면 알람 하나를 매일 같은 시각에 맞춰 두고, 겁재면 같이 할 사람 한 명에게 오늘 했다고 한 줄 보내 주세요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>이렇게 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("3일째 쉬고 싶을 때", "오늘만 쉬고 그 주는 접기", "딱 5분만 하고 끝내기"),
             ("하루 건너뛰었을 때", "다음 월요일부터 다시", "다음 날 같은 시각에 바로"),
             ("계획을 세울 때", "매일 운동하기 한 줄", "설거지 끝나면 거실에서 스쿼트 10개"),
             ("혼자 하기 버거울 때", "결심을 더 세게", "같이 할 사람에게 했다고 보내기")])
         + '</tbody></table>' + BL)
sec5 = P("<b>결심을 다시 하지 말고, 언제·어디서 할지를 한 줄로 정해 두세요. '설거지 끝나면 거실에서 스쿼트 10개'처럼요.</b>",
         f"<a href=\"{GOL}\">골비처 연구진(1997)</a>은 대학생들에게 방학 동안 끝낼 어려운 계획을 하나씩 적게 했어요. 언제 어디서 시작할지까지 정해 둔 학생은 열에 여섯이 끝냈고, 안 정한 학생은 다섯에 하나 남짓만 끝냈어요.",
         "하루 빠지면 다음 날 같은 자리에서 다시 하면 돼요. 66일 실험에서도 한 번 건너뛴 날이 쌓인 걸 무너뜨리진 않았어요.") + TABLE + \
       P(f"{KW}을 끝내는 건 더 센 결심이 아니라, 다시 결심하지 않아도 되는 한 줄이에요.")
sec6 = P("<b>Q. 66일을 못 채우면 소용없나요?</b>",
         "A. 아니에요. 실험에서도 18일 만에 붙은 사람이 있었고 254일 걸린 사람도 있었어요. 날짜를 세기보다 오늘 한 번을 더 하세요.") + \
       P("<b>Q. 너무 작게 시작하면 시시하지 않아요?</b>",
         "A. 시시할수록 사흘째가 덜 무거워요. 몸에 붙고 나서 늘려도 늦지 않아요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 정재·겁재 말고 내 여덟 글자에 어떤 십성이 있는지 궁금하다면, 십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "불", "kick": "작심삼일", "hook": ["3일째 멈췄다면", "몇 개 해당돼요?"], "sub": "66일 습관 실험과 사주 정재·겁재",
                                "items": ["몇 개 해당", "한 줄 계획", "정재·겁재"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "첫날과 사흘째는 달라요", ("첫날", "사흘째"),
                    [("밀어 주는 것", "새로 시작한 설렘", "식은 마음뿐"), ("할까 말까", "고민 없이 나가요", "매번 새로 정해요"),
                     ("자주 하는 말", "이번엔 진짜", "오늘만 쉬자")],
                    "아직 몸에 붙지 않은 일은 할 때마다 다시 결심해요", hi=1)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 작심삼일은 몇 개 해당돼요?", [("시간·자리를 안 정했어요", "시작하는 날만 정했어요"),
                                                         ("하루 빠지면 그 주는 접어요", "다음 주부터 다시"),
                                                         ("월요일·1일을 기다려요", "다시 시작할 날을 미뤄요")], note="2개 이상이면 시간과 자리부터")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 열두 시간 차이로 갈려요", ("혼자 쌓는 형", "같이 달리는 형"),
                    [("예시", "1993.5.5 아침 6시", "1993.5.5 저녁 6시"), ("일간", "병 일간", "병 일간"),
                     ("시 자리", "정재 신금", "겁재 정화"), ("오래 가는 방법", "같은 시각 알람", "같이 할 사람"),
                     ("오늘 할 것", "알람 하나 맞추기", "했다고 한 줄 보내기")],
                    "만세력 계산값 · 정재는 조금씩 쌓는 글자, 겁재는 나란히 달리는 글자", hi=0)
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
    alt = {"S": "작심삼일 첫날과 사흘째 비교 표. 첫날은 새로 시작한 설렘이 밀어 주고, 사흘째는 할 때마다 할까 말까를 새로 정해야 해요",
           "K": "작심삼일 몇 개 해당되는지 세는 세 칸. 시간과 자리를 안 정함, 하루 빠지면 그 주를 접음, 월요일이나 1일을 기다림. 2개 이상이면 시간과 자리부터 정해요",
           "C": "같은 날 열두 시간 차이로 태어난 두 사주 비교 표. 1993년 5월 5일 아침 6시생은 시 자리가 정재, 저녁 6시생은 겁재예요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹치나요", "세 풀이", "당사주", "네 칸", "고정 마음가짐", "나는원래이래", "불기운", "중간 점검",
              "총정리", "기운", "흐름", "에너지", "여유", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ",
              "치료", "진단", "%") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N121_TITLE", "작심삼일 끝내는 법, 3일째 멈췄다면 몇 개 해당돼요?")
TAGS = ["작심삼일", "작심삼일극복", "습관만들기", "66일습관", "끈기", "새해계획", "정재", "겁재", "십성", "자오선"]
REL = {"id": "n58", "title": "십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표",
       "phrase": "정재·겁재 말고 내 여덟 글자에 어떤 십성이 있는지 궁금하다면, 십성 뜻 한눈에, 10가지 이름과 내 일간으로 찾는 표",
       "url": "https://blog.naver.com/zaoseon/224468727235"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["작심삼일", "작심삼일극복", "끈기없는사람", "습관만들기", "66일습관"],
          "keyword_src": "n121 씨앗 요청(12/06) · kw-volume 결과로 채움",
          "intent": "이유와 방법을 알고 싶다", "intent_note": "작심삼일이 사흘째에 무너지는 이유, 습관이 붙는 데 걸리는 날, 몇 개 해당되는지 세기, 사주로 보는 정재·겁재, 다시 결심하지 않는 한 줄 계획",
          "first3": "새해 첫 주에 끊은 헬스장, 3일째 저녁에 '오늘만 쉬자' 하고 소파에 누웠어요. 작심삼일은 아직 몸에 붙지 않은 일을 매번 새로 결심해야 하는 사흘이에요.",
          "answer_keys": ["첫날은 설렘이 밀어 주고 사흘째는 다시 결심해야 함", "저절로 하기까지 가운데값 66일, 하루 빠져도 거의 그대로", "세 가지 중 2개 이상", "정재는 같은 시각 혼자, 겁재는 같이 할 사람", "언제·어디서 할지 한 줄로 정하기"],
          "community_q": [], "order": toc_q,
          "images": ["첫날·사흘째 비교(compare)", "몇 개 해당 세기(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n58", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-21T18:00:00", dt_tbd="CT가 정함(재발행 일정 'n36 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n121 12/06(K-151 새 글, n36 다시 쓰기)", source="build_naver_121.py (n36 → n121 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
