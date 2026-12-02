"""네이버 n117: 약속 취소가 반가운 마음 새 글 (CT 11/4 재발행 일정 '새 글로 다시 쓰기' n33 → n117, 진행표 docs/네이버_누락글_진행표_2026-11-18.md 스물두째 줄).
- 왜: 노출 안 되는 옛 글 n33(약속 취소가 반가운 마음, 혼자 충전형 성격 풀이)을 새 글로. n33은 건드리지 않는다(K-147·K-178).
- 검색어: n117 씨앗(약속취소·내향인·집순이·혼자있고싶을때·인간관계피로) 12/02 11:5x 요청, kw-volume 결과로 kw_vol 채움.
- 쓰기 전 주입: kcos-motion tools/prompt_builder.py --brand ZS --채널 블로그(먹힌 공식: 자가진단 '몇 개 해당돼요?' · 실험 요약 제목 금지 · TR-26~31).
- 다르게 쓴 것(K-151): n33의 한 줄 요약·세 풀이(화개·계수·처녀/전갈/염소·숫자 7)·몇 개나 겹칠까·월든·소속 욕구·던바 대신
  Leikas & Ilmarinen 2017 「Happy now, tired later?」 J Pers 85(5):603-615, doi 10.1111/jopy.12264 (헬싱키대 저장소 원고 확인 12/02:
  핀란드 대학생 48명, 12일 연속 하루 다섯 번(9:30·12:30·15:30·18:00·21:00) 기록, 외향적으로 행동한 그때는 기분 좋고 덜 피곤 ·
  약 3시간 뒤 피곤이 더 높음(지연 효과 .08), 성격 특성(외향성)에 따라 달라지지 않음),
  Fleeson·Malanos·Achille 2002 JPSP 83(6):1409-1422 (core.ac.uk 원문 확인: 1연구 42명 13일 하루 다섯 번, '모든 참가자가 외향적으로 행동할 때 더 즐거웠다',
  본문 '내향적인 사람이 특히 그때 긍정 정서가 올라감'),
  사주 = 비견(나와 같은 글자, 내 속도를 지키는 글자)과 상관(말과 재주를 밖으로 꺼내는 글자), 예시 같은 날 두 시(1997.3.17 낮 12시 戊午 일간 시 戊 비견 / 오후 6시 시 辛 상관, engine assert).
  그림 compare(연구)·checklist(자가진단)·compare(사주). 표 1개(상황 | 하던 대로 | 이렇게 바꿔서). 연결글 → n42(예민한 사람이 쉽게 피곤한 이유).
- 날짜: CT가 정한다. pages.json dt 는 자리값, dt_tbd 로 표시.
사용: SITE=<zaoseon-site> python3 naver/build_naver_117.py"""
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
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 여덟 글자에 비견·상관이 있는지 궁금하다면</b></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ 1997 . 03 . 17 ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
PID, KEY, PAL = "n117", "117", "y_black_s"   # 예시 일간 戊 = 흙 판 묶음(EL_SET 흙 · y_olive_s n111 · y_black_d n110 · y_gray_s 는 compare 칠한 칸 글자 문제). n116 k_neon_s · n113 y_pink_s · n112 dg_gold_s 와 다른 판(y_black_s 마지막 n101)

# ───────── 계산값과 검산
import datetime as D
sys.path.insert(0, os.path.join(SITE, "engine"))
import engine as E
A = E.compute_saju(D.datetime(1997, 3, 17, 12))["팔자"]
assert A == {"년주": "丁丑", "월주": "癸卯", "일주": "戊午", "시주": "戊午"}, A
assert E.ten_god("戊", A["시주"][0]) == "비견"
assert E.compute_saju(D.datetime(1997, 3, 17, 12, 50))["팔자"] == A                 # 같은 午시 안
B = E.compute_saju(D.datetime(1997, 3, 17, 18))["팔자"]
assert B == {"년주": "丁丑", "월주": "癸卯", "일주": "戊午", "시주": "辛酉"}, B
assert E.ten_god("戊", B["시주"][0]) == "상관"
assert E.compute_saju(D.datetime(1997, 3, 17, 18, 50))["팔자"] == B                 # 같은 酉시 안
print("예시 A 戊午 일간 · 시 戊 비견 / 예시 B 같은 날 오후 6시 · 시 辛 상관 확인")

