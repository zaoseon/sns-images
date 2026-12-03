"""네이버 n118: 반추사고 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n34 → n118, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물셋째 줄).
- 왜: 노출 안 되는 옛 글 n34(반추사고일까요? 일요일 밤마다 생각이 많아질 때)를 새 글로. n34는 건드리지 않는다(K-147·K-178).
- 검색어: n118 씨앗(반추사고·생각이많을때·잡생각·월요병·걱정많은성격) 12/03 11:51 요청, kw-volume 결과로 kw_vol 채움.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(먹힌 공식: 자가진단 '몇 개 해당돼요?' · 실험 요약 제목 금지 · TR-26~31).
- 다르게 쓴 것(K-151): n34의 한 줄 요약·세 풀이(계수·임수·게/물고기자리·숫자 7·2)·몇 개나 겹치나요·놀렌-혹세마 1991·스컬린 2018 대신
  Bratman·Hamilton·Hahn·Daily·Gross 2015 「Nature experience reduces rumination and subgenual prefrontal cortex activation」 PNAS 112(28):8567-8572,
  doi 10.1073/pnas.1510459112 (원문 PDF 확인 12/03: 샌프란시스코 베이 지역 도시 거주 어른 38명, 자연 길·큰길(엘 카미노 레알) 각 19명, 둘 다 90분·5.3km,
  RRQ 되씹기 점수 자연 길 무리만 걷기 뒤 내려감(35.39→33.06, P<.05) · 큰길 무리 그대로(30.11→30.16) · 심박은 두 무리 같이 오름·상호작용 없음),
  McCarrick·Prestwich·Ferguson·O'Connor 2025 「Effects of worry postponement on daily worry and sleep」 Psychology & Health, doi 10.1080/08870446.2025.2590072
  (White Rose 저장소 원고 확인 12/03: 186명 분석·14일, 낮에 걱정이 떠오르면 멈추고 잠들기 4~5시간 전 저녁 20~30분 걱정 시간으로 미룸,
  그 시간을 '9시 뉴스 볼 때'처럼 매일 하는 일에 붙인 무리가 그냥 미룬 무리보다 하루 걱정 시간 약 15분 짧음 · 잠 지표 차이는 없음 → 본문에서 잠 효과 말하지 않음),
  사주 = 편인(한 가지를 끝까지 파고드는 생각의 글자)과 식신(손을 움직여 꺼내는 글자), 편인이 식신을 누름(도식), 예시 같은 날 두 시
  (1994.3.21 낮 12시 丙午 일간 시 甲 편인 / 저녁 8시 시 戊 식신, engine assert).
  그림 compare(연구)·checklist(자가진단)·compare(사주). 표 1개(상황 | 하던 대로 | 이렇게 바꿔서). 연결글 → n45(무기력, 퇴근 후 아무것도 하기 싫은 이유, 노출 '예' 12/03).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_118.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 편인·식신이 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1994 . 03 . 21 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n118", "118", "p_black_s"   # 예시 일간 丙 = 불 판 묶음(EL_SET 불). n117 y_black_s · n116 k_neon_s · n113 y_pink_s 와 다른 판(p_black_s 마지막 n105)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1994, 3, 21, 12))["팔자"]
assert A == {"년주": "甲戌", "월주": "丁卯", "일주": "丙午", "시주": "甲午"}, A
assert E.ten_god("丙", A["시주"][0]) == "편인"
assert E.compute_saju(D.datetime(1994, 3, 21, 12, 50))["팔자"] == A                 # 같은 午시 안
B = E.compute_saju(D.datetime(1994, 3, 21, 20))["팔자"]
assert B == {"년주": "甲戌", "월주": "丁卯", "일주": "丙午", "시주": "戊戌"}, B
assert E.ten_god("丙", B["시주"][0]) == "식신"
assert E.compute_saju(D.datetime(1994, 3, 21, 20, 50))["팔자"] == B                 # 같은 戌시 안
print("예시 A 丙午 일간 · 시 甲 편인 / 예시 B 같은 날 저녁 8시 · 시 戊 식신 확인")

# ───────── 본문 (n34 문장을 옮기지 않았다)
BRA = "https://doi.org/10.1073/pnas.1510459112"                                     # Bratman 외 2015 PNAS
MCC = "https://doi.org/10.1080/08870446.2025.2590072"                               # McCarrick 외 2025 Psychology & Health
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
KW = "반추사고"
head = ["<b>일요일 밤 11시, 불 끄고 누웠는데 금요일 회의에서 내가 한 말이 또 재생돼요.</b>",
        f"{KW}는 이미 지나간 장면을 머릿속에서 몇 번이고 다시 틀어 보는 생각 습관이에요. 답을 찾으려고 시작했는데, 한참 돌고 나면 처음 그 자리에 그대로 있어요.",
        "생각을 억지로 끄는 대신, 걷는 길과 걱정하는 시간을 바꿔 본 연구 두 개가 있어요."]
toc_q = [f"{KW}는 그냥 생각이 많은 거랑 뭐가 달라요?", "걷기만 해도 되씹는 생각이 줄어요?", "내 일요일 밤은 몇 개 해당돼요?",
         "사주로 보면 누가 밤에 생각을 더 오래 붙잡을까요?", "일요일 걱정은 언제 하면 돼요?", "자주 묻는 질문"]
sec1 = P("<b>생각이 내일로 가면 계획이고, 같은 장면만 다시 틀면 반추예요.</b>",
         "월요일 회의 순서를 짜 보는 건 앞으로 가는 생각이에요. '그때 왜 그렇게 말했지'를 열 번째 돌리고 있다면 지난주에 멈춘 생각이고요.",
         "일요일 밤엔 할 일도 연락도 뚝 끊기니까, 같은 장면이 평일보다 훨씬 쉽게 다시 켜져요.")
sec2 = P("<b>어디를 걷느냐가 갈랐어요. 풀밭 길을 걸은 쪽만 되씹는 생각이 줄었어요.</b>",
         "미국 스탠퍼드 대학교 브랫먼 팀은 도시에 사는 어른 38명에게 90분씩 걷게 했어요. 절반은 학교 옆 풀밭 길, 절반은 차가 쉴 새 없는 큰길 옆 인도였어요.") + "[[S]]" + \
       P(f"<a href=\"{BRA}\">브랫먼 팀(2015)</a>이 걷기 전후로 같은 생각을 얼마나 곱씹는지 물었더니, 풀밭 길을 걸은 사람들만 점수가 내려갔어요. 큰길 쪽은 그대로였고요.",
         "두 무리 모두 똑같이 5.3km를 걸었고 심장 박동도 비슷하게 올랐어요. 몸을 쓴 양은 같고, 눈앞의 길만 달랐어요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 생각을 둘 자리를 따로 만들 때예요.</b>",
         "① 누워서 지난주 대화를 처음부터 다시 돌려 봐요.",
         "② '그때 이렇게 말할걸' 하면서 내 대사를 고쳐 써요.",
         "③ 시계를 보니 한 시간이 지났는데 정해진 게 하나도 없어요.") + "[[K]]" + \
       P("셋 다 마음이 약해서가 아니에요. 생각할 시간과 자리가 없으니 잠자리까지 들어와 앉은 거예요.")
sec4 = P(f"<b>사주에서 한 가지를 끝까지 파고드는 글자를 편인, 손을 움직여 밖으로 꺼내는 글자를 식신이라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "편인이 겉에 있으면 궁금한 게 생겼을 때 바닥까지 파 봐요. 좋은 생각도 여기서 나오는데, 쉬는 밤엔 그 힘이 지난 장면을 파는 데 쓰여요.",
         "식신이 겉에 있으면 머리보다 손이 먼저 움직여요. 생각이 차오르면 요리든 정리든 뭔가를 만들면서 풀어요. 옛 풀이에서 편인은 식신을 막는 글자라, 생각이 길어질수록 손이 멈춘다고 봐요.") + "[[C]]" + \
       P("🔎 1994년 3월 21일 낮 12시생은 甲戌·丁卯·丙午·甲午예요. 병(丙) 일간 기준으로 시 자리에 편인 甲이 보여요.",
         "같은 날 저녁 8시생은 甲戌·丁卯·丙午·戊戌로, 시 자리가 식신 戊로 바뀌어요. 같은 날 태어나도 시 하나로 밤 생각을 다루는 방식이 갈려요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>이렇게 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("일요일 오후", "집에서 휴대폰 보기", "나무 많은 길 한 바퀴"),
             ("낮에 걱정이 떠오를 때", "그 자리에서 곱씹기", "'저녁 7시에 생각하자' 미뤄 두기"),
             ("저녁 7시", "걱정이 올 때마다 붙잡기", "식탁에서 20분만 걱정하기"),
             ("걱정 시간이 끝나면", "누워서 이어 생각하기", "설거지나 빨래 개기로 손 쓰기")])
         + '</tbody></table>' + BL)
sec5 = P("<b>잠들기 4~5시간 전, 저녁에 20~30분짜리 걱정 시간을 따로 잡아 두세요.</b>",
         "영국 맥캐릭 연구진은 걱정이 많은 어른 186명을 14일 동안 살폈어요. 낮에 걱정이 떠오르면 바로 멈추고, 저녁에 정해 둔 걱정 시간으로 미루게 했어요.",
         f"<a href=\"{MCC}\">맥캐릭 팀(2025)</a>의 기록에서 그 시간을 '9시 뉴스 볼 때'처럼 매일 하는 일에 붙여 둔 사람들은, 그냥 미루라고만 들은 사람들보다 하루 걱정하는 시간이 15분쯤 짧았어요.") + TABLE + \
       P(f"생각에게 시간과 자리를 정해 주면, {KW}가 잠자리까지 들어오는 날이 줄어요.",
         "이번 일요일엔 저녁 7시에 '걱정 20분' 알람 하나만 맞춰 보세요.")
sec6 = P("<b>Q. 근처에 공원이 없으면 어떻게 해요?</b>",
         "A. 브랫먼 팀의 풀밭 길도 차가 없는 학교 옆 산책로였어요. 나무 많은 골목이나 하천 길처럼 차 소리 적은 길을 고르세요.") + \
       P("<b>Q. 걱정 시간에 막상 걱정이 안 떠오르면요?</b>",
         "A. 20분을 다 채우지 않아도 돼요. 저녁 자리가 있으니 낮에 '이따 7시에' 하고 넘기기가 쉬워져요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 일요일 밤 생각에 지쳐 월요일 퇴근길까지 무기력하다면, 무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "불", "kick": KW, "hook": ["일요일 밤 걱정", "20분에 몰아 두기"], "sub": "90분 걷기 연구와 사주 편인·식신",
                                "items": ["몇 개 해당", "걱정 20분", "편인·식신"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "똑같이 90분, 5.3km를 걸었어요", ("풀밭 길", "큰길 옆 인도"),
                    [("되씹는 생각", "줄었어요", "그대로예요"), ("심장 박동", "비슷하게 올라요", "비슷하게 올라요"),
                     ("눈에 보인 것", "풀밭과 참나무", "쉴 새 없는 차")],
                    "브랫먼 팀 2015 · 도시에 사는 어른 38명 · 걷기 전후 같은 질문", hi=0)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 일요일 밤은 몇 개 해당돼요?", [("지난 대화 다시 틀기", "누워서 처음부터 재생"),
                                                         ("내 대사 고쳐 쓰기", "그때 이렇게 말할걸"),
                                                         ("한 시간째 그대로", "정해진 게 하나도 없음")], note="2개 이상이면 걱정 시간 따로 잡기")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("파고드는 형", "손으로 푸는 형"),
                    [("예시", "1994.3.21 낮 12시", "1994.3.21 저녁 8시"), ("일간", "병 일간", "병 일간"),
                     ("시 자리", "편인 갑목", "식신 무토"), ("일요일 밤", "지난 장면 파기", "정리하며 풀기"),
                     ("챙길 것", "저녁 걱정 20분", "손 쓰는 일 하나")],
                    "만세력 계산값 · 편인은 끝까지 파고드는 글자, 식신은 손으로 꺼내는 글자", hi=0)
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
    alt = {"S": "90분 걷기 연구 비교 표. 풀밭 길을 걸은 사람들만 되씹는 생각이 줄었고, 큰길 옆 인도를 걸은 사람들은 그대로였어요. 심장 박동은 두 무리가 비슷하게 올랐어요",
           "K": "일요일 밤 반추사고 자가진단 세 칸. 지난 대화 다시 틀기, 내 대사 고쳐 쓰기, 한 시간째 정해진 것 없음. 2개 이상이면 걱정 시간을 따로 잡아요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1994년 3월 21일 낮 12시생은 시 자리가 편인, 저녁 8시생은 식신이에요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹치나요", "세 풀이", "계수", "임수", "게자리", "물고기자리", "놀렌", "혹세마", "스컬린", "할 일 한 가지", "7번",
              "총정리", "기운", "흐름", "에너지", "여유", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ",
              "치료", "진단", "우울", "불면") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N118_TITLE", "반추사고 멈추는 법, 일요일 밤 걱정을 20분에 몰아 두기")
TAGS = ["반추사고", "생각이많을때", "잡생각", "월요병", "걱정많은성격", "일요일밤", "편인", "식신", "십성", "자오선"]
REL = {"id": "n45", "title": "무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지",
       "phrase": "일요일 밤 생각에 지쳐 월요일 퇴근길까지 무기력하다면, 무기력, 퇴근 후 아무것도 하기 싫은 이유와 방전 3가지",
       "url": "https://blog.naver.com/zaoseon/224474813836"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["반추사고", "생각이많을때", "잡생각", "월요병", "걱정많은성격"],
          "keyword_src": "n118 씨앗 요청(12/03 11:51) · kw-volume 결과로 채움",
          "intent": "방법을 알고 싶다", "intent_note": "반추사고가 생각이 많은 것과 어떻게 다른지, 걷기로 줄어드는지, 일요일 밤 자가진단, 사주로 보는 편인·식신, 걱정 시간 잡는 법",
          "first3": "일요일 밤 11시, 금요일 회의에서 한 말이 또 재생돼요. 반추사고는 지나간 장면을 몇 번이고 다시 틀어 보는 생각 습관이에요.",
          "answer_keys": ["내일로 가면 계획, 같은 장면 재생이면 반추", "풀밭 길 90분을 걸은 쪽만 되씹는 생각이 줄어듦", "자가진단 3개 중 2개 이상", "편인은 파고들고 식신은 손으로 풂", "저녁 20~30분 걱정 시간을 매일 하는 일에 붙이기"],
          "community_q": [], "order": toc_q,
          "images": ["90분 걷기 연구 비교(compare)", "일요일 밤 자가진단(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n45", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-19T08:00:00", dt_tbd="CT가 정함(재발행 일정 'n34 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="마음 읽기", done=False, kw_vol=KW_VOL,
                    k131="n118 12/03(K-151 새 글, n34 다시 쓰기)", source="build_naver_118.py (n34 → n118 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