# ───────── 본문 (n33 문장을 옮기지 않았다)
LEI = "https://doi.org/10.1111/jopy.12264"                                           # Leikas & Ilmarinen 2017
FLE = "https://core.ac.uk/download/281998725.pdf"                                   # Fleeson 외 2002 원문
KASI = "https://astro.kasi.re.kr/life/pageView/5"                                  # 한국천문연구원 음양력 변환
N58 = "https://blog.naver.com/zaoseon/224468727235"   # 십성 뜻 한눈에(노출 '예')
KW = "약속 취소"
head = ["<b>금요일 오후 4시, '오늘 좀 미룰까?' 문자가 왔는데 미안하다는 말보다 '휴' 소리가 먼저 나왔어요.</b>",
        f"{KW}가 반가운 마음은 사람이 싫어서가 아니라, 만나고 난 뒤 찾아올 피곤을 몸이 먼저 알아채는 거예요. 그래서 약속 잡을 땐 신났던 내가 당일 오후엔 핑계부터 찾아요.",
        "핀란드 대학생들이 12일 동안 하루 다섯 번씩 적은 기록을 보면, 이 피곤이 언제 오는지가 꽤 또렷해요."]
toc_q = [f"{KW}가 반가우면 사람을 싫어하는 걸까요?", "그럼 피곤은 언제 몰려와요?", "내 피곤은 몇 개 해당돼요?",
         "사주로 보면 누가 혼자 있는 시간이 더 필요할까요?", "약속을 지키면서 덜 지치려면 뭘 바꾸면 될까요?", "자주 묻는 질문"]
sec1 = P("<b>아니에요. 사람들과 어울리는 그 순간엔 대부분 기분이 좋아져요.</b>",
         "미국 심리학자 윌리엄 플리슨 팀은 대학생 42명에게 13일 동안 하루 다섯 번, 방금 한 시간 동안 얼마나 말하고 어울렸는지와 기분을 적게 했어요.",
         f"결과는 단순했어요. <a href=\"{FLE}\">플리슨 팀(2002)</a>이 본 참가자 모두 활발하게 어울린 시간에 더 즐거웠고, 평소 조용한 사람도 그 시간엔 기분이 크게 올라갔어요.",
         "그러니까 약속 자리에서 웃고 떠든 내 모습은 연기가 아니에요. 진짜 즐거웠던 거예요.")
sec2 = P("<b>약 3시간 뒤예요. 신나게 어울린 만큼 그때 피곤이 더 올라와요.</b>",
         "핀란드 헬싱키 대학교의 리카스와 일마리넨은 대학생 48명에게 12일 동안 아침 9시 반부터 밤 9시까지 하루 다섯 번 알림을 보내 지금 기분과 피곤을 물었어요.") + "[[S]]" + \
       P(f"<a href=\"{LEI}\">리카스·일마리넨(2017)</a>의 기록에서 활발하게 말하고 어울린 그 시간엔 기분이 좋고 덜 피곤했어요. 그런데 바로 다음 알림, 약 3시간 뒤엔 피곤이 더 높게 찍혔어요.",
         "놀라운 건 평소 외향적인 사람도 똑같았다는 거예요. 금요일 저녁 약속 문자가 반갑지 않은 건 내 성격이 이상해서가 아니라, 그 뒤 3시간을 몸이 기억하고 있어서예요.")
sec3 = P("<b>아래 세 가지 중 몇 개인지 세어 보세요. 2개 이상이면 약속 뒤 쉬는 시간까지 같이 잡을 때예요.</b>",
         "① 약속 다음 날 오전 일정은 일부러 비워 둬요.",
         "② 모임 끝나고 집에 오면 말 한마디 안 하고 30분은 누워 있어요.",
         "③ 약속 잡을 땐 신났는데 당일 아침부터 핑계를 찾아요.") + "[[K]]" + \
       P("셋 다 사람을 멀리하라는 신호가 아니에요. 어울린 뒤 몸이 다시 채워질 시간이 모자랐다는 뜻이에요.")
sec4 = P(f"<b>사주에서 나와 같은 글자를 비견, 말과 재주를 밖으로 꺼내는 글자를 상관이라고 해요. 둘 다 <a href=\"{N58}\">십성</a> 가운데 하나예요.</b>",
         "비견이 겉에 있으면 내 속도와 내 방식을 지키려는 힘이 세요. 약속 내내 상대 속도에 맞춰 준 만큼, 끝나고 혼자 정리할 시간이 있어야 다음 약속도 반가워요.",
         "상관이 겉에 있으면 그 자리에서 제일 많이 웃기고 떠들어요. 그러다 집 현관문을 닫는 순간 갑자기 녹초가 돼요.") + "[[C]]" + \
       P("🔎 1997년 3월 17일 낮 12시생은 丁丑·癸卯·戊午·戊午예요. 무(戊) 일간 기준으로 시 자리에 비견 戊가 보여요.",
         "같은 날 오후 6시생은 丁丑·癸卯·戊午·辛酉로, 시 자리가 상관 辛으로 바뀌어요. 같은 날 태어나도 시 하나로 지치는 모양이 갈려요.",
         f"태어난 시까지 넣으면 <a href=\"{KASI}\">음력·절기</a>를 맞춘 여덟 글자에 여섯 운명학을 겹쳐, 쉬는 방식을 보는 자미두수 복덕궁까지 같이 읽어요.") + MID
TD = 'style="padding:10px;border:1px solid #d0d0d0'
TABLE = ('<table style="width:100%;border-collapse:collapse"><tbody>'
         f'<tr><td {TD};text-align:center"><b>상황</b></td><td {TD};text-align:center"><b>하던 대로</b></td><td {TD};text-align:center"><b>이렇게 바꿔서</b></td></tr>'
         + "".join(f'<tr><td {TD}">{a}</td><td {TD}">{b}</td><td {TD}">{c}</td></tr>' for a, b, c in [
             ("금요일 저녁 약속", "2차, 3차까지", "9시에 일어나고 집 가는 길은 혼자"),
             ("주말 이틀", "토요일, 일요일 둘 다 약속", "하루는 아무 약속 없는 날"),
             ("단톡방 모임 수다", "끝까지 다 읽고 바로 답", "다음 날 아침에 한 번에 답"),
             ("미루고 싶을 때", "당일 오후에 '오늘 좀…'", "전날 '이번엔 한 시간만 볼까?'")])
         + '</tbody></table>' + BL)
sec5 = P(f"<b>약속을 잡을 때 끝나는 시간과 그 뒤 3시간을 같이 정하세요.</b>",
         f"{KW} 문자를 기다리는 건 약속 자체보다 끝나고 남는 피곤이 버거워서예요. 끝을 먼저 정해 두면 만나는 동안도 덜 초조해요.") + TABLE + \
       P("오늘 다음 약속 문자 끝에 '나 9시엔 일어날게' 한마디만 붙여 보세요.")
sec6 = P("<b>Q. 약속을 자주 미루면 친구가 서운해하지 않을까요?</b>",
         "A. 당일 취소보다 전날 '짧게 보자'가 훨씬 덜 서운해요. 만나는 시간을 줄이고, 미루는 횟수를 줄이세요.") + \
       P("<b>Q. 저는 내향인인데 억지로라도 나가는 게 나을까요?</b>",
         "A. 어울린 그 시간엔 내향적인 사람도 기분이 올라갔어요. 나가는 날과 쉬는 날을 같은 주에 같이 적어 두세요.")
tail = P("여러분은 위 세 가지 중 몇 개 해당됐나요?", "댓글에 숫자 하나만 남겨 주세요.") + \
       '<p><b>👇 예민해서 사람 만나고 나면 유독 녹초가 된다면, 예민한 사람이 쉽게 피곤한 이유, 감각이 큰 사람의 마음</b></p>'
secs = [sec1, sec2, sec3, sec4, sec5, sec6]

def _have(n): return os.path.exists(os.path.join(HERE, "img", n))
def build():
    for d_ in ("wide", "m1280", "master"): os.makedirs(os.path.join(HERE, "img", d_), exist_ok=True)
    c = V.Ctx(PAL); made = []
    a4 = f"wide/naver_z{KEY}_a1.jpg"   # 표지 항목은 한글만(한자는 글꼴에 없어 네모)
    if not _have(a4):
        V.render(PID + "_new", {"d": "N", "el": "흙", "kick": KW, "hook": ["놀고 3시간 뒤", "몰려오는 피곤"], "sub": "하루 다섯 번 기록한 연구와 사주 비견·상관",
                                "items": ["몇 개 해당", "3시간 뒤", "비견·상관"]}, os.path.join(HERE, "img", a4), PAL)
    made.append(a4)
    nm = {"S": f"naver_z{KEY}_t1.jpg", "K": f"naver_z{KEY}_k1.jpg", "C": f"naver_z{KEY}_t2.jpg"}
    if not _have(nm["S"]):
        DGC.compare(nm["S"], c, "하루 다섯 번, 12일 동안 적었어요", ("어울린 그 시간", "약 3시간 뒤"),
                    [("피곤", "덜해요", "더 올라와요"), ("외향적인 사람", "같아요", "같아요"),
                     ("언제 물었나", "그 시간 알림", "바로 다음 알림")],
                    "리카스·일마리넨 2017 · 핀란드 대학생 48명 · 성격과 상관없이 같았어요", hi=1)
    if not _have(nm["K"]):
        DGB.checklist(nm["K"], c, "내 피곤은 몇 개 해당돼요?", [("다음 날 오전 비우기", "약속 다음 날은 일정 없음"),
                                                       ("말없이 30분", "집에 오면 일단 누워 있기"),
                                                       ("당일 핑계 찾기", "잡을 땐 신났는데 아침부터")], note="2개 이상이면 쉬는 시간까지 같이 잡기")
    if not _have(nm["C"]):
        DGC.compare(nm["C"], c, "같은 날 태어나도 시 하나로 갈려요", ("혼자 정리형", "몰아서 녹초형"),
                    [("예시", "1997.3.17 낮 12시", "1997.3.17 오후 6시"), ("일간", "무 일간", "무 일간"),
                     ("시 자리", "비견 무토", "상관 신금"), ("약속 뒤", "혼자 정리할 시간", "현관에서 바로 녹초"),
                     ("챙길 것", "끝나는 시간 먼저", "다음 날 오전 비우기")],
                    "만세력 계산값 · 비견은 내 속도를 지키는 글자, 상관은 말과 재주를 꺼내는 글자", hi=0)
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
    alt = {"S": "하루 다섯 번 기록 연구 비교 표. 활발하게 어울린 그 시간엔 덜 피곤했고, 바로 다음 알림인 약 3시간 뒤엔 피곤이 더 올라왔어요. 외향적인 사람도 같았어요",
           "K": "약속 뒤 피곤 자가진단 세 칸. 다음 날 오전 비우기, 집에 와서 말없이 30분, 당일 아침 핑계 찾기. 2개 이상이면 쉬는 시간까지 같이 잡아요",
           "C": "같은 날 다른 시에 태어난 두 사주 비교 표. 1997년 3월 17일 낮 12시생은 시 자리가 비견, 오후 6시생은 상관이에요"}
    body = P(*head)
    for i, (q, s) in enumerate(zip(toc_q, secs)):
        for k in "SCK": s = s.replace(f"[[{k}]]", IMG(nm[k], alt[k]))
        body += H(f"{i + 1}. {q}") + s
    body += tail + CTA
    import copy_rules as CR
    for w in ("재미로", "상담", "—", "안녕하세요, 자오선의 정월이에요", "결론부터", "핵심부터", "생년월일만 넣으면 1초", "한 줄 요약", "이 글의 순서", "수비학",
              "공통점", "몇 개나", "겹칠까", "세 풀이", "화개", "처녀자리", "전갈자리", "염소자리", "월든", "소속 욕구", "던바", "충전형",
              "총정리", "기운", "흐름", "에너지", "여유", "편이에요", "상대 쪽", "📚", "해 볼 것", "가상", "예시 장면", "반드시", "무조건", "지도", " 대 ") + tuple(CR.금지어):
        assert w not in re.sub(r"<[^>]+>", " ", body), w
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return body, a4, made

TITLE = os.environ.get("N117_TITLE", "약속 취소가 반가운 이유, 신나게 놀고 3시간 뒤 몰려오는 피곤")
TAGS = ["약속취소", "내향인", "집순이", "혼자있고싶을때", "인간관계피로", "사회성", "비견", "상관", "십성", "자오선"]
REL = {"id": "n42", "title": "예민한 사람이 쉽게 피곤한 이유, 감각이 큰 사람의 마음",
       "phrase": "예민해서 사람 만나고 나면 유독 녹초가 된다면, 예민한 사람이 쉽게 피곤한 이유, 감각이 큰 사람의 마음",
       "url": "https://blog.naver.com/zaoseon/224447837285"}
KW_VOL = (json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))["posts"].get(PID) or {}).get("씨앗") or {}
INTENT = {"keywords": ["약속취소", "내향인", "집순이", "혼자있고싶을때", "인간관계피로"],
          "keyword_src": "n117 씨앗 요청(12/02 11:5x) · kw-volume 결과로 채움",
          "intent": "이유를 알고 싶다", "intent_note": "약속 취소가 반가운 게 사람이 싫어서인지, 피곤은 언제 오는지, 내 피곤 자가진단, 사주로 보는 비견·상관, 약속 잡는 법",
          "first3": "금요일 오후 4시 '오늘 좀 미룰까?' 문자에 '휴'. 약속 취소가 반가운 마음은 만난 뒤 찾아올 피곤을 몸이 먼저 알아채는 거예요.",
          "answer_keys": ["어울리는 그 순간엔 대부분 기분이 좋아짐", "약 3시간 뒤 피곤이 더 올라옴(외향적인 사람도 같음)", "자가진단 3개 중 2개 이상", "비견은 혼자 정리, 상관은 몰아서 녹초", "하던 대로/이렇게 바꿔서 표"],
          "community_q": [], "order": toc_q,
          "images": ["하루 다섯 번 기록 연구 비교(compare)", "내 피곤 자가진단(checklist)", "같은 날 두 시 사주 비교(compare)"],
          "related": "n42", "cta": PID, "experience": [], "applied": True}

if __name__ == "__main__":
    body, a4, made = build()
    reg = json.load(open(MP.REG, encoding="utf-8"))
    assert PID not in reg or not reg[PID].get("done"), "이미 예약 끝난 글"
    reg[PID] = dict(dt="2027-02-18T18:00:00", dt_tbd="CT가 정함(재발행 일정 'n33 다시 쓰기' 자리, 진행표 11/18). 이 날짜는 자리값", title=TITLE, tags=TAGS, body=body,
                    cover=a4, related=REL, thumbs=None, cid=None, clips=None, category="관계 읽기", done=False, kw_vol=KW_VOL,
                    k131="n117 12/02(K-151 새 글, n33 다시 쓰기)", source="build_naver_117.py (n33 → n117 새 글)")
    json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ic = json.load(open(os.path.join(HERE, "intent_cards.json"), encoding="utf-8")); ic["cards"][PID] = INTENT
    json.dump(ic, open(os.path.join(HERE, "intent_cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = reg[PID]
    MP.write_page(PID, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
    MP.write_index()
    import k151_check as K
    print(PID, len(TITLE), "자 제목 · 본문 글자", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "· 사진", made, "· K 검사", K.check(PID, v))
