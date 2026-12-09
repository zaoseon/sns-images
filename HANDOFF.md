> **네이버 원고 고칠 때(10/15): 사이트 HTML(zaoseon-site public/naver)만 고치지 말고 원본 `naver/pages.json`을 고친 뒤 `make_page.render_all()`로 다시 만든다.** HTML만 고친 것(patch_alt·add_sources·기준일)은 다시 만들 때 사라졌다. AI 브리핑 N2(질문형 소제목)=`naver/n2_apply.py`+`n2_edits.json`, N3·N7·N8=`naver/aibrief_src.py`, N10(렌즈, 계산 값만)=`naver/n10_lens.py`, 줄 정리=`naver/fix_lines.py`(→`line_overrides.json`). 본문 개념 도식·실제 화면 시안=`naver/concept_img.py`(새 이름 `_p`·`_s`만 추가).
> **[필독] 언어 규칙(대표 10/14·10/15 거듭 지시, 모든 세션·예약 작업 공통):** 대표에게 하는 답변·결과 보고·휴대폰 알림·상태 메시지·기록은 **전부 한국어**로 쓴다. 영어로 쓰지 않는다(코드·파일 이름·고유명사만 예외).

> **먼저 `docs/콘텐츠_제작_인계_2026-10-04.md`를 읽는다**(무엇을 언제 만들었는지·일정표·대표가 할 일·열린 일). 아래는 시간순 작업 일지다.

> **연결글 주소 빠진 발행 글 8편 (10/17 서브 노트북):** n64 n16 n18 n48 n21 n24 n30 n33 은 원고 `related.url`이 비고 카드 목록(zaoseon-site `data/naver_related_cards.json`)에 없어 카드 자리가 0개였다. 주소는 zaoseon-site `tools/naver_kit/update-plan.json`의 발행 글 주소로 채움. **발행 글의 연결글 주소를 찾을 때는 `data/naver_urls.json`만 믿지 않는다** — 10/17 10:18 동기화가 34개를 2개로 지웠다(복구함, ③에 알림). 그래서 `make_page.render_all()`이 먼저 `urls_guard()`로 주소 목록 수를 잰다 — 발행 글(published.json)의 80% 밑이면 멈춘다(넘기려면 ZS_URLS_OK=1).

> **네이버 글 끝·CTA 배너 (10/17 대표, 서브 노트북 점검):** 글 끝은 `… > 링크 카드 > CTA 배너`(K-118, 원본은 `naver/tail_order.py`, 생성기 안전장치 `make_page.cta_last`). 연결글은 👇 유도 문구 한 줄만, 제목 줄 없음 — 링크는 그 👇 줄에(K-119, `format_body`·`format_v2.link_guide`·`related_cards`). CTA 배너는 `naver/cta_banner.py`가 그리는 `naver_cta5_`(1280x400, 제목 57px·부제 50px 이상, 규격 `channel_specs.naver_cta_banner`, K-120). 새 판은 번호를 올려 새 이름으로만. 자세히: zaoseon-site `docs/네이버_발행글_차례와배너_2026-10-17.md`.

> **① 자동 실행 11/26 11:45 — 시안 C v4·B·G 클립판 렌더 막힘:** C v4 는 `기법_검사`(sian_g9 와 4개 겹침, v4 가 '방사형'을 목록에 새로 적음), B·G 는 K-310 릴스 기본 효과 게이트(예외 목록 `kcos-motion:specs/reel_core_fx.json` 에 b9·g9 빠짐)로 막혀 영상 없음. B·G `ad_v4.html`(v3 + coverT 0.8)만 올림(b29d712). 관문 우회 안 함. 판단은 CT(zaoseon-site ops/to-dev.md 맨 위 [열림 11/26], to-content [막힘 11/26] 권장안). 채널 여럿 렌더(`--채널=reel,naver_clip`)는 이름에 _채널이 붙어 기법_검사가 자기 옛판과 비교해 막히니 채널마다 따로 `--출력=` 으로 돌린다.

> **① 자동 실행 12/06 11:45 — n120 통과·n121:** n120 kw_vol 채움(kw-volume 12/05 20:46, 호기심 1,870) → queue --check 통과(68ab512). 네이버 새 글 n121(←n36 작심삼일, `naver/build_naver_121.py`, 69d7348, 판 p_red_s, 연결글 n58) — 랠리 2010 EJSP(core.ac.uk 원문)·골비처 1997 JPSP(스탠퍼드 원문 PDF)·정재/겁재 예시 1993.5.5 · 검색량만 대기(씨앗 12/06 11:49 요청). 주의: K-162 정의 문장은 핵심어 뒤 60자 안에 '…예요.'로 끝나야 함(긴 '~가 아니라, ~' 한 문장은 걸림) · 표지 칩 글은 6자 안팎(7자 '시간·자리 한 줄'은 칩 밖으로 넘침). 다음: n121 kw_vol → --check, n53.
> **① 자동 실행 12/05 11:45 — n120:** 네이버 새 글 n120(←n25 호기심, `naver/build_naver_120.py`, 41b06cd, 판 m_soft_s, 연결글 n58) — 그루버 2014 Neuron(PMC 본문)·캐시던 2018 다섯 갈래·정인/편인 예시 1995.4.16 · 검색량만 대기(씨앗 12/05 요청). 다음 진행표 순서 n36.
> **① 자동 실행 12/04 11:45 — n118 검색량·n119:** n118 kw_vol 채움(월요병 1,160, d30ee8e) → queue --check 통과. 네이버 새 글 n119(←n35 월요병, `naver/build_naver_119.py`, eb02aa9, 판 dg_gold_s, 연결글 n45) — 검색량만 대기(씨앗 12/04 요청). 근거는 스톤 2012(초록·갤럽 해설)·마시캄포 2011 JPSP(저자 누리집 PDF). 불안 감소는 원문에서 없음이라 본문에 안 씀. 다음: n119 kw_vol → --check, n36.

> **① 자동 실행 12/03 11:45 — n118:** 네이버 새 글 n118(←n34 반추사고 멈추는 법, `naver/build_naver_118.py`, ec9b924, 판 p_black_s, 연결글 n45) — 검색량만 대기(씨앗 12/03 11:51 요청). 근거는 브랫먼 2015 PNAS(UL 저장소 PDF 열림, PMC는 캡차로 막힘)·맥캐릭 2025(White Rose PDF). 잠 효과는 원문에서 차이 없음이라 본문에 안 씀. n117 kw_vol 은 12/02 19:45 에 이미 채움(217d93b). 다음: n118 kw_vol → --check, n35.

> **① 자동 실행 12/02 11:45 — n116 통과·n117:** n116 kw_vol 채움(권태기 7,340·권태기극복 870) → queue --check 통과(4443654). 네이버 새 글 n117(←n33 약속 취소가 반가운 이유, `naver/build_naver_117.py`, 9d5e7a3, 판 y_black_s, 연결글 n42) — 검색량만 대기(씨앗 12/02 11:5x 요청). 원문 확인은 WebSearch·WebFetch 로(헬싱키대 저장소·core.ac.uk PDF 열림). kcos_gate 블로그 검사는 원고 머리에 `제목:`·의도 카드 6칸·`차별점:` 줄을 붙인 md 로 잰다. 다음: n117 kw_vol → --check, n34.

> **① 자동 실행 12/01 11:45 — n113 통과·n116:** n113 kw_vol 채움(설득력 180·말잘하는법 910) → queue --check 통과(863b2ef). 네이버 새 글 n116(←n30 권태기 오는 이유, `naver/build_naver_116.py`, 2a418db5, 판 k_neon_s, 연결글 n91) — 검색량만 대기(씨앗 12/01 11:5x 요청). n114·n115 는 통합 방(㉞ v3)이 씀. 주의: 엔진 돌리기 전에 zaoseon-site `sh tools/setup_engine.sh`(ephem·pyswisseph) · PubMed·Crossref 는 이 컨테이너 프록시가 막아 원문 숫자 확인을 못 하면 그 숫자는 안 쓴다(에런 2000은 제목 결과만). 다음: n116 kw_vol → --check, n33.

> **① 자동 실행 11/30 11:45 — n112 통과·n113:** n112 kw_vol 채움(kw-volume 11/29 20:47, 우유부단 15,340) → queue --check 통과(74da259). 네이버 새 글 n113(←n27 설득력 있는 사람 특징, `naver/build_naver_113.py`, 743e81b, 판 y_pink_s, 연결글 n41) — 검색량만 대기(씨앗 11/30 11:5x 요청). 주의: 👇 줄은 make_page 가 첫 쉼표 앞까지만 사이트 원고에 남기므로 연결글 핵심어(낯가림)를 첫 쉼표 앞에 둔다 · MC-01 은 따옴표 안 '붙어 있다'는·'들어줬다'는 도 막음 · compare 표 왼쪽 머리글은 4글자 안(두 줄 되면 위 칸과 겹침). kcos_gate blog 는 md 머리에 제목:~차별점: 줄. 다음: n113 kw_vol → --check, n30.

> **① 자동 실행 11/29 11:45 — n111 통과·n112:** n111 kw_vol 채움(kw-volume, 몰입 6,210) → queue --check 통과. 네이버 새 글 n112(←n31 결정이 느린 이유, `naver/build_naver_112.py`, 99866d8, 판 dg_gold_s, 연결글 n44) — 검색량만 대기(씨앗 11/29 요청). 주의: style_gate EM-01('막막했다')·MC-01('됐다', 따옴표 안 입말도)은 대기표 관문이 블로그에도 막음 → '됐어'·'지친다는'으로. naver_expr_audit '으로 읽어요' 걸림. 머리 키워드가 노출 글과 겹치면(결정장애=n44) 제목 핵심어를 비켜 쓰고 그 글을 연결글로. kcos_gate --mode blog 는 md 머리에 검색어~연결글·차별점 줄을 붙여야 BG-25·26 통과. 다음: n112 kw_vol → --check, n27.

> **① 자동 실행 11/28 11:45 — n110 통과·n111:** n110 kw_vol 채움(kw-volume 11/27 21:02, 압박감 550) → queue --check 통과. 네이버 새 글 n111(←n29 혼자 일할 때, `naver/build_naver_111.py`, 7b2faa2, 판 y_olive_s) — 검색량만 대기(씨앗 11/28 요청). 주의: `copy_rules.내부말`에 '초안'이 있어 본문에 못 씀(정리·글로). compare 열 머리글은 9자 안팎으로(14자면 두 칸이 겹침). 👇 연결글 줄은 쉼표 앞 문구에 연결글 제목 첫 낱말(이번엔 '예민')이 있어야 queue 관문 통과. 다음: n111 kw_vol → --check, n31.
>
> **① 자동 실행 11/27 11:45 — 시안 G 클립·n110:** `ZS_FX_OK=1`(대표 11/26 승인, 커밋에 사유)로 `2026-reels-test/sian_g9/sian_g9_v4_clip.mp4` 렌더(13.8초·-16.09 LUFS, 217c8f0) → 시안 A·B·C·G v4 클립판 모두 있음, 게시 등록은 노션 ㉕ 뒤 실키. 네이버 새 글 n110(←n24 압박감, `naver/build_naver_110.py`, 37ee0cc) — 검색량만 대기. 주의: 표지 판 `y_gray_s` 는 compare 칠한 칸 글자·바탕이 같은 색(31,32,35)이라 글자가 안 보임 → 쓰지 않기. 다음: n110 kw_vol → --check, n29.
>
> **① 자동 실행 11/25 11:45 — 클립 재개 첫 편·n109 통과:** 시안 A를 지금 관문(K-291 판 검사 포함)으로 다시 렌더 → `2026-reels-test/sian_a9/sian_a9_v4.mp4`(릴스)·`sian_a9_v4_clip.mp4`(네이버 클립, `ad_v4.html` 에 `coverT=0.8` 만 더해 표지 관문 K-205 통과)·`sian_a9_v4_clip_cover.jpg`. 승인 전이라 post_clips.json·reel_swaps 는 안 건드림 — 노션 검수는 CT(허브 404). 렌더에는 `pip install ephem pyswisseph mido` + `apt-get install fluidsynth fluid-soundfont-gm` 가 필요했음(클라우드 새 컨테이너). n109 kw_vol 채움, 대기표 검사 통과. 다음: n24 새 글, 시안 B·G 클립판.
> **① 자동 실행 11/21 19:45 — 점검만(원고 변경 없음):** 공개 전 12편(n93~n105 중 대기표 11편·n105) 본문에 `📚 <b>출처 N</b>` 줄이 2개씩 있고, n107(6ed4f96)은 그 줄을 빼고 링크를 말 속에 걸었다. 두 방식 중 무엇으로 맞출지 대표 결정 대기(zaoseon-site ops/to-content.md 11/21 19:45). kw-volume 예약이 11/21 12:07·18:07 돌지 않아 n105 검색량 없음, n106(←n19) 미작성.
> **① 자동 실행 11/21 11:45 — 대기표 밖 5편 문체 v1 · n105(진행표 12번째 n61):** ① `naver/fix_style_v1.py` 표에 n94·n99·n100·n102 더함(목차 짧은 이름·문장, n99 제목 끝 '흐름'→'변화' — TITLE 표). ② n101 은 '누르다'(ABS-05 막음)가 그림 글자에도 있어 `build_naver_101.py` 를 고쳐 다시 만듦: 오행 극 = '이기다', 그림 새 이름 a6·y4(f)·s4(f)(옛 a5·y3·s3 그대로), `diagrams_k131b.cycle5(press=...)` 범례 인자(기본값 옛 글자). ③ 새 글 **n105 ← n61** `naver/build_naver_105.py` — 「당사주 보는 법, 음력 생일로 네 별 세는 순서와 1월생 예시」(34자, 운명학 사전). 세는 순서(백과사전 E0013895: 해 자리 → 정월부터 생월 → 하루부터 생일 → 자시부터 생시), 예시 양력 1991.2.10 오전 10시 = 음력 1990.12.26 말띠 천복·천문·천복·천수 대 입춘 기준 양띠 천역·천복·천역·천귀(assert), 역사의 끝 착각(Quoidbach 외 2013), 그림 route·compare·checklist(판 p_black_s), 연결글 n78. 엔진 실행에 ephem·pyswisseph·korean_lunar_calendar 필요(`sh tools/setup_engine.sh`). 관문은 검색량만 남음(kw n105 요청). 패치 20261121a·20261121b.
> **① 자동 실행 11/20 19:45 덧붙임 — 대기표 5편 문체 규격 v1 고침:** 11/20 14:55 대표 지시로 대기표 관문에 문체 규격 v1(style_gate)이 붙어, 이미 대기표에 있던 n97(11/21)·n96(11/22)·n95(11/23)·n98(11/24)·n93(11/25)이 막혔다. `naver/fix_style_v1.py` 가 pages.json 본문만 고친다(목차를 짧은 이름으로 — 소제목 질문과 같은 줄이 RP-01, 기운·흐름·편이에요·라는 뜻이에요·에 있어 문장 7곳). dt·제목·태그·그림·연결글 그대로. **build_naver_93/95/96/97/98.py 를 다시 돌리면 옛 문장으로 돌아간다** — 다시 돌릴 일이 있으면 fix_style_v1 의 TOC·FIX 를 옮긴다. 남은 막힘: n94·n99·n100·n101·n102(대기표 밖, 다음 실행).
> **① 자동 실행 11/20 19:45 (진행표 10·11번째 n64·n13):** ① 네이버 **n103 ← n64** `naver/build_naver_103.py` — 「2027년 호랑이띠 운세, 삼재 들기 전 한 해 언제 움직일까」(34자, 2027 운세). 2028 戊申 들삼재·2029 己酉 눌삼재·2030 庚戌 날삼재·2031 입춘 끝(engine assert), 丁 = 나무가 키우는 글자·未 = 거두는 글자, 끝내 둘 일 세 가지, 달 6·10·11 / 8·9(tti_extra tiger, 절기 assert), 예시 2010.2.3 소띠·2.5 호랑이띠, 심리 = 실행 의도(Gollwitzer & Sheeran 2006, 94개 연구·8,000명 넘게·d=0.65 — 수치는 같은 연구실 2009 장에서 확인), 그림 route·monthgrid·twopanel(판 k_neon_s), 연결글 n81. 검색량 호랑이띠운세 16,480(plan_삼재). ② 네이버 **n104 ← n13** `naver/build_naver_104.py` — 「생년월일 운세, 음력 생일 넣는 법과 윤달생이 확인할 1가지」(33자, 운명학 사전). '같은 날 다른 시간'은 n75·n78, 여섯 운명학은 n88이 이미 써서 **음력 생일 넣는 법**으로 주제를 잡음. 음력 1993.3.15 오전 10시 → 양력 4.6 癸酉·丙辰·丁巳·乙巳 대 숫자 그대로 3.15 癸酉·乙卯·乙未·辛巳, 윤3월 15일 → 5.6 丁巳 달, 윤달 해 16개(19년 7번 assert), 음력 3/15의 양력 날짜 2025~2028, 하루 출생 약 651명(통계청 2024 23만 8,300명), 그림 compare·route·checklist(판 m_young_s), 연결글 n87. 엔진 실행에 `pip install ephem korean_lunar_calendar` 필요. **새 관문: 문체 규격 v1(style_gate, 블로그)이 대기표 관문에 붙어 목차 줄과 소제목 줄이 같으면 '같은 문장 두 번'(RP-01)으로 막는다 → 목차는 짧은 이름(TOC_S), 소제목은 질문.** 둘 다 k151·naver_expr_audit·natural_audit·style_gate 0, `naver_queue_add.py --check` 통과. 패치 20261120b.
> **① 자동 실행 11/20 11:45 (진행표 8·9번째 n28·n26):** ① 네이버 **n101 ← n28** `naver/build_naver_101.py` — 「사주 궁합 보는 법, 일간이 합이 되는 5쌍과 두 사람 예시」(33자, 관계 읽기). 일간 오행 키움·누름 → 천간합 다섯 쌍(다섯 쌍 모두 오행으로는 양 글자가 음 글자를 누르는 사이, assert), 예시 두 사람 1996.3.8 낮 12시 丙子·辛卯·甲辰·庚午 / 1994.7.22 낮 12시 甲戌·辛未·己酉·庚午(일간 甲己 합·일지 辰酉 육합, engine assert), 2027 丁壬 합, 심리 = 실제 닮음 대 느낀 닮음(Montoya·Horton·Kirchner 2008 JSPR, 313개 연구·460개 효과, 초록 확인), 그림 cycle5·compare·bignum(판 y_black_s), 연결글 n72. 검색량 사주궁합 7,790·천간합 910. ② 네이버 **n102 ← n26** `naver/build_naver_102.py` — 「짝사랑 티가 안 나는 이유, 5분 대화 실험과 사주 표현 글자」(35자, 관계 읽기). 식상(식신·상관) = 표현 글자, 일간별 식상 오행 표, 예시 1993.12.10 오전 8시 癸酉·甲子·乙丑·庚辰(乙인데 불이 지장간까지 없음, assert), 호감 격차(Boothby 외 2018 Psychological Science, 5분 대화 실제 5.82·짐작 5.17, PDF 본문 확인), 2027 丁 = 乙 식신·甲 상관, 巳·午 달 5/6~7/6(절기 assert), 그림 ladder·vbar·chat(판 g_ivory_s), 연결글 n91. 첫 검색어 묶음이 전부 100 아래라 짝사랑 5,370·식신 3,760 으로 제목·태그를 바꿈. 둘 다 k151·naver_expr_audit(6건 고쳐 0)·natural_audit 0, `naver_queue_add.py --check` 통과. **주의: 👇 연결 유도 문구의 쉼표 앞 부분에 연결글 제목 핵심어(앞 두 글자)가 있어야 사이트 원고 관문이 통과해요(make_page 가 쉼표 앞만 남김).** 패치 20261120a.

> **① 자동 실행 11/19 19:45 (진행표 6·7번째 n07·n21):** ① 네이버 **n99 ← n07** `naver/build_naver_99.py` — 「연애 스타일 사주로 보는 법, 일간 다섯 갈래와 2027년 흐름」(35자, 관계 읽기). 연애 스타일 여섯 가지(Hendrick & Hendrick 1986, 42문항·807명·567명, 초록 확인), 일간 오행 다섯 갈래 × 음양(먼저 다가감/맞춰 감), 예시 1995.6.12 오후 3시 乙亥·壬午·甲戌·壬申(engine assert), 2027 丁의 일간별 십성(ten_god assert), 그림 bignum·ladder·checklist(판 m_soft_s), 연결글 n58. 애착 유형은 n39와 겹쳐 안 씀. 검색량 연애스타일 370. ② 네이버 **n100 ← n21** `naver/build_naver_100.py` — 「역마살 뜻, 혼자 여행이 좋은 사주와 2027년 떠나기 좋은 달」(35자, 운명학 사전). 역마 띠 묶음 표·일지 기준, 예시 1994.9.3 오후 2시 甲戌·壬申·壬辰·丁未(개띠→申 월지에 있음, assert), 혼자 15분 실험(Nguyen·Ryan·Deci 2018 PSPB, 본문 PDF 확인), 2027 역마 달 네 칸(절기 assert: 寅 2/4~3/5 · 巳 5/6~6/5 · 申 8/8~9/7 · 亥 11/8~12/6), 그림 exp·quad·checklist(판 dg_gold_s), 연결글 n79. 검색량 역마살 14,320·혼자여행 3,550. 둘 다 k151·naver_expr_audit·natural_audit 0, `naver_queue_add.py --check` 통과. **주의: `diagrams_k131c.quad` 글에 줄바꿈(\\n) 넣으면 멈춰요. 그림 안 한자는 명조로 섞여 보여 한글로 씀.** 패치 20261119b.
> **① 자동 실행 11/19 11:45 (진행표 4·5번째 n51·n16 · n96 검색량):** ① 네이버 **n97 ← n51** `naver/build_naver_97.py` — 「별자리 운세 보는 법, 12별자리 날짜가 해마다 바뀌는 이유」(33자, 운명학 사전). 경계 시각을 swisseph 로 직접 계산(태양 황경 30°마다, 한국 시각, assert: 2026 전갈 10/23 18:37 · 2027 전갈 10/24 00:32 · 해마다 약 6시간 늦어짐), 2027 경계 12줄, 경계 = 24절기 중기(engine 절기 표는 節만 있어 中氣는 swisseph), 읽는 순서 태양·달·상승, Pew 2025(9,593명 중 28%), 그림 bignum·compare·ladder(판 m_young_s), 연결글 n82. ② 네이버 **n98 ← n16** `naver/build_naver_98.py` — 「눈물이 많은 사람, 울고 나면 편해질까요 35개국 연구와 사주」(34자, 마음 읽기). 감각 처리 민감성(Aron & Aron 1997, 7개 연구·27문항), 울음 연구 정리(Gračanin 외 2014: 35개국 회상 대부분 vs 일기 약 30%), 물 글자 壬癸亥子 개수, 예시 1993.11.24 오전 10시 癸酉·癸亥·己酉·己巳(물 3, engine assert), 12월 子월·2027 丁未, 그림 exp·counter·checklist(판 k_white_s), 연결글 n87. `diagrams_k131c.exp` 에 tag 인자(기본 '실험', 연구 정리는 '연구 정리'). ③ n96 검색량 받아 pages.json kw_vol 채움. 셋 다 `naver_queue_add.py --check` 통과. **주의: 제목 '…편해질까'는 K-233 질문 검사(LONG_Q)에 안 걸려요 — '까요'로. 👇 줄은 쉼표 앞부분에 연결글 제목 첫 낱말(예: '사주')이 있어야 해요.** 패치 20261119a.

> **① 자동 실행 11/18 19:45 (n94 용도 넓힘 · 진행표 3번째 n17 · 주제 은행):** ① 네이버 **n94** `naver/build_naver_94.py` 고침 — 대표 11/18 18:07 '손없는 날이 꼭 이사에만?'. 제목 「2026년 12월 손없는날, 이사·결혼·개업 날짜 한눈에」(31자), 첫 3줄에 용도 넓힘, 2절 뒤 「이사 말고 결혼·개업·계약에도 쓸까요?」 절(순서 = kw son_uses_1118 결혼 300 > 개업 15 > 계약·입주·인테리어 10), FAQ '앱마다 손없는날이 다른 이유'(지식iN 질문), 그림·표지 그대로. ② 네이버 **n96 ← n17** `naver/build_naver_96.py` — 「재회운 2027, 헤어진 사람이 다시 생각나는 이유와 연인 자리」(35자, 관계 읽기). 첫 줄 재회운 정의, 연인 자리 = 일지, 2027 未와 일지 관계(ny_facts.ji_rel assert: 午 육합·亥卯 반합 / 丑 충·형 / 子 원진·해 / 戌 형 / 寅辰巳申酉未 없음), 12월 子월(대설 12/7 11:52), 예시 1995.3.16 오전 9시 乙亥·己卯·丙午·癸巳(낮 12시는 午시라 일지 午와 자형이 겹쳐 오전 9시로), 심리 = 관계 되돌림 Halpern-Meekin 외 2013(DOI 10.1177/0743558412464524, 17~24세 792명 약 45%), 그림 bignum·fork·checklist + 표지 a5(판 y_pink_s), 연결글 n83. 👇 줄 앞부분에 연결글 핵심어('궁합')가 있어야 사이트 원고 관문을 지나요(make_page 가 쉼표 앞만 남김). 검사 k151·표현·입말 0, 대기표 관문은 **검색량만 막힘**(zaoseon-site kw_volume_request n96 요청). 둘 다 패치 20261118b. **다시 한 번: cover_v3 items 에 한자 넣지 말 것 — 이번에도 a4 가 네모로 나와 a5 로 다시 그림.**

> **① 자동 실행 11/18 11:45 (CT 11/18 11:3x 누락 글 진행표 · 승인분 예약):** ① 네이버 **n93 ← n23** `naver/build_naver_93.py` — 「서운함 참다가 터지는 이유, 사주 창고 글자 4개가 열리는 날」(34자, 관계 읽기). 천간(겉)·지지(속), 창고 글자 辰戌丑未(지장간 appx.JJG), 충으로 열리는 날 2026년 12월(辰 2·14·26 / 戌 8·20 / 丑 11·23 / 未 5·17·29 — 일지 기준, engine assert), 예시 1995.1.10 낮 12시 甲戌·丁丑·辛丑·甲午(식상 癸가 丑 속에만), 심리 = 표현 억제(Butler 외 2003 · Srivastava 외 2009 278명), 그림 iceberg·quad·exp·checklist(판 y_black_d), 연결글 n58, 배너 naver_cta12_n93_v_navy. ② 네이버 **n95 ← n06** `naver/build_naver_95.py` — 「2027년 소띠 운세, 양띠와 부딪히는 해 언제 움직이면 좋을까」(35자, 2027 운세). 丑未 충 = 창고가 열림, 丁 = 문서·도움, 움직일 달 5·9·12 / 쉬어 갈 6·7(tti_extra ox, 절기 assert), 태어난 해별 하늘 글자, 예시 1997.1.20 쥐띠·2.10 소띠, 심리 = 새 출발 효과(Dai 외 2014, diet 검색 새해 +82.1%), 그림 fork·ladder·vbar(판 y_olive_s), 연결글 n83, 배너 naver_cta12_n95_v_navy. 둘 다 k151·naver_expr_audit·natural_audit 0, `naver_queue_add.py --check` 통과. 번호 n94 는 11/17 콘텐츠 계획 글이 이미 씀. 날짜·대기표는 CT. ③ 스레드 아침 일진 threads-am-1117-1123 승인(11/18 10:23) → Metricool 432312550·558·565·572·577(11/19~23 08:00) 예약, 카드 done. 주의: 판 **y_gray_s 는 pillfg=acc(31,32,35)라 칠한 칸·출구 상자 글자가 안 보여요**(iceberg·quad·exp 실측) — 쓰지 말 것. cover_v3 표지 items 에 한자를 넣으면 글꼴이 없어 네모로 나와요(한글 읽기로).

> **① 자동 실행 11/17 19:45 (승인분 예약 · 콘텐츠 계획 네이버 새 글 첫 편):** ① 운영앱 승인(11/17 14:12) reeltest-1126 → Metricool **431267128**(11/26 17:00 인스타 릴스, 피드 표시·표지 1500ms) 예약, 카드 done. ② 아침 일진 threads-am-1117-1123 은 승인이 아니라 '다시 잡기 11/28 20:00'(11/17 14:54)이 눌려 예약 안 함 — 대표 결정 필요로 to-content 에 적음. ③ 네이버 **n94 2026년 12월 손없는날**(콘텐츠 계획 11/23 칸) `naver/build_naver_94.py` — 제목 「2026년 12월 손없는날, 주말 이사 날짜와 손 방향 한눈에」(34자, 절기 이야기). n93 은 재발행 일정의 n23 다시 쓰기 자리로 비워 둠. 음력·절기·월주 assert(korean_lunar_calendar·engine, pyswisseph 필요), 그림 calendar·compass·checklist·vbar(판 p_purple_s), 글별 배너 naver_cta12_n94_v_violet, 연결글 n81. k151 0 · naver_expr_audit 0 · `naver_queue_add.py n94 --check` 통과. 날짜·대기표는 CT. ④ 삼합(11/15) 48시간 숫자 `zaoseon-site data/릴스_공식.json`(27시간 값과 같아 Metricool 갱신 여부 확인 못 함).

> **① 자동 실행 11/17 11:45 (아침 일진 다시 만들기 · 승인분 예약 · 릴스 시안 A):** 대표 11/16 21:22 결정대로 스레드 아침 일진을 11/17~11/23 일곱 편 새 카드 **threads-am-1117-1123**(new, 원본 `content/threads_am/am_1117_1123.json`)로 바꾸고 옛 카드 threads-am-1116-1122 는 cancel. 11/17~22 글은 옛 카드 그대로, 11/23 신축일 한 편 새로(쥐·뱀·닭). 일진은 engine.day_pillar 로 다시 셈. 승인된 reeltest-1125 → Metricool **430937112**(11/25 17:00). 시안 A **sian-a-dec**(wait, 대표 확인용·예약 안 함): `2026-reels-test/sian_a_dec/ad.html` → `sian_a_dec.mp4`(10초, 12띠 격자에서 12/7 대설 쥐의 달 기준 짝 소·한 팀 용·원숭이·쥐·말 조심이 차례로 켜짐, 첫 줄 질문형 비교 편, 판 v_navy). 관문 팁: 빛번짐 검사는 배경과 20~100 다른 넓은 면이 한 글자짜리 글 밑을 덮으면 막는다 — 칸 바탕은 배경과 20 이내(#1C3A55 on #102A43)로. 렌더에는 sparse 에 `ads`(fx_log.json)가 있어야 함. 남은 시안 B·C·G 는 다음 실행.

> **① 자동 실행 11/16 19:45 (릴스 실험 마지막 칸 11/26 · 승인분 예약):** 승인된 reeltest-1124(11/24 일간 무)를 Metricool 429879471 로 예약. `2026-reels-test/gyeong/ad.html` → `reel_1126_gyeong.mp4`(15초, 형식 D 설명: 칭찬 낱말 슬롯이 '진짜 잘했다'에서 멈춤 → 선으로 그린 바위에 쇠빛 → '내가 한 말/상대에게 닿은 말' 위아래 비교(서리 낀 말풍선) → 좋은 점 상자가 아쉬운 점 상자를 낳음), 글은 3회차 경 문장 그대로, 판 w_ink, 카드 reeltest-1126(new). 관문 팁: 균형 검사는 장면 첫 0.25초 프레임도 재므로 그림이 글과 같이 처음부터 보여야 하고, 두 줄 제목의 줄 사이도 '블록 사이'로 잡혀 그림과의 간격을 그 2.5배 안으로. 다음 칸(11/27~)은 콘텐츠 계획 11/21~12/13 차례. 48시간 숫자: 불 채움, 삼합은 11/17 19:45.

> **① 자동 실행 11/13 11:45 (릴스 실험 11/18 칸 · K-187·K-188·K-197):** `2026-reels-test/gab/ad.html` → `reel_1118_gab.mp4`(15초, 형식 B 진짜 숫자: 열 글자 슬롯이 甲에서 멈춤 → '열 명 중 한 명꼴'(일간 열 가지가 날마다 도는 계산, 지어낸 통계 아님) · 점 물결 위 나무 자람 · 배터리 100→15 · 월~금 칸에 '쉼' 꽂기 · 끝 '내 첫 글자도 갑일까?'). 글은 `2026-ilgan3/build.py` REELS 갑 그대로. 실사 정월 없음. 관문: 안전 영역·균형·기법 겹침·0초 프레임 통과. 처음 돌렸을 때 걸린 것 — 캔버스 글자도 재요(요일 40px·'쉼' 48px → 60px, 칸 사이 48px 이상이라 요일은 월~금 5칸), 슬롯은 FX.slot 이 창 밖 이웃 글자까지 fillText 해서 '밖'으로 걸림 → 창 안 글자만 그리는 자체 slot. 글 안에서 글자 크기를 바꾼 조각(굵게 72px)은 옆 조각과 '붙음'으로 걸림 → 같은 크기로 색만. 음악은 `pip install mido` 필요(없으면 소리 단계에서 멈춤). 카드 `reel_swaps.json` **reeltest-1118**(인스타 11/18 17:00)·**threads-1118-gab**(스레드 20:30, 같은 영상). 편성표 11/18 두 칸 상태 고침. ilgan3-1118-1127(hold)·ilgan3m-sb-1103 은 안 건드림.

> **① 자동 실행 11/12 19:45 (CT 11/12 15:50 K-193 그림):** 공개 전 8편 그림을 눈으로 봐서 옛 말(힘 쓸 달·아낄 달)이 남은 9장만 `naver/k193_redraw_1112.py` 로 새 이름으로 다시 그림 — n68 표지 a5·한 줄 결론 i6f·한눈에 b5f·다섯 달 g10f / n69 a5·i6f·b5f / n76 e10f / n92 m4f. 처음 그린 함수를 그대로 부르고 넘기는 글만 `copy_rules.바꿀말`로 바꿈(값 그대로). n43·n54·n86·n90 은 그림에 옛 말 없음. `body_v3._pillfill`: 강조색이 알약 글자색과 같은 판(y_gray_s)에서 알약이 까맣게 비던 것 → 노랑 알약(n68 한눈에 표에서 발견). 남은 옛 말은 공개된 n80 제목을 적은 연결글 줄뿐(일부러 그대로, old_terms_audit 가 잡음).

> **① 자동 실행 11/8 11:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기' 일곱째):** 네이버 **n92 ← n08 2027년 토끼띠 운세**(재발행 일정 11/21 18:00 자리) `naver/build_naver_92.py` — 제목 「2027년 토끼띠 운세, 솜씨가 값이 되는 해 언제 움직일까」(33자, 카테고리 2027 운세) · kw_vol 토끼띠운세 47,100 · 토끼띠 26,510 · 2027년토끼띠운세 710(11/7 20:12) · n08의 한 줄 요약 줄·12달 나열·삼재 설명·수비학·여섯 운명학·호감의 상호성 대신 해 글자 세 기둥(丁 불=솜씨·표현, 未 흙=돈, 亥卯未 한 팀)·솜씨를 값으로 바꾸는 세 단계(모으기·보여 주기·값 붙이기)·움직일 때 세 번(7·11월 한 팀, 10월 육합, 8월 원진·9월 충)·태어난 해 하늘 글자별(癸·乙·丁·己·辛) 丁의 몫 · 예시 1999.2.4 오후 2시 戊寅 호랑이띠 / 오후 4시 己卯 토끼띠(입춘 15:57) · 절기 날짜·입춘 2027-02-04 10:46·힘 쓸 달(tti_extra) 모두 assert · 심리 이케아 효과 Norton·Mochon·Ariely 2012(실험 1B 종이접기 23센트 대 5센트·전문가 27센트, 1A 63%; 하버드 DASH 원문으로 확인, doi 10.1016/j.jcps.2011.08.002) + 한국천문연구원 음양력 변환 · 연결글 n81(발행·노출 '예' 1위, 삼재 날짜는 그 글로) · 그림 triad·route·monthgrid·vbar `naver_z92_{t3,r3,m3,v3}f.jpg` + 표지 k_neon_s + 배너 `naver_cta12_n92_v_navy.jpg`(cta_copy n92). k151 0 · naver_expr_audit 0 · `naver_queue_add.py n92 --check` 통과. dt 자리값 2027-02-04 08:00 — 날짜·대기표는 CT. sns-images push 403(이 세션 권한 밖) → 묶음 zaoseon-site `ops/pending_sns-images/20261108a_1.bundle`. 다음: n93 ← n23(서운한 걸 참다가 터지는 사람, 11/22 08:00).
> **① 자동 실행 11/7 19:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기' 여섯째):** 네이버 **n91 ← n22 첫눈에 반하는 이유**(재발행 일정 11/21 08:00 자리) `naver/build_naver_91.py` — 제목 「첫눈에 반하는 이유, 끌림이 빠른 사주와 느린 사주 신호 4가지」(35자, 카테고리 관계 읽기) · kw_vol 첫인상 1,580 · 첫눈에반하다 470 · 금사빠테스트 15(11/7 20:03 씨앗 넓혀 다시 받음; 도화살 19,190은 n79·n84가 맡아 뺌) · n22의 세 풀이(병화·양/사자·수비학)·몇 개 겹칠까·로미오·확증 편향 대신 사주 신호 넷(빠름: 도화·식상 2개 이상 / 느림: 인성·관성 2개 이상, engine/dapjang_love.signals와 같은 기준) · 예시 1996.4.21 오전 8시 丙辰시(인성 2) / 저녁 6시 辛酉시(도화 酉·식상 2), 해·달·날 丙子 壬辰 戊子 — 모두 assert · 심리 Zsok 외 2017(396명·32명 49번·겉모습 끌림이 가장 크게 가름·만남 행사에서 서로 동시에 반한 경우 없음, doi 10.1111/pere.12218 · 영국심리학회 Research Digest로 확인) · 연결글 n77(발행·노출 '예') · 그림 twopanel·compare·exp `naver_z91_{w8,c7,e9}f.jpg` + 표지 p_red_s + 배너 `naver_cta12_n91_v_navy_inv.jpg`(cta_copy n91). 첫 판 w7(원이 글을 덮고 제목이 로고와 겹침)·e7·e8(줄바꿈이 낱말을 끊음)은 올리기 전에 지우고 새 이름으로 다시 그림. k151 0 · naver_expr_audit 2건 고쳐 0 · k131 막힘 0 · `naver_queue_add.py n91 --check` 통과. dt 자리값 2027-02-03 18:00 — 날짜·대기표는 CT. 이 환경은 sns-images를 `--filter=blob:none` 얕은 복제 + naver/img 빼고 꺼내 썼다(새 사진은 `git add --sparse`). 다음: n92(재발행 일정 다음 줄).
> **① 자동 실행 11/7 11:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기'다섯째):** 네이버 **n90 ← n05 2027년 재물운 좋은 띠**(재발행 일정 11/20 18:00 자리) `naver/build_naver_90.py` — 제목 「2027년 재물운 좋은 띠, 해 글자로 보는 돈 길 3가지」(32자, 카테고리 2027 운세) · kw_vol 재물운 2,770 · 2027년띠별운세 730 · 2027년재물운 110(11/7 씨앗 넓혀 다시 받음) · n05의 TOP3 순위·수비학·여섯 운명학·심적 회계 대신 해 글자 두 개(丁 불·未 흙)가 띠 기운에 무엇이 되는지로 세 갈래(丁이 돈 쥐·돼지 / 未가 돈 호랑이·토끼 / 未와 합 돼지·토끼·말), 나머지 띠는 해 글자가 맡기는 일(같은 편·문서·책임)과 소 충·개 형 · 예시 장면 1996.2.4 저녁 8시 乙亥 돼지띠 / 밤 10시 30분 丙子 쥐띠(입춘 22:07) · 2027 입춘 2/4 10:46 · 힘 쓸 달은 tti_extra(n80과 같은 값) — 모두 assert · 심리 Thaler & Benartzi 2004 Save More Tomorrow(78% 가입·80% 유지·3.5%→13.6%, EconPapers로 확인, doi 10.1086/380085) · 출처2 한국천문연구원 음양력 변환 · 연결글 n80(발행·노출 '예' 1위) · 그림 fork·sides·bignum `naver_z90_{k9,s8,b7}f.jpg` + 표지 g_ivory_s + 배너 `naver_cta12_n90_v_violet.jpg`(cta_copy n90). 첫 판 k7·s7(아래 글이 칸 밖으로 넘침)·k8(줄바꿈 어색)은 올리기 전에 지우고 새 이름으로 다시 그림. k151 0 · naver_expr_audit 3건 고쳐 0 · faint 0 · `naver_queue_add.py n90 --check` 통과. dt 자리값 2027-02-03 08:00 — 날짜·대기표는 CT. 다음: n91 ← n22(첫눈에 반하는 사람, 11/21 08:00) 검색어 받음(도화살 19,190·첫눈에반한사람 55).
> **① 자동 실행 11/6 19:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기' 넷째):** 네이버 **n89 ← n15 육효점 보는 법**(재발행 일정 11/20 08:00 자리) `naver/build_naver_89.py` — 제목 「육효점 보는 법, 괘를 세운 뒤 내 자리부터 읽는 4단계」(31자, 운명학 사전) · kw_vol 주역점 670·육효점 650·육효 520 · 동전 던져 괘 찾기는 발행 글 n56, 질문 한 줄은 n44가 이미 다뤄서 이 글은 '괘를 세운 다음' 네 곳(세효·용신·월건 일진·움직이는 줄)만 이직 질문 한 괘로 끝까지 · 예시 2026.11.6 09:30 동전 6·7·7·8·8·8 → 지풍승→지천태, 세효 4효 丑, 응효 1효(동), 용신 관귀 3효 酉 상, 월건 戊戌·일진 甲申·공망 午未, judge('직장') 좋음·卯월 — 값 모두 engine/liuyao.py·liuyao_judge.py assert · 심리 Gollwitzer & Sheeran 2006(94개 시험, d=0.65) · 출처2 ctext 周易 升 · 연결글 n56(발행·노출 '예') · 그림 quad·compare·exp `naver_z89_{q7,c7,e7}f.jpg` + 표지 k_white_s + 배너 `naver_cta12_n89_v_navy_inv.jpg`(cta_copy n89). k151 0 · naver_expr_audit 3건 고쳐 0 · `naver_queue_add.py n89 --check` 통과. dt 자리값 2027-02-02 18:00 — 날짜·대기표는 CT. 주의: 👇 줄은 make_page가 쉼표 앞까지만 남기므로 앞부분에 연결글 핵심어(주역)를 넣어야 queue 관문을 지난다.
> **① 자동 실행 11/6 11:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기' 셋째):** 네이버 **n88 ← n11 점성술과 사주 차이**(재발행 일정 11/19 08:00 자리) `naver/build_naver_88.py` 하나로 만든다(n87과 같은 방식, render_all 안 부름). 제목 「점성술과 사주 차이, 같은 생일로 겹쳐 읽으면 보이는 3가지」(33자, 운명학 사전) · 검색어 n11 첫 요청(운세종류 70)이 100 미만이라 11/6 다시 받음: 점성술 3,430 · 사주종류 340 · 사주점성술 25 · 예시 한 명(양력 1997.4.26 오전 10시 30분 서울) 사주 丁丑 甲辰 戊戌 丁巳(흙4·불3·나무1·쇠0·물0) + 점성술 행성 7개(흙4·불2·공기1·물0, 태양 황소·달 사수·상승 게) — 값은 engine.compute_saju·astro.compute_astrology assert · 심리 Galton 1907 Vox populi(787장 중앙값 1,207 vs 실제 1,198파운드) · 출처2 Astrodienst 스위스 천체력 · 연결글 n82(발행 11/6·노출 '예') · 그림 versus(w8)·dumbbell(d7)·triad(t7) + 표지 + 글별 배너(cta_copy n88 '내 사주엔 어떤 기운이 많을까?', naver_cta12_n88_p_purple). versus 첫 판 w7은 글이 칸 아래에 붙어 커밋 전에 버리고 w8로 새로 그림(올린 적 없음). 검사 k151 0 · naver_expr_audit 2건 고쳐 0 · faint 0 · `naver_queue_add.py n88 --check` 통과. dt 자리값 2027-02-02 08:00 — 날짜·대기표는 CT.

> **① 자동 실행 11/5 19:45 (CT 11/4 19:40 재발행 일정 '새 글로 다시 쓰기' 둘째):** 네이버 **n87 ← n47 사주 보는 법**(재발행 일정 11/18 08:00 자리) `naver/build_naver_87.py` 하나로 만든다(n86과 같은 방식, render_all 안 부름). 제목 「사주 보는 법, 만세력 여덟 글자를 예시 한 명으로 읽는 4단계」(35자) · 검색어 사주보는법 2,190·사주일간 2,050·일간 1,710(kw_volume posts.n87) · 예시 1994.9.13 오전 8시 40분 甲戌 癸酉 壬寅 甲辰(일간 壬·酉 달 가을·오행 나무3 불0 흙2 쇠1 물2) · 절기 경계 1996.11.7 입동 12:26(07:30 戊戌 / 18:30 己亥) · 밤 11시 30분 일간 壬→癸 — 모두 zaoseon-site engine/engine.py assert · 심리 Sweller & Cooper 1985 풀이된 예시 효과(doi 10.1207/s1532690xci0201_3) · 출처2 한국천문연구원 음양력 변환 · 연결글 n75(발행·노출 예) · 그림 ladder·compare·vbar + 표지 + 글별 배너 `naver_cta12_n87_v_navy.jpg`(cta_copy n87). 검사 k151·intent·naver_expr_audit(8건 고쳐 0)·faint 0 · `naver_queue_add.py n87 --check` 통과. dt 자리값 2027-02-01 18:00 — 날짜·대기표는 CT. n47 그대로. 다음: n88 ← n11(여섯 운명학 겹쳐 읽기, 11/19 08:00).

> **① 자동 실행 11/5 11:45 (CT 11/4 19:40 재발행 일정 · 승인분 예약):** ① 네이버 **n86 ← n57 자미두수 명반**(재발행 일정 11/17 08:00 자리) `naver/build_naver_86.py` 하나로 만든다(n85와 같은 방식, render_all 안 부름). 제목 「자미두수 명반 보는 법, 음력 생월과 시로 명궁 찾는 3단계」(33자, 검색어 자미두수 월 12,760·자미두수명반 3,680·명궁 1,970 = zaoseon-site data/keywords/kw_volume.json posts.n86) · 명궁 값은 zaoseon-site `engine/ziwei.py` assert(예시 1992.6.20 오후 2시 20분 → 음력 5월 20일 미시 → 명궁 亥 태음, 차성 예시 1989.3.10 오후 4시 10분) · 그림 quad·counter·exp `naver_z86_{q7,k7,e7}f.jpg` + 표지 `wide/naver_z86_a4.jpg`(m_young_s) + 글별 배너 `naver_cta12_n86_v_violet.jpg`(cta_copy n86) · 심리 Seligman 외 2005(대표 강점 새 방식) · 출처2 한국천문연구원 음양력 변환 · 연결글 n80. dt 자리값 2027-02-01 08:00(2027-01-31로 두면 k131 이웃 첫 도식 검사에 n83 quad와 걸림) — 날짜·대기표는 CT. 검사 k151·intent·k131·naver_expr_audit·faint 0, `naver_queue_add.py n86 --check` 통과. 이 실행 환경은 korean-lunar-calendar·pyswisseph를 pip로 깔아야 엔진이 돈다. 같은 이미지 이름을 다시 그리려면 m1280·master 사본까지 지워야 한다(덮어쓰기 막힘 — 올리기 전 사진만). ② 스레드 번호 고르기 threads-pick-1122-1127 승인(11/4 19:27)분 Metricool 11/22·24·27 20:30 예약(417268312·417268323·417268333), reel_swaps done.

> **① 자동 실행 11/3 19:45 (CT 11/1 07:20 11/15~28 채우기 · 스레드 번호 고르기):** 편성표 `content/plan_sns_1115_1128.json`의 번호 고르기 칸 3개(11/22 연말 한 가지 · 11/24 보름달 밤 질문 · 11/27 블프 오행별 사고 싶은 순간) 원고 → `content/reel_swaps.json` **threads-pick-1122-1127**(new, 글만). 본보기 add-pick-1031. 검사 `thread_rules.check`·`copy_rules`·`natural_audit` 0. 보름 시각은 `pip install ephem`으로 계산(2026-11-24 23:53 한국 시각). 일간 3회차 모션(ilgan3m-sb-1103)·실험 판 2~6편은 대표 승인 대기라 손대지 않음. 스레드 3회차 짝(11/18·20·23·25)은 영상이 반려돼 다시 만들 영상이 나온 뒤.

> **① 자동 실행 11/2 19:45 (CT 11/2 15:15 예약 네이버 글 4편 새 기준):** `naver/k151_fix_1102.py` 한 번 — n75·n70·n77·n04 고정 첫 인사·'결론부터' 문장 뺌(K-151), 첫 200자 정의 문장(K-162: n75 '만세력은 …달력이에요', n77 '…읽는 신호예요', n04 '…본명년 운세예요'), 제목(K-161: n75 「만세력 보는 법 3곳, 일간·오행과 앱마다 시주가 다른 이유」 · n70 「생일 숫자로 보는 연애 스타일, 수비학 숫자 9가지 한 줄 풀이」, n70 소제목 '내 생일 숫자는…'), 출처 하나씩 더함(확인한 주소만: n75 KASI 음양력 변환 pageView/5 · n70 Forer 1949 · n77 Curtis & Miller 1986 — DOI는 Crossref로 제목 확인 · n04 KASI 2027 달력 자료, 경칩 3/6·망종 6/6 본문과 같음). 사진·계산값 그대로. 사이트 원고는 site_body_patch + 제목 두 곳·목록(index.html) 직접. `K.check` 4편 걸림 0. 수정 기록 zaoseon-site `data/post_edits.jsonl`(K-156). **pages.json `dt`가 n04는 옛 값(10/07)이라 K-162 출처 검사가 안 돈다 — 실제 예약 11/7 20:40.**
> **① 자동 실행 11/1 11:45:** CT 11/1 07:20 항목(11/15~11/28 인스타·스레드 같은 양 채우기) 시작. 편성표 `content/plan_sns_1115_1128.json`(평일 17:00 일간 성격 3회차 · 목·토 08:00 캐러셀+12:00 릴스 = 2027 오행별 일간 · 월·수 20:00 데이터 릴스 · 스레드 20:30). Metricool 실측: 11/15 스레드 20:30·11/16·11/17 17:00 일간 릴스(임·계)는 이미 예약돼 있음(CT '11/14가 마지막'과 다름). 이번에 스레드 빈 칸 3편(11/13·16·17 20:30, 같은 날 일간 릴스 영상 재사용)을 `reel_swaps.json` **threads-fill-1113-1117** new로 올림(thread_rules 통과). 다음: 일간 3회차 cards.json·영상 — 표지는 cover1030 틀(`2026-cover-sian/build.py`)을 릴스 0초 화면으로 옮겨 쓴다.
> **① 자동 실행 10/30 11:45:** 클립·릴스 **표지 고침 시안 3장(전·후)**(CT 10/29 14:45, 대표 "정월 크게 넣는 건 보류") — `2026-cover-sian/build.py` 하나로 만든다: (가) 띠+생년 2027 돼지띠(값 zaoseon-site `tools/tti_extra.json` assert) (나) 절기 입동 11/7(토) 18:52(engine.get_solar_terms_kst) (다) 번호 고르기·돈 버릇. 화면 전체 그림(별밤+亥 / 겨울 산+立冬 / 엽전+財), 큰 글자 2줄+강조 한 단어, 위 고정 줄 뺌, 정월 없음. 관문: before() → 같은 자리 **글자 층**(단색)으로 after()(전면 그림은 바탕이 가장자리까지 가서 after 좌우 검사가 바탕을 글로 읽음) → 완성본 faint_gate. 어두운 판에서 검정 테두리·그림자는 K-138이 1.06으로 잡아 OUTLINE=False. 승인 카드는 zaoseon-site `data/previews.json` id **cover1030**(그림 `public/preview/cover-sian/`). **승인 전이라 가이드라인·card_gate·예약 글은 안 바꿈.**

> **① 자동 실행 11/4 19:45:** 노출 안 되는 옛 글 새 글 나머지 2편 — **n84 ← n10** `naver/build_naver_84.py`(제목 「연애운 2027, 12띠 도화가 피는 달 언제인지 한눈에」 31자, 대표 검색어 '연애운' 월 10,580 · 도화 네 무리 3·6·9·12월, 절기 엔진=한국천문연구원 분 단위 같음, 월주 오호둔+engine.month_pillar assert, 심리 Aron 1997, 그림 route·exp·ladder `naver_z84_{r7,e6,l6}f.jpg`, 표지 m_soft_s, 배너 `naver_cta12_n84_p_purple.jpg`, 카테고리 관계 읽기) · **n85 ← n14** `naver/build_naver_85.py`(「2027년 운세 한눈에, 정미년 뜻과 흐름 바뀌는 날짜 5가지」 34자, '2027년 운세' 6,200 · 입춘 2/4 10:46~2028 입춘 16:31, 설날 2/7, 수성 역행 3번·목성 7/26 13:49·개기일식 8/2 pyswisseph assert, 심리 Dai·Milkman·Riis 2014, 그림 triad·ladder·twopanel `naver_z85_{t7,l7,w7}f.jpg`, 표지 y_olive_s, 배너 `naver_cta12_n85_v_navy.jpg`). 둘 다 연결글 n80(발행)·출처 2개·`kw_vol`·k151·intent·faint_gate·old_terms 0, `naver_queue_add.py --check` 통과. dt 자리값 2027-01-31(dt_tbd) — 날짜·대기표는 CT. **n82 사실 고침:** 3월 8일 초승달 18:07→18:29(이분법 재계산), 빌드 수성 시각 02:36·21:32. **주의:** 절기 '새벽'은 6시 전(백로 5:28은 새벽). 이름을 한 번 쓴 그림은 새 이름으로(덮어쓰기 막힘). push 403 → zaoseon-site `ops/pending_sns-images/20261104b_1.bundle`.
> **① 자동 실행 11/4 11:45:** 노출 안 되는 옛 글 새 글(CT 11/4 08:25) 2편 원고 — **n82 ← n48 물고기자리** `naver/build_naver_82.py`(제목 「물고기자리 2027 운세, 해왕성 토성 떠난 해 달라지는 3가지」, 하늘 값 pyswisseph assert, 일진 engine assert, 그림 timeline3·versus·checklist `naver_z82_{t6,v6,h6}f.jpg`, 표지 p_purple_s, 배너 `naver_cta12_n82_p_purple.jpg`) · **n83 ← n03 띠 궁합표** `naver/build_naver_83.py`(제목 「띠 궁합표 한눈에, 12띠 짝과 부딪히는 띠 번호로 찾는 법」, 육합·삼합·충·원진 번호 규칙 assert, 그림 quad·fork·compare `naver_z83_{d6,k6,c6}f.jpg`, 표지 p_red_s, 배너 `naver_cta12_n83_v_navy_inv.jpg`). 두 글 모두 연결글 n80(발행), 출처 2개(확인한 주소), k151·intent·card_gate.after·faint_gate·old_terms 0. **dt는 자리값 2027-01-31(dt_tbd 칸)** — 날짜는 CT가 서브 배너 링크 확인 뒤 정한다. **heat(12×12)는 칸이 K-138 대비에 걸려 쓰지 못함** — 4×4까지만. pyswisseph·ephem은 pip로 설치해야 assert가 돈다. push 403 → zaoseon-site `ops/pending_sns-images/20261104a_1.bundle`. 남은 것 n84(n10)·n85(n14)는 다음 실행.
> **① 즉시 실행 11/1 17시(CT 17:20):** ① 네이버 **n81**(n02 주제 새 글, 2027 삼재띠, 11/2 18:00) — `naver/build_naver_81.py` 하나로 만든다(n80과 같은 방식: pages.json·intent_cards 넣고 n81 페이지·목록만 다시 씀, render_all 안 부름). 도식 relay·exp·checklist(`naver_z81_{l7,e6,h6}f.jpg`, l6은 쓰지 않음 — 덮어쓰기 막힘으로 새 이름), 표지 `wide/naver_z81_a4.jpg`(y_olive), 배너 `naver_cta12_n81_v_navy_inv.jpg`(cta_copy n81). 금지어는 이제 `copy_rules.금지어`로 assert('큰일' 걸려 고침). 입춘은 엔진(pyswisseph 설치 필요)으로 다시 잰다. ② **릴스 첫 3초 실험** `2026-reel-exp/build.py`: 쥐·말·호랑이띠 10초 4장면, 첫 프레임 = cover1030 띠+생년 표지, 고정 줄은 2장면부터·글자 층 관문에는 고정 요소를 넣지 않음(넣으면 좌우 균형에 걸림). 밝은 버터색 한자 무늬는 K-138이 글자로 읽어 알파 12로. 음악 판은 `ZS_SRC=2026-reel-exp/silent ZS_OUT=2026-reel-exp/music ZS_PRE=rx- python3 pipeline/clip_v3_music.py`(fluidsynth·fluid-soundfont-gm apt 설치 필요). 승인 카드 reel_swaps `reel-exp-1101`(대표 앱 직접 업로드, Metricool 예약 안 함), 재생·저장 쪽 zaoseon-site `public/preview/reel-exp-1101/`. push 권한 없어 묶음 `ops/pending_sns-images/20261101b_1.bundle`.
> **① 자동 실행 10/29 19:45:** n01 주제(2027 띠별 운세) **새 글 n80** 원고(10/30 11:00, CT 10/29 13:55·대표 16:33). n01은 안 건드림(K-147). `naver/build_naver_80.py` 하나로 만든다: 띠 값은 zaoseon-site `tools/tti_extra.json`에서 읽고 assert로 관계(육합·삼합·충·원진·형)·행운 색 규칙·입춘(engine 2/4 10:46)을 잰다. 도식 3장 서로 다른 유형(months·route·twopanel, `naver_z80_{m6,r6,t6}f.jpg`) + 표지 `wide/naver_z80_a4.jpg` + 글별 배너 `naver_cta12_n80_v_navy_inv.jpg`. **fullbleed.py main은 fullbleed_plan.json을 넘긴 글로만 덮어쓴다** — 그래서 convert를 직접 부르고 계획은 합쳤다(다른 글에 쓸 때 조심). **render_all을 부르지 않았다**: 이 세션은 저장소 일부만 받아(img 없음) cta_pick이 다른 글 배너를 바꿀 수 있어서 n80 페이지·목록만 다시 썼다. k151·k131·intent 검사 통과, qa_all 전체는 못 돌림(일부만 받은 저장소). push 권한 없어 zaoseon-site `ops/pending_sns-images/20261029a_1.bundle`.

> **① 자동 실행 10/27 11:45:** 이 저장소 코드는 안 바꿈. zaoseon-site 사이트 블로그 보류 초안 '천칭자리운세'를 고쳐 11/9 공개로 옮김(L-20261027-1150). 오래된 [열림] 항목(10/5~10/17)은 대표 결정·서브 노트북 대기라 이번에 건드리지 않음.

> **① 자동 실행 10/26 11:45:** 이 저장소 코드는 안 바꿈. zaoseon-site 사이트 블로그 10/26 자동 초안('오늘에운세')은 기존 글과 같은 slug라 취소, `tools/seo/daily.py`에 맞춤법 검색어 거르기(D-415). 기준대장 K-148(CTA 배너 위 고지)은 키트 `get_post.mjs`가 넣고 있어 naver_kit done — 원고(pages.json)에는 넣지 않는다(두 번 나옴).

> **① 자동 실행 10/25 11:45:** 캐러셀 한 편(cards.json "한 편")에 마음·관계 장이 하나도 없으면 `pipeline/card_gate.세트()`가 막는다(K-022 O1, `carousel_rules.check_psych`, qa_all 연결). 지금 사양 6개 통과. 이미 예약된 캐러셀은 보관본에 장 글자가 없어 확인 못 함. 같은 실행에서 zaoseon-site 사이트 블로그 '11월 이사 손 없는 날' 날짜를 바로잡아 11/8 공개로 옮김.

> **① 자동 실행 10/23 19:45 (CT 13:20 · add-pick-1031 예약):** 대표 승인(13:03·13:18)대로 카드 고르기 11/1(일) 인스타 릴스 18:00 Metricool 404036495 · 스레드 18:30 404036531 예약(영상 `2026-pick/v3v/2026-10-31.mp4`, 캡션 카드 그대로), `content/reel_swaps.json` add-pick-1031 done. pick-1024는 이미 v3v·11/3 done. zaoseon-site `tools/schedule_check.py`에 예약 스레드 말투 검사(K-136, 인스타 고정 문구·태그 1개) → 10/24 20:30 스레드 398187918 옛 틀 1건(대표 확인 대기, 손대지 않음).

> **① 자동 실행 10/23 11:45 (CT 10/22 20:35 네이버 예약 14편 풀기 · 20:40 pick-1024 날짜, zaoseon-site D-409):** 코드는 안 바꿈. `content/reel_swaps.json` — 글 연결 클립 sopclip-n40·n41·n43·n45 status new→**hold**(짝 글 예약을 풀어서, 11/4 관찰 뒤 다시 정함) · pick-1024 날짜 10/24→**11/3 18:00**, status done, metricool_id 403059827(CT가 Metricool에서 옮김, 스레드 403059907 18:30). 네이버 클립 v3-1025-n40·1026-n41·1028-n43·1030-n45는 zaoseon-site `data/clip_hold.json` allow에서 빼 `held_1023`에 둠. Metricool 앞으로 예약에서 푼 글을 가리키는 링크는 0건.

> **① 자동 실행 10/22 19:45 (자료 검토 (8) 카드 고르기 + K-107 검사):** 10/26~11/1 주 카드 고르기 0편을 새로 그리지 않고 보류 카드 `add-pick-1031`을 되살림 — 영상은 10/16 판·배경 돌려쓰기본(9006d38)인데 0초 빈 판이라 `pipeline/clip_first_frame.py fix`로 `2026-pick/v3t/2026-10-31.mp4`(1.9초부터, 9.3초, 0초 검사 통과, 원본 그대로). 시각 11/1(일) 18:00 인스타·18:30 스레드(10/26~31은 인스타 하루 4편 꽉 참). 캡션 인스타(10/24 틀)·스레드(새 말투) 검사 0건. status new — 승인되면 다음 ① 실행이 예약. 참고: 이미 예약된 10/24 18:00 카드 고르기(398187699)도 v3 원본이라 0초 빈 판(K-139) — 예약 글이라 손대지 않고 대표 확인으로. zaoseon-site `tools/schedule_check.py`에 K-107 물음표 훅 주간 비율 검사(첫 줄, 4편 이상 주에 절반 넘으면 알림) — 지금 모든 주 27% 이하라 0건.

> **① 자동 실행 10/22 11:45 (K-128 검사 + 자료 검토 (8)(10)):** 이 저장소 코드는 안 바꿈. zaoseon-site `tools/schedule_check.py` guard()에 '면책 문장(K-128)' 검사(보관본 본문 1500자) — 첫 실측 10/31 12:00 할로윈 릴스(Metricool 398190682) "재미로 읽어 보되" 1건, 이미 예약된 글이라 안 고치고 대표 확인 요청(to-content [알림]). 릴스 배분 실측: 10/26~11/1 주 **카드 고르기 0편** → 다음 ① 실행이 새 카드 고르기 릴스 1편을 그 주 빈 칸용으로 만들어 reel_swaps "new"로. (10) 체험단 캡션 빈칸 틀은 ③이 이미 만들어 끝.

> **① 자동 실행 10/21 11:45 (스하리 아침 둘째 주):** `2026-shari-am/cards.json`에 10/26~11/1 7장(sharam-1026~1101, 계유·갑술·을해·병자·정축·무인·기묘일, 기운 좋은 띠=육합 1+삼합 2) → `ZS_SET=2026-shari-am python3 2026-igcover/build.py sharam-1026 …` 관문·결과물 검사 통과. 캡션은 처음부터 스레드 말투(반말·스치니·이모지, `thread_rules` 0건 — CT 10/21 07:50 지시, 옛 '좋은 아침이에요, 정월이에요' 틀 쓰지 말 것). 승인 카드 **sharam-1026-1101**(status new). 승인되면 07:30 빈 칸 7개에 예약(10/21 Metricool 확인 7일 모두 빔). threads-tone-1020은 skip으로 닫음. 셋째 주(11/2~11/8)는 10/28 전후 ① 실행.

> **① 자동 실행 10/20 19:45 (K-143 끝 + K-136 + K-131 숫자):** ① 새 파일 `naver/intent_apply_1020b.py` — 10/23~11/1 예약 글 20편(n38 n54 n39 n65 n40 n55 n41 n56 n42 n58 n43 n60 n44 n66 n45 n62 n46 n67 n71 n63) 의도 카드를 먼저 쓰고 도입부(안녕하세요 앞) 두 줄을 답으로 바꿈. 그림은 B4·B5 그대로, 사이트 원고는 site_body_patch 본문 조각만. intent_check 카드 없는 글 20→0. 검색어는 원고 태그(자동완성 자료 없음). ② 10/23 스레드 5편 말투 카드 threads-tone-1023(thread_rules 0건). ③ `k131_check.py`가 '풀이로 보면' b4 카드(…_b4.jpg·_b4f.jpg) 남은 글을 따로 센다 — 옛 틀 2장 이하 규칙에 안 걸려 B2 16편뿐 아니라 B3·B4·B5 다시 그린 글에도 남아 있었다(49편, n01~03 b4는 다른 그림일 수 있음). 대체·빼기는 대표 결정 뒤.
> **① 자동 실행 10/20 11:45 (K-131 B5f + K-143, 예약 글 마지막 묶음):** 새 파일 `naver/build_k131_b5f.py`(b4a 의 run 을 넓혀 **R 이 없는 글은 `C2`** — 두 번째 본문 도식을 e9 이름으로). n74 timeline3·vbar(크루거 연구진 2005 이메일 78%→56%) / n78 compare(일간별 신시 시주)·quad(경계 시각, 심리 단락 없음, 흰 판 y_gray) / n79 quad(도화 글자)·exp(모어랜드·비치 1992, 판 v_navy) / n68 timeline3·person(휴잇·플렛 1991) / n69 compare·versus(부스비 연구진 2018, 판 v_navy_inv). 의도 카드 5장 먼저 → 도입부 두 줄. **배치 안 같은 모양 2번 제한: 처음 n78 둘째 그림을 timeline3 로 했다가 3번이 돼 quad 로 바꿈.** quad 칸 글은 한 줄 약 13자 넘으면 잘린다(접히지 않음). 사이트 원고는 site_body_patch. 카드 naver-b5f-1020, 묶음 zaoseon-site ops/pending_sns-images/20261020a(바탕 8f5fb62, push 403). 이로써 CT 12:40 순서의 예약 글(n50~n69)은 끝. 다음: B2 16편 첫 그림 b4f 대체, 10/23~11/1 글 의도 카드·도입부(20편, intent_check '카드 없는 글').
> **① 자동 실행 10/19 19:45 ② (K-131 B5d·B5e + K-143):** `naver/build_k131_b4a.py` 에 B5d(n72 quad·exp / n32 triangle·vbar / n73 timeline3·bignum / n75 compare·exp, 흰 판 n75 y_gray)·B5e(n70 timeline3·exp / n76 compare·versus / n77 timeline3·exp / n59 versus·person) 8편 16장 `naver_z{번호}_{g9,e9}f.jpg`. **의도 카드(K-143)를 먼저 `naver/intent_cards.json`에 쓰고 plan 의 `intro`로 첫 두 줄을 답으로 바꾼다** — 카드가 없으면 run 끝에서 KeyError(그때 pages.json 은 이미 써졌으니 카드 넣고 applied=true만). **사이트 원고 페이지는 새 도구 `naver/site_body_patch.py 글번호…`** — write_page 를 임시 폴더에 그려 본문 조각만 difflib 로 받고 CTA·연결글·클립·utm 조각은 지금 판을 남긴다(render_all 금지 그대로). compare 칸 글의 `|` 줄은 저절로 접히지 않으니 칸 폭(약 13자)에 맞춰 짧게. 이웃 글 첫 도식: n63 compare → n72 quad → n32 triangle → n73 timeline3 → n75 compare → n70 timeline3 → n76 compare → n77 timeline3 → n59 versus. 카드 naver-b5d·b5e-1019, 묶음 zaoseon-site ops/pending_sns-images/20261019k → l(push 403). 다음: n74·n78(11/6) → n79(11/7) → n68(11/12) → n69(11/14) `B5f`, 그 뒤 B2 16편 첫 그림 b4f 대체, 10/23~11/1 글 의도 카드·도입부.
> **① 자동 실행 10/19 19:45 (학자 카드 원 없애기, 대표 18:11 → CT 18:20):** `naver/redraw_person_v.py` — diagrams.json의 person 12장(n11 e8·n26 e7·n31 e7·n37·n40·n42·n44·n45·n46·n52·n61·n65 e9)을 fcaccc1 연도 칸 틀로 새 이름 `…v.jpg`·여백 없는 판 `…vf.jpg`로 다시 그림(옛 파일 그대로). pages.json·fullbleed_plan·diagrams·`content/reel_swaps.json` 승인 카드 9장(b2v3·b3·b4a·b4b·b4c·b4d·b5a·b5b·b5c) 이미지 교체, 모음 시트는 zaoseon-site `public/naver/img/naver_*_sheet_v.jpg`. faint_text_check 24장 0건, k131_check 막힌 글 0. **앞으로 학자 카드는 D3.person(연도 칸)만 쓴다 — 첫 글자 원 금지.**

> **① 자동 실행 10/19 12:20 (K-131 B4 첫 묶음, CT 12:40 순서):** `naver/build_k131_b4a.py` — 10/18 발행 n61·n34 + 오늘 21:00 예약 n50 그림 6장 `naver_z{61,34,50}_{g9,e9}f.jpg`(C=본문 값: n61 당사주 예시 네 별 timeline3 · n34 세 풀이 triangle · n50 병화 일간 이번 주 compare / R=심리 단락: 바우마이스터 2001 person · 스컬린 2018 exp · 랭어 1975 bignum). 옛 c4 뺌, n34 s4·p_light5(K-138) 뺌, n50 b4 → 주간 표. 판이 로열 블루인 n61·n34는 v_navy_inv·v_navy(K-067). **k135_check는 K-135 꼬리표 글에 diagrams_k131c 모양만 받는다 — ladder·loop(옛 모듈)는 막힌다.** `diagrams_k131c.triangle` 아래 꼭짓점 글과 상자 사이 +30px. 사이트 원고 페이지는 write_page 뒤 본문 조각만 받음(되돌림 낱말 cta·LINKCARD·👇·blog.naver.com·올릴 날·다음 원고·utm_·클립). 앱 카드 naver-b4a-1019. **13:00 n25·n52 더함**(n25 겹침 quad·잼 vbar, n52 네 구간 timeline3·길버트 person) — 의도 카드(K-143) 글은 plan 에 `intent=True`(applied=true로 바꿈)·`intro=(옛 문단, 새 문단)`. 배치 B4 의 상자+화살표(exp·timeline3)는 지금 3장(4장까지) — 다음 B4 글은 exp·timeline3 대신 다른 모양을 먼저. **13:30 n36·n53·n37은 배치 꼬리표 `B4b`**(k131_check 배치 = 꼬리표 첫 낱말, B4 하나에 25편을 다 넣으면 같은 모양 2번 제한에 걸려 다섯 편 안팎으로 나눔 — plan 의 `tag`). **14:00 B4c n38·n54·n39·n65**(n39 판 v_navy_inv). **14:30 B4d n40·n55·n41·n56**(n55 판 v_navy). k131_check 는 발행일 이웃 글 첫 도식이 같으면 막는다(n41 compare → versus 로 바꿈) — 이웃 글 첫 도식을 먼저 본다. **15:00 B5a n42·n58·n43·n60**(n42 판 v_navy_inv, n58 글자 묻힌 q4 없앰). **15:30 B5b n44·n66·n45·n62**(흰 판 n62는 y_gray — 흰 판 그대로면 여백 없는 판 만들기가 '좌우 여백이 다름'으로 실패한다). **16:00 B5c n46·n67·n71·n63**(흰 판 n46·n71 y_gray). 다음: n72·n32(11/2) → n73·n75(11/3) → n70 n76 n77 n59 n74 n78 n79 n68 n69 … `B5d` 꼬리표로. 그 뒤 B2 16편 첫 그림 b4f(세 풀이로 보면 틀) 대체. 10/23 이후 글은 검색 의도 카드가 아직 없다(K-143) — 카드부터 쓰면 도입부까지 한 번에.

> **① 자동 실행 10/19 11:45 (K-131 B3·K-138 관문·K-139 렌더러·K-143 의도 카드·K-136 10/21):** ① B3 운명학 사전 7편(n13·n15·n47·n48·n57·n11·n51) 그림 14장 `naver/build_k131_b3.py` — 글마다 C(g8)=본문 계산 값 차트(오행 막대·절기 시각·두 별 햇수·명궁 세 칸·같게/다르게 표·네 원소, n15만 계사전 책)·R(e8)=심리 단락 실험·학자 카드, 처음부터 여백 없는 판 `…8f.jpg`(fullbleed_plan.json 에 src "B3 10/19"), 남은 사진도 f판 이름(n11은 5f), '재미로' 줄 뺌. **표지가 v_royal(#0A46B3, K-067)인 글은 본문 그림 판을 바꾼다**(n15 v_emerald·n48 v_navy, 흰 판은 y_gray). sparse 환경이라 imgkit.guard_overwrite 가 원격 이름을 못 본다 → build 가 `git ls-tree` 로 겹침을 먼저 잰다. 사이트 원고 페이지는 write_page 뒤 **CTA 배너·연결글 줄·클립 길이 조각은 HEAD 판으로 되돌리고 본문 조각만 받았다**(difflib, 금지 낱말 cta·LINKCARD·👇·blog.naver.com·올릴 날). 승인 카드 naver-b3-1019(시트 zaoseon-site public/naver/img/naver_b3_sheet.jpg). ② K-138 관문 `pipeline/faint_gate.py`(zaoseon-site faint_text_check 를 불러 씀) — imgkit.Cv.save 직후(걸리면 세 파일 지우고 멈춤)·card_gate.after·qa_all. 남은 n25 z25_q4·n58 z58_q4·n34 z34_p_light5 는 B4·B5에서 그 자리를 새 그림으로 바꾸며 없앤다. ③ K-139 `clip_motion.render` 끝 0초 프레임 관문(자동으로 첫 장면이 들어온 때부터 자르고, 안 되면 멈춤). ④ K-143 `naver/intent_cards.json`(10/20~22 5편, applied=false)·`naver/intent_check.py`(qa_all) — B4 그릴 때 도입부를 카드 first3대로 고치고 applied=true. ⑤ 스레드 10/21 5편 승인 카드 threads-tone-1021(이모지 4개씩). qa_all 은 `pip install mido` 와 sparse 에 characters/ 가 있어야 돈다.

> **① 자동 실행 10/18 19:45 (K-139·K-138·K-140·K-141):** ① 클립 0초 프레임: 10/19~10/31 클립 13편은 `clips_v3t/`(첫 장면이 다 들어오고 멈춘 시점부터 시작, 원본 clips_v3m 그대로) — 앱 클립 할 일 주소도 이 판. 새 클립은 만든 뒤 `python3 pipeline/clip_first_frame.py check 파일.mp4`(또는 `card_gate.after_video`), 걸리면 `fix 원본 --out 새폴더`. qa_all '클립 0초 프레임' 항목. ② 글자 묻힘: `naver/imgkit.ink(색, 바탕)` — 흰 칸·판 위 글은 이 함수로 색을 정한다(v5 어두운 판 흰 글이 흰 칸에 그려진 사고). n07·n05·n10·n11 사진 *5·*5f. 남은 것 n34 z34_p_light5·n58 z58_q4·n25 z25_q4(다른 생성기)·faint_text_check 관문 연결. ③ `format_v2.link_guide`는 👇 줄에 링크를 걸지 않고 볼드만(K-140), 댓글·공유 안내 이모지는 `format_v2.ENGAGE_EMOJI`=💬(K-141). **`make_page.render_all()`을 돌리면 CT가 사이트 페이지에 직접 넣은 글별 CTA 배너(cta12~14)·배너 utm_campaign이 옛 판으로 돌아간다 — 원본에 넣기 전에는 render_all 금지, 사이트 페이지는 필요한 곳만 고친다.**

> **① 자동 실행 10/18 11:45 ② (K-136 스레드 전용 검사, CT 10/18 08:00 요청 ②):** 스레드 글은 인스타 캡션 검사(capfix·caption_rules: 해요체·팔로우 줄·브랜드 두 줄·태그 5 요구)로 재지 않는다 → 새 검사 `pipeline/thread_rules.py`(T1 500자·T2 태그 1·T3 면책·T4 프로필 링크 1번까지·T5 첫 줄 물음표/체계 이름·T6 인스타 고정 문구·T7 해요체 절반 넘음·T8 행동 유도 2줄 넘음·T9 한 줄 45자·T10 끝 세 줄에 질문·어울림 없음). qa_all 항목 추가, `caption_rules.audit_all`은 스레드만 가는 카드를 건너뜀, `natural_audit`는 '스레드 캡션'에 K-029 '고마워'·반말 '~까?'를 막지 않음. CT가 고친 10/19 스레드 글로 재 보니 0건, 옛 인스타 옮김 글은 T6·T7·T8·T9. 앱 카드 `threads-tone-1020`(10/20 예약 스레드 5편 글만 다시 쓴 판, posts에 metricool_id·uuid) — **승인되면 Metricool 같은 글(uuid로 찾기)의 글자만 바꾼다**(사진·영상·시각·태그 그대로). 10/21 이후와 아침 스하리 07:30 글(해요체)도 하루치씩 같은 방식.

> **① 자동 실행 10/18 11:45 (K-137 B2 한 번에, 대표 11:23 결정):** `naver/pages.json` B2 16편(n16~n33, n25·n32 없음) 본문 사진을 `naver/fullbleed_plan.json` old→new 대로 여백 제거판으로 바꿨다(…b4→b4f·c7→c7f·e7→e7f, n26~n33은 i4→i4f 포함, 55곳, 표지·배너 그대로). 사이트 원고 페이지(zaoseon-site public/naver/n16~n33.html)도 같은 55곳만 글자 바꿈(render_all 안 돌림 — 이 환경은 영상 sparse라 다른 원고 클립 칸이 깨짐). `k131_check`가 f판을 원래 그림 이름으로 읽게 함(FB 맵) — 막힌 글 0·빚 53편 그대로. 서브 노트북이 replace.mjs로 B2 16편 한 번에 수정 발행. **앞으로 f판을 원고에 넣을 때도 fullbleed_plan.json에 old→new를 적어야 k131_check가 그림 종류를 안다.**

> **① 자동 실행 10/14 19:49:** 앱 승인된 event-trial1015-threads(10/15 19:00 스레드 모집 글에 표지 1장, 새 id 395757023)·shari-1020(10/20 20:00 스레드, 395757103) Metricool 예약 완료. 체험단 카드·캡션 요일 표기 없음 확인. 다음: 10/19 마감 알림·10/20 선정 발표·10/22·10/29 추첨 발표 콘텐츠, cover-1103a·b 7장.

> **① 자동 실행 10/17 19:45:** ① K-131 **B2 ready=true**(대표 앱 승인 naver-b2v3-1017 19:34 "이번 이미지는 지금걸로 승인", 묶음 20261017i는 23bc751로 반영 끝) — 서브 노트북이 B2 16편 수정 발행. ② 대표 19:34 같은 승인 글에 "앞으로 원고 쓸 때 차트만이 아니라 **공개된 이미지도 활용해서 배치**" — K-135 (나)와 같은 말이라 새 기준 없이 K-135에 근거만 더함. **이 클라우드 실행 환경은 위키미디어·미술관 공개 API(artic·met·smk·v&a·loc) 모두 프록시 403**이라 공개 그림을 받을 수 없다 → B3(운명학 사전 7편)는 계획대로 10/19 11:45에, 그 전에 대표가 허용 도메인(commons.wikimedia.org·upload.wikimedia.org)을 열거나 서브 노트북이 그림을 `naver/img_src/pd/`에 받아 올리면 그림을 넣어 만든다. ③ K-067(원색·로열 블루) 검사: `pipeline/card_gate.royal_blue()` + before() 1-1 — '쓰지 않음' 판과 판 밖 파란 HEX를 막음(미드나잇 네이비 통과, 기존 카드 사양 6묶음 걸림 0). ④ 사이트 블로그 41편 끝 '이 글은 재미로…' 줄 뺌(K-128, zaoseon-site blog/*.md·seo/daily.py 틀·auto_review가 이제 있으면 막음). push 403 → zaoseon-site `ops/pending_sns-images/20261017j_1.bundle`.

> **① 10/17 19:15 실행 (K-131 B2 3판 · K-135, 대표 18:16 운영앱 요청 mvc6m8lr "돌려쓰기 말고 인포그래픽·차트·학자·고전·영화"):** B2 16편 그림을 '그림 거리' 32장(*7.jpg)으로 바꿨다 — `naver/build_k131_b2v3.py`(글마다 R=심리학 단락 자리: 그 단락이 말한 연구의 진짜 숫자·실험·학자 / C=4절(n28·n29·n24는 1~2절): 고전·우화·신화·속담·책) + 모양 22가지 `naver/diagrams_k131c.py`(가 vbar·dumbbell·line3·bignum·heat·rings·span·axis / 다 exp·person·timeline3·equation·triad·quad·compare·triangle / 라 story·book·scene·proverb·quote·versus). 원고 본문에도 그 거리를 한두 문장(심리 단락 앞 줄 '이 마음이 흘러가는 모양을…'을 연구 문장으로 바꿈). 숫자·연도는 확인한 것만(브릭먼 4.00·3.82·3.33, 뉴턴 120곡 중 3곡·50%, λ 2.25, 고트먼 20분·5:1, 드 메스트르 42일 등). **명화(나)는 이 환경에서 위키미디어가 403이라 못 넣었다** — 대표 컴퓨터나 접속되는 실행에서 사후 70년 지난 것만. 분홍 판처럼 강조색이 흰색이면 `_ink`·`_hf`가 글자색으로 바꾼다. 검사 `k131_check.k135_check`(qa_all): 꼬리표에 K-135 든 글은 도식이 모두 그림 거리 모양, 배치 안 상자+화살표(exp·timeline3) 4장까지. 원고 페이지는 write_page 16편 뒤 CTA 배너 파일만 HEAD로 되돌림. 2판 카드 naver-b2v2-1017 cancel → **naver-b2v3-1017**(맨 앞 한눈에 보기 시트 zaoseon-site `public/naver/img/naver_b2v3_sheet.jpg`). 규칙 줄 `pipeline/rules.py` R69. **B3~B5·새 원고는 원고를 쓸 때부터 그림 거리를 정해 넣는다(K-135).**

> **① 10/17 18:50 실행 (K-133 선 굵게 + K-131 B2 다시, 대표 17:42·17:46):** ① 도식 선 굵기는 `naver/diagrams_k131.py` 맨 위 상수 한 곳(LW 9 주 선 · LW2 8 둘째 선 · BOX 7 테두리 · GRID 3 표 가로줄 · AH=3×LW 채운 삼각형 화살표 머리). 1280 기준 5~7px은 폰(360px)에서 2px 밑이라 9로 잡았다. `k131_check.line_check()`가 LW 7·BOX 4 밑으로 내려가면 막는다. **대표 17:46 "기존은 그냥 냅둬" — B0·B1은 지금 그림 그대로(다시 그리지 않음), 굵은 선은 B2부터.** (`build_k131_b1.py --thick`은 만들어 두었지만 쓰지 않았다.) ② B2 16편 2판: `naver/build_k131_b2v2.py` + 새 모양 18가지 `naver/diagrams_k131b.py`(ladder·twopanel·strip·iceberg·counter·checklist·chat·route·battery·spotlight·ruler·cycle5·split·timer·fork·curve·relay·pick). 세 원 겹침·계단은 뺐고 글의 '해 볼 것'·장면·시간을 그린 그림을 5절(또는 4절·2절) 머리 아래에, 심리 그림은 글마다 다른 모양. 흰 판(k_white: n20·n24·n29)은 `y_gray` 판. **`k131_check`가 배치(pages.json k131 꼬리표 첫 낱말) 안 같은 모양 3번 이상을 막는다**(B1은 대표 승인이라 BATCH_DEBT). 글 줄을 손으로 나눌 땐 `|`(`DG._bl`). 원고 페이지는 make_page.write_page로 16편만 다시 그린 뒤 CTA 배너 파일·다음 원고 버튼은 HEAD 판으로 되돌렸다(write_page의 cta_pick이 새 그림 톤 때문에 다른 세트를 골라서). 승인 카드: 옛 naver-b2-1017 cancel → **naver-b2v2-1017**(33장). push 403 → zaoseon-site `ops/pending_sns-images/20261017h_1.bundle`.

> **① 10/17 17:30 CT 수동 실행 (K-131 B2, 대표 16:58 "지금 계속 진행"):** B2 16편(심리·관계 공통점) 도식 32장 — `naver/build_k131_b2.py`(plan·plan2·plan3). 새 유형 `venn`(세 풀이 겹침, 이름은 원 바깥) · `steps`(겹친 개수 0~3 막대) · `loop`(되풀이 고리 2~3칸, 가운데 개념 이름, 아래 '이렇게 끊어요' 행동) · `stack`(쌓였다 터짐) · `scale`(저울) · `sides`(두 쪽 견주기). 첫 도식은 venn/steps 를 발행일 순으로 번갈아(n31만 sides). q4(옛 심리 흐름)→개념 도식, c4 뺌, s4(겹침 자리 옛 틀)→venn/steps. **배치마다 대표 앱 승인 뒤 ready**(CT 16:58): 카드 naver-b1-1017·naver-b2-1017. build 스크립트는 같은 글에 두 번 돌리면 본문 자리를 못 찾아 멈춘다(이미 고친 글은 인자에서 뺄 것).

> **① 자동 실행 10/17 17:00 (K-131 B1·아침 스하리 예약, D-번호는 zaoseon-site change_log):** ① 앱 승인(16:40)된 sharam-1019-1025 스레드 6건 예약(07:30, 10/25만 서머타임 문제로 10:00 — Metricool 398372236·398372315·398372420·398372523·398372542·398372996). **10/25(스페인 서머타임 끝나는 날)는 KST 아침 예약이 1시간 당겨져 저장된다 — 10:00 이후로 걸고 결과 시각을 꼭 본다(3월 마지막 일요일도).** ② K-131 B1 발행 글 7편(n14·n08·n05·n10·n06·n12·n64) 도식 14장: `naver/build_k131_b1.py`(글 본문의 값만, 옛 설명 그림을 도식으로 바꾸거나 소제목 아래에 넣음). 새 유형 `diagrams_k131.monthgrid`(한 띠의 2월~이듬해 1월 12칸, 그달 띠·관계 꼬리표) · `cross`(여섯 운명학 교차표 ●같은 방향 ○갈림 –말하지 않음) · `band`(시기 띠그래프, 점선 표시는 오른쪽이 위 줄). 이웃 글 첫 도식: n02 wheel→n14 cross→n03 matrix→n08 monthgrid→n05 wheel→n10 months→n06 wheel→n12 calendar→n64 monthgrid — **B2(심리·관계 16편)는 이 순서에 끼어드는 날짜가 있으니 k131_check 를 먼저 돌려 첫 도식을 고른다.** 원고 페이지를 make_page.write_page 로 7편만 다시 그린 뒤 클립 칸 줄·n64 다음 원고 버튼은 HEAD 판으로 되돌렸다(이 환경은 영상이 sparse라 클립 길이가 빠짐).

> **① 자동 실행 10/17 15:45 (K-131 B0, D-373):** 네이버 본문 도식 모듈 `naver/diagrams_k131.py`(months 열두 달 칸·wheel 12띠 관계도·matrix 12x12 교차표·calendar 달력·compass 방위 계산 도식·timeline 연도 흐름, 글 안 계산값만, 판은 그 글 표지 색). 만든 파일→유형은 `naver/diagrams.json`. 검사 `naver/k131_check.py`(qa_all 항목: 도식이 들어간 글은 도식 2종 이상·옛 틀 i/b/s/q/c/d 2장 이하·같은 유형 두 번 금지·발행일 이웃 글 첫 도식 다르게, 나머지는 빚으로 셈 76편). `build_naver_old4.py`에 `diag=` 인자(자리표 대문자 키, 여러 글자 이어 쓰기 "Mb") + 이미 있는 사진은 다시 안 그림. B0 4편: n01 W·M, n02 W·T, n03 X·W, s10 K·G, 옛 c4(해 볼 것) 그림 뺌. 승인 카드 naver-old4-1017에 합침. **다음 배치(B1~B5)는 같은 함수로**: 각 build 파일 secs 자리표에 키를 넣고 diag 를 넘긴다.

> **① 자동 실행 10/17 15시 (D-368~371):** ① 옛 발행글 4편(n01·n02·n03·s10) 새 원고 `naver/build_naver_old4.py`(지금 공개 본문 zaoseon-site data/naver_live 바탕, 제목·검색어·표 유지 + AI 브리핑 기준). 이 넷은 done=True(발행 글)라 fix.html 쪽에 그려진다. 카드 자리는 `naver/planned_cards.json` → make_page.related_cards(지금 달린 카드에 없는 것만 더함). **render_all을 이 환경(영상 sparse)에서 돌리면 다른 원고의 클립 칸 길이가 빠진다 — 새 원고만 남기고 나머지 public/naver/*.html은 되돌릴 것.** ② K-128 검사 `pipeline/disclaimer_audit.py`(qa_all 연결, 빚 `content/audit/disclaimer_baseline.json`). ③ 스레드 아침 스하리 `2026-shari-am/`(ZS_SET 빌더) 10/19~25 6편 승인 대기 — 승인되면 07:30 예약, 10/20은 20:00 글과 합침. 다음 주(10/26~) 6~7편도 같은 사양에 날짜만 바꿔 만든다(일진·육합·삼합 계산, 충 띠 금지). sns-images push 403 → zaoseon-site ops/pending_sns-images/20261017d_1.bundle.

> **① 자동 실행 10/17 11:45 (D-350~352):** 앱 승인된 광고 소재 릴스 igad-reel-1016을 10/17 20:00 인스타 릴스 빈 칸에 예약(Metricool 398277071, 승인 판 e3e51e3 영상, K-128로 '재미로' 문장만 뺌 — 뒤 커밋 fea993c가 같은 파일을 바꿨으니 주소를 바꾸지 말 것). 캐러셀 igad-1016은 예비(skip). natural_audit에 K-029 고객 감사 '고마워요' 검사(인사 꼴만). 인스타·스레드 주간 성과 수집 시작(zaoseon-site data/analytics/sns_weekly.json, 매주 월요일 ①). sns-images push는 이번에도 403 → zaoseon-site ops/pending_sns-images/20261017c_1.bundle.

> **① 자동 실행 10/16 19:50 (D-299):** 이벤트 승인 카드 전부 처리 끝 확인. 21:30 팔로우 이벤트 릴스(397530639)에 Instagram 무관 고지가 없는 것은 **대표가 빼라고 지시한 것** — 다시 넣지 않는다(기준 K-110: 대표가 말한 면책 문구가 바로 이 무관 고지 — 앞으로 이벤트 글에 넣지 않는다). cover-1103a·b·1105b·1106a·b·1107b 7장은 K-097(캐러셀 멈춤)로 만들지 않는다. 남은 것: 10/28 후기(동의한 후기 모인 뒤, 캐러셀 아닌 형식으로). sns-images push는 이번에도 403.

> **① 자동 실행 10/16 11:55:** 앱 승인된 sharitrial-1015(스하리+체험단 스레드 카드 3차)를 10/16 21:00 스레드 빈 칸에 예약(id 397372654, D-292). 클립 v3 승인(10/15 23:38) → zaoseon-site data/clip_hold.json allow 16개, reel_swaps done. to-content R26 질문 말투 항목 완료(캡션 틀 0곳, D-293). 다음: 10/28 후기 카드(후기 동의 받은 뒤), cover-1103a·b·1105b·1106a·b·1107b 7장 제작(10/9 승인됨), 11/1 이후 클립 v3.

> **① 자동 실행 10/15 19:45:** 앱 승인된 close-1019(10/19 19:00 스레드, id 396709356)·pick-1020(10/20 17:00 스레드, '모두 감사드려요' 반영, id 396709384) Metricool 예약 완료(D-281). draw-1022·1029 스토리 배경은 승인됨, 대표 손작업이라 예약 없음. 클립 v3(clips-v3-1016-1031)는 아직 승인 전이라 clip_hold allow 그대로. 성과 스냅샷 capture-B 저장(D-282). 다음: 클립 v3 승인되면 allow 16개, 10/28 후기 카드, cover-1103a·b 7장.

> **① 자동 실행 10/15 11:45:** 체험단 마감 알림(close-1019, 10/19 19:00 스레드)·선정 발표(pick-1020, 10/20 17:00 스레드) 카드 1장+글, 팔로우 이벤트 1·2차 발표 스토리 배경(draw-1022-story·draw-1029-story, 대표가 직접 올림) 제작(`2026-event/build.py`, 검사 0건) → reel_swaps status new(승인 대기). 10/31 얼리버드 마감은 기존 예약(10/30 18:30 두 채널, 10/31 글 끝줄)으로 이미 덮여 있어 따로 안 만듦. 다음: 승인되면 예약, 10/28 후기 카드(후기 동의 받은 뒤), cover-1103a·b 7장.

> **네이버 클립 v3 (10/15 대표 2차 지적: v2가 제작 가이드 확정판 규칙을 안 따름 — 배지 글 가운데·박스 아래 글이 하단 핸들에 붙음·글자 작음·여백 불균형·입말):** v2(`pipeline/clip_v2.py`)는 쓰지 않는다. 클립은 `content/clips_v3.py`(규칙 엔진 clip_motion만 사용: 상단 띠·하단 주소·안전 영역·묶음 가운데 910·제목 96~104px·본문 54px 이상·상자 글 정중앙·자막 엄격 R60~R64·장면마다 다른 효과·배경 날마다 차례·끝 장면은 글에 맞춘 질문+'블로그에서 전체 글 보기') + 설명 `content/clips_v3.json`. 렌더하면 자막·배치·가로 안전 영역 검사가 먼저 돈다. 렌더 뒤 crf 26으로 줄여 커밋(영상은 sparse라 `git add --sparse`). 승인 카드 `clips-v3-1016-1031`(v2 카드는 cancel). 검사는 동시에 두 개 돌리지 말 것(layout_audit가 /tmp/_l1.png를 같이 씀). 11/1 이후 클립도 clips_v3.py에 장면 함수를 더해 만든다. **(10/16 대표 요청 mvaez5dl) clips_v3.py는 소리 없이 렌더하므로, 렌더 뒤 반드시 `python3 pipeline/clip_v3_music.py <id>`로 음악을 입혀 `clips_v3m/`에 저장하고 앱 주소(post_clips.json video)는 clips_v3m 판을 건다. 네이버 클립은 올릴 때 음악을 따로 못 붙인다.**
> **네이버 클립 v2 (10/15 대표: "템플릿 양산형 저품질로 보일 소지"):** 클립은 **하루 1개**, 그날 12:00 발행 글과 짝. `content/clips_v2.json` + `python3 pipeline/clip_v2.py`(검사 `--audit`, qa_all에도 들어감). 첫 장면이 곧 그 글의 실제 내용이고 썸네일이다(고정 첫·끝 장면, 정월 얼굴, 고정 문장·태그 자리 금지). 장면 모양(table·notebook·choice·progress·timeline·phone·chat·schedule·receipt·battery·jars·masks·roles…)과 색을 글마다 바꾸고, 이웃 날 첫 장면 모양이 같으면 검사가 막는다. 옛 일간·글 연결·릴스 재활용 클립은 앱 할 일에서 내림(zaoseon-site `data/clip_hold.json`, 승인된 v2 id만 allow에 넣는다). 10/16~10/31 16편 승인 카드 `clips-v2-1016-1031`. 11/1 이후 게시물 클립(n47~ p1)도 같은 방식으로 다시 만들 것.

> **① 자동 실행 11/14 11:45 (릴스 실험 11/21 도화, 승인분 예약):** 승인된 reeltest-1119·1120·threads-1120-byeong 을 Metricool 에 예약(427686071·427686076·427686080), 1118·v2 카드는 CT 가 이미 건 id 로 done. 11/21(토) 17:00 실험 편 `2026-reels-test/dohwa/ad.html`(형식 D — 꽃잎 훅·사전 뜻 타자·띠 묶음→도화 글자 구조도·2027 도화 달 링 넷, 글은 네이버 n79 그대로, 판 p_black) → `reel_1121_dohwa.mp4`, 카드 reeltest-1121·threads-1121-dohwa(new). 균형 관문 요령: 타자 효과는 0.7초 안에 끝내야 '상하 균형' 1초 규칙에 안 걸림, 짙은 판 위 칩 색은 판과 48 넘게 달라야 균형 검사가 칩을 내용으로 셈(#4D4D4D). threads-1119-eul 은 문구 고친 뒤 재승인 대기라 예약 안 함.
> **① 자동 실행 11/13 19:45 (릴스 실험 11/19·11/20, K-187·188·197·203):** 11/19 을 `2026-reels-test/eul/ad.html`(형식 E 카톡 — 말풍선은 보이는 것끼리 묶어 칸 가운데에 앉히는 `stack()` 함수, K-203 균형 통과) · 11/20 병 `byeong/ad.html`(형식 A — 꺼진 방 0.5초 켜짐·점 불켜기·해·기분 막대·30분 링). 글은 2026-ilgan3 REELS 문장 그대로. 카드 reeltest-1119·1120 + threads-1119-eul·1120-byeong(new). **이 클라우드에서 소리 붙이기는 `pip install mido` + `apt-get install fluidsynth` 가 있어야 돈다**(없으면 렌더 뒤 소리붙이기에서 멈춤). sparse 사본이면 `ads/`(fx_log.json)도 받아야 기법 겹침 관문이 앞 3편을 읽는다.

# 자오선 ① 콘텐츠 운영 세션 인계문

> **맨 먼저 (10/4 인계):** zaoseon-site `ops/인계_2026-10-04_프로젝트대화.md`(오늘 한 일, 예약 상태, 남은 일, 조심할 것), 영상·카드 다시 만드는 법 `ops/영상_이미지_다시_만드는_법.md`. 이 인계문의 옛 내용과 어긋나면 위 문서가 맞다.
> **콘텐츠를 만들기 전에 먼저 읽는다 (10/4):** zaoseon-site `docs/콘텐츠_제작_가이드.md`(주제 선정, OSMU, 채널별 제작 규칙, 검수를 한곳에 모음), `docs/주제선정_점수표.md`, `docs/수정기록.md`. 10/4부터 콘텐츠 운영은 프로젝트 대화가 맡는 중이다(`ops/to-content.md`의 알림 참고). 이 인계문의 옛 계획보다 위 문서와 일정 원본(`ops/README.md` 표)이 우선한다.

> **글말 "결"·"겹" 금지 (10/11 대표, zaoseon-site 수정 기록 D-171):** "타고난 결", "~하는 결이에요", "결이 맞다·다르다", "두 겹으로"는 쓰지 않는다. 타고난 성격 / ~하는 성격이에요 / 큰 틀 / 숫자의 뜻 / 잘 맞는다 / 두 번 겹친다로 쓴다. 원고·캡션·영상 글자를 만들면 `python3 pipeline/natural_audit.py`가 0곳인지 확인한다(이 말을 잡는 검사 5종 추가). 이미 만든 영상·이미지 속 글자와 네이버에 발행·예약한 글은 그대로이니 다시 만들 때 바꾼다. 받은 일은 zaoseon-site `ops/to-content.md` [알림 10/11].

> **세션끼리 일 넘기기 (9/29):** 시작하면 zaoseon-site 저장소(비공개)를 받아 `ops/README.md` 규칙대로 `ops/to-content.md`의 [열림] 항목부터 처리한다. ②·③에 넘길 일은 `ops/to-support.md`·`ops/to-dev.md`에 직접 쓴다. 대표가 중간에서 전달하지 않는다. 대표 시작 말은 "자오선 ① 시작" + GitHub 키로 충분하다.
> 새 대화의 Claude는 이 문서와 README.md를 먼저 읽고 작업한다.
> 최종 갱신: 2026-09-29 (세션을 셋으로 나눔)

> **일일 제작 절차에 "네이버 클립(릴스 재활용)" 단계 추가 (10/12 대표 승인 21:43, 수정 기록 D-190):** 매일 올리는 인스타 릴스를 네이버 클립으로 재활용한다. 하루 1개, 음악 없음.
> 1. 그날 릴스의 원본 mp4(저장소 안 경로)를 정한다. 릴스 끝의 팔로우·프로필 링크 장면이 어디서 시작하는지 `python3 pipeline/clip_from_reel.py --detect 영상.mp4`로 본다(= `trim_end`).
> 2. `content/clips_from_reels.json` 맨 아래에 한 개 추가: `id`(rc-MMDD-이름), `upload`(올릴 날, 하루 1개), `reel_date`, `src`, `trim_end`, `blog`(스티커로 걸 글 번호, 발행된 뒤 올림), `kicker`·`hook`(클립 전용 첫 장면, 릴스 제목과 다른 말)·`thumb`(썸네일 문구), `desc`(300자 이하, 코칭 한 줄·"블로그에서 전체 글" 문장, 주소 금지), `tags`(5개, 첫째 사주). 릴스 화면에 "프로필 링크"·"상담가"가 보이면 `masks`로 가린다(2027 띠 릴스는 `"panel": true`).
> 3. `python3 pipeline/clip_from_reel.py --id <id>` → `clips_reel/<id>.mp4`(첫 장면 2.6초 + 릴스 본문 + 끝 장면 3초 "블로그에서 전체 글 보기 · zaoseon.com")와 `_thumb.png`, `_check.png`. **`_check.png`를 눈으로 본다**(글자 잘림, 빨간 선 = 안전영역, 팔로우 장면이 남지 않았는지).
> 4. `python3 pipeline/qa_all.py`(자동으로 이 클립 설명·소리 없음·1080x1920 검사)와 `python3 pipeline/natural_audit.py`(0곳). commit·push → `clips_reel/QUEUE.md`(올릴 날·영상 raw 주소·설명 주소·연결 블로그 글 표)가 대표용 큐다.
> 5. 대표가 하는 일(업로드는 네이버가 이 환경에서 막혀 자동화 불가, PC도 불가·폰 블로그 앱만): 폰에서 QUEUE.md의 영상 주소를 열어 사진첩에 저장 → 설명 글 주소를 열어 전체 복사 → 네이버 블로그 앱 + → 클립 만들기 → 영상 선택 → 설명 붙여넣기 → 블로그 스티커로 표의 글 연결 → 올리기.
> **원고 3-1 클립 칸 (10/14 대표, D-241·앱 요청 mv7q2y49):** 블로그 '내 클립'에는 폰 블로그 앱으로 올린 클립만 뜬다. `naver/make_page.py`의 3-1 칸은 `content/blog_app_clips.json`(블로그 앱으로 올린 클립 목록, 대표가 새로 올리면 한 줄 추가)과 `clips_from_reels.json`의 `blog` 짝으로 만든다(clips_sop 안 씀). 원고 안내에 '글 연결 클립'이라는 말은 쓰지 않는다.
> 기존 "글 연결 클립·게시물 클립"(`content/clips_sop.py`, 10/13~12/2 하루 1개씩 배정)과 올리는 날이 겹친다. 어느 쪽을 그날 1개로 할지는 대표 결정 대기(D-190 기록).

## 세션 구분 (2026-09-29 대표 결정)

| 세션 | 맡는 일 | 인계문 |
|---|---|---|
| **① 콘텐츠 운영 (이 문서)** | SNS 2주 제작·예약, 네이버 블로그 키트, 사이트 블로그 글 작성·발행 | zaoseon/sns-images `HANDOFF.md` |
| ② 고객 응대 | SNS 댓글·DM, 무료 풀이 문의, 주문 처리(감정서 작성·검수·발송), 환불·문의 메일 | zaoseon/zaoseon-site `HANDOFF_SUPPORT.md` |
| ③ 개발·상품 | 사이트 수정, KCP 결제, 자동화, 새 상품(육효 등), 크몽 키트, 감정서 형식 | zaoseon/zaoseon-site `HANDOFF.md` |

경계: 블로그 글 쓰기·발행은 ①, 블로그 기능(목록 페이지, 예약 발행 장치)은 ③. 새 상품의 홍보 콘텐츠는 ①.
시작 말: "자오선 콘텐츠 운영 시작. sns-images 인계문 읽고 이어서" + GitHub 키.

## 0. 한 줄 요약

자오선(子午線) 사주 감정서 서비스의 인스타그램·스레드 계정을 운영한다.
Claude가 2주 단위로 원고·이미지를 만들고, 이 저장소에 올리고, Metricool로 예약한다.
대표는 2주마다 요청하고, 댓글에 답한다.

## 1. 계정과 연결

| 항목 | 값 |
|---|---|
| 인스타·스레드 계정 | zaoseon.jeongwol (두 채널 같은 이름) |
| 운영 구글 계정 | zaoseon@gmail.com (Metricool, 캘린더, 인스타 모두 이 계정) |
| Metricool 브랜드 id | 7114921 (시간대 Asia/Seoul, 무료 요금제) |
| GitHub | 조직 zaoseon / 저장소 sns-images (공개). 대표 개인 계정 brainbridge2026이 조직 관리자 |
| 이미지 공개 주소 | https://raw.githubusercontent.com/zaoseon/sns-images/main/<폴더>/<파일> |
| 접근 키 | fine-grained `zaoseon-claude`, 저장소 sns-images + zaoseon-site, Contents read/write, 2026-09-29 발급 1년. 대표에게 받는다. **이 저장소에 절대 쓰지 않는다(공개 저장소).** |
| 사이트 저장소 | zaoseon/zaoseon-site (비공개). 판매 사이트라 GitHub Pages 금지, Cloudflare Pages로 게시 예정 |
| 캘린더 | zaoseon@gmail.com 기본 캘린더 |

claude.ai 연결(커넥터): Metricool, Google Calendar, Google Drive. 새 대화에서 꺼져 있으면 대표에게 켜 달라고 한다.

## 2. 지금 상태 (2026-09-29)

- 9/28(월) ~ 10/11(일) 게시물 28개 × 인스타·스레드 = **56건 예약 완료** (getScheduledPosts로 확인됨)
- 이미지: `2026-w40/` 45장. 제작 도구: `pipeline/render.py`
- 게시 시각: 매일 08:00, 21:00 (KST)
- 9/29 수정: 스레드 전 게시물(10/11까지)에 주제 태그 1개(본문 끝 `#사주` 형식, 정상 작동 확인). 일간 시리즈 등 첫 줄을 후킹 문장으로 교체(인스타 캡션 포함). 스레드 10/3·10/9·10/10 밤은 이미지 없는 연애·직장 질문 글로 교체(인스타는 기존 운명학 소개 카드 유지). 참여 글을 10/4 밤으로 앞당김(10/11 밤도 유지), 10/4 밤 '기억에 남는 한마디'는 삭제
- 9/28 21:00 인스타(연락 스타일 질문) 게시 실패(Unknown) → 9/29 12:30 재예약
- 9/28 대표가 남의 글에 답글을 몰아서 달다가 5~6개가 스팸으로 삭제됨. 팔로워 1명(9/29 기준)
- 크몽 서비스: 심사 대기 중(약 7일). 승인 전에는 판매 링크·판매 문장 없음. 승인되면 프로필 링크에 크몽 주소
- 접근 키: 9/29 새 키(1년)로 교체 완료. 대표가 이전 키 삭제 예정
- 무료 결과 페이지: https://claude.ai/artifact/2ywMM4uTr6yPGiCvMTPbTX (임시). 자오선 사이트(Cloudflare) 공개 후 프로필 링크를 사이트 주소로 바꾼다

### 캘린더 알림 (zaoseon@gmail.com)

| 일정 | 시각 | id |
|---|---|---|
| 다음 2주 SNS 게시물 요청 | 격주 금 10:00, 첫 회 10/9 | gdhvrjebsvtv6kajd26vvk7d1o |
| GitHub 접근 키 새로 만들기 | 2027-09-15 10:00 (만료 2주 전) | 9/29 새로 만듦 |
| **트렌디 표현 월간 점검**(신조어 테스트·요즘 뜨는 밈·기사 검색 → 목록 갱신) | **매월 8일**(첫 점검 2026-10-08, 다음 2026-11-08) | `content/trendy_log.json`에 기록 · `content/trendy_lines.json` 갱신 · `python3 pipeline/trendy_audit.py` 통과(규칙 R24·R25) |

### 2026-w42 진행 (9/29)
- 원고 `content/2026-w42.json`(생성 스크립트 `content/build_2026-w42.py`), 이미지 `2026-w42/` 92장 push 완료, 공개 주소 200 확인
- 아침: 10/12·10/19 주간 기운, 나머지 12일은 2027 띠별 운세(쥐→돼지, 인스타 5장 캐러셀, 스레드는 표지 1장)
- 밤: 선택형 질문(스레드는 이미지 없음, 인스타는 질문 카드), 참여 글 10/17·10/24, 상강 10/23
- STRATEGY.md 반영: 스레드 글 끝 질문, 10/15 밤 돈 들어오는 띠 TOP3, 10/17·10/24 밤 무료 한 줄 사주 1·2번째, 인스타 해시태그 5개
- **Metricool 예약 56/56건 완료 (9/29, getScheduledPosts로 확인).** 10/25 아침 돼지띠는 10:00으로 예약(아래 7번 서머타임 문제)
- 띠별 테스트 릴스 12개 예약 완료(9/29): 각 띠 날 12:00, 인스타 TRIAL_REEL, 영상 `2026-w42/reel_NN.mp4`(1080x1920, 18초, 무음). 제작 `pipeline/reels.py`, 예약 입력 `pipeline/reel_payloads.py`. 자동 공유(shareTrialAutomatically)는 꺼져 있어 반응 좋은 릴스는 대표가 앱에서 팔로워에게 공유
- 게시 시각 근거: 08:00·21:00은 w40부터 이어 온 시각. Metricool 추천(인스타)은 평일 10시·18시 높음, 주말 낮음(계정 데이터가 거의 없어 일반값일 수 있음). 12:00 릴스로 낮 시간을 시험하고, 2주 뒤 시간대별 반응을 비교해 정한다

## 3. 새 대화 첫 작업

1. 대표가 준 키로 push 되는지 확인 (키는 파일·저장소에 쓰지 않는다)
2. Metricool getBrandSettings로 인스타·스레드 연결 상태 확인
3. 대표가 2주 반응(팔로워 수, 반응 좋은 글)을 알려 주면 기록 표(README)에 적는다

## 4. 2주 제작 절차

README "2주마다 하는 일" 그대로. 요점만:

1. `content/YYYY-wNN.json` 작성 (게시물 28개)
2. `python3 pipeline/render.py content/YYYY-wNN.json`
3. 이미지 몇 장을 직접 열어 확인 (글자 잘림, 한자 깨짐)
4. commit, push, 공개 주소가 200으로 열리는지 curl로 확인
5. Metricool `createScheduledPost`: 인스타와 스레드를 **따로** 예약 (캡션이 다르다)
   - **R01C-2F 송신 안전잠금 — 조건 없이 필수(2026-12-09 본선 마무리 1차, 옛 순서 폐지 · 우회 0)**: 게시물마다 ① kcos 묶음(`kcos-motion tools/bundle.py new zaoseon …` → `add` → `audit` → 원고 승인 → `approval_binding` 결속 → 소유자 서명 결정 → `approve --scope publish --binding`) → ② `python pipeline/send_lock.py begin <bundle.json> --channel <채널> --account <계정>` → ③ `python pipeline/send_lock.py payload <송신표> <payloads.py·reel_payloads.py 미리보기 한 건> --out <본문.json>`(송신표 check + 미디어 공개 주소 바이트 = 송신표 바이트, 통과해야 draft:false 본문이 나옴) → ④ 그 본문 그대로 `createScheduledPost` 한 번 → ⑤ `finish <송신표> --result sent --platform-id <예약 id>`(못 만들었다고 확정된 응답은 `not_sent`, 끊김·시간 초과는 `unknown` — 다시 보내지 않고 `kcos-motion tools/send_resolve.py`) → ⑥ 6단계에서 `python pipeline/send_lock.py audit <getScheduledPosts 결과.json> --since <오늘>` 우회 0건. **payloads.py·reel_payloads.py 결과(draft:true 미리보기)를 그대로 예약하지 않는다.** 대장 폴더·HMAC 키·소유자 서명 키가 등록되지 않아 begin 이 막히면 보내지 않고 대표에게 등록을 요청한다(옛 순서로 돌아가지 않음). 판정·대장은 kcos-motion `tools/publish_send.py`(R01C-2E).
   - 인스타: `media`에 이미지 주소, `instagramData: {"type":"POST","isAiGenerated":false}`
   - 스레드: `threadsData: {}`, 이어쓰기는 `descendants`
   - 주간 기운: 인스타 9장 슬라이드, 스레드 3개 이어쓰기 (render.week_texts 사용)
6. `getScheduledPosts`로 건수 확인, README 기록 표에 한 줄 추가

한 답변에서 도구 호출 횟수가 모자라면 중간 보고하고 "계속"을 받는다.

**다음 차례: 2026-w44 = 10/26(월) ~ 11/8(일).** 월요일 아침은 10/26, 11/2 주간 기운. 11/7 입동. STRATEGY.md 콘텐츠 축을 따른다.


### w40 밤 5개 교체 (9/29)
- 10/3·10/5·10/6·10/9·10/10 21:00 인스타·스레드 10건을 세 지도 교차 글로 바꿨다(updateScheduledPost). 원고 `content/build_2026-w40fix.py`, 이미지 `2026-w40fix/`
- 렌더러에 `cross` 형식 추가 (STRATEGY.md 3-1)

### w42 밤 7개 교체 (9/29)
- 10/12·14·16·18·20·21·22 21:00 인스타·스레드 14건을 교차형 + 행동 유도 3종으로 바꿨다. 원고 `content/build_2026-w42fix.py`, 이미지 `2026-w42fix/`

### w42 추가 (9/29)
- 스레드 점심 12:30 14개 예약 (원고 `content/build_2026-w42-lunch.py`). 그중 4개는 무료 한 줄 사주
- 무료 한 줄 사주 번호: 10/12 1, 10/14 2, 10/17 밤 3, 10/19 4, 10/21 5, 10/24 밤 6. 선착순 10분. 다음 번호는 7번째부터
- 10/25 12:30 스레드에서 "다음 주 띠별 궁합 편"을 약속했다 → w44에 띠별 궁합 넣기 (댓글 많은 띠부터)
- 10/12~10/25 예약 합계: 인스타·스레드 56 + 테스트 릴스 12 + 스레드 점심 14 = 82건

### 콘텐츠 상황판 (9/29)
- 주소: https://claude.ai/artifact/FRSBs2mojChdkoCMEDn9YY (원본 `pipeline/dashboard.html`)
- 인스타·스레드·릴스: 페이지가 Metricool getScheduledPosts를 대표 권한으로 직접 읽음(5분마다 갱신). 따로 입력할 것 없음
- 블로그: 상황판 db `blog` 모음. 문서 id `naver-NN`, `site-<slug>`. 필드 channel(naver|site), date, time, title, status(planned|scheduled|published), url, no. 네이버 views/likes/comments는 대표가 상황판에서 숫자만 입력(선택)
- 반응 기록: db `reports` 모음. 2주마다 문서 하나 추가: period("10/12~10/25"), followers{instagram,threads}, best[], worst[], next[], note
- **2주 제작 때마다:** 새 네이버·사이트 글을 `blog`에 write_db로 추가, 발행된 글은 status를 published로, 지난 2주 반응을 `reports`에 기록
- 인스타 반응 수치 자동 읽기(getAnalyticsDataByMetrics)는 9/29 도구 승인을 못 받아 아직 없음. 승인되면 상황판에 추가
- 네이버 발행: 1편 띠별 운세(발행, blog.naver.com/zaoseon/224425927427), 10월 손없는날(발행, …/224426864022), 2편 삼재 10/1 21:00 예약(대표 확인), 3편 궁합 10/3 21:00 예약. 발행되면 `naver/published.json`에 주소를 채운다

### 네이버 4~7편 (9/29)
- 키트 https://claude.ai/artifact/2tDGQEP9WYMFLp5Tbfdsax 에 추가. 원고 `naver/build_naver_04_07.py`, 이미지 `naver/img/` (**960x480, 2:1** — 9/30 대표: 3:2도 너무 큼. 파일 이름에 검색어. 표·칸은 4개면 2x2)
- 10/7 양띠, 10/10 돈 들어오는 띠 TOP3, 10/14 소띠, 10/17 연애 스타일 10가지(일간 × 별자리 교차)

### 10/1~10/11 약속 맞추기 (9/30)
- 밤 6개(10/1·2·4·7·8·11)를 세 지도 테스트로 교체(원고 `content/build_2026-w40tests.py`, 이미지 `2026-w40tests/`), 다음 날 예고 포함
- 무료 한 줄 사주 번호 새로: 10/5 1, 10/7 2(스레드 점심 새로 예약), 10/12 3, 10/14 4, 10/17 밤 5, 10/19 6, 10/21 7, 10/24 밤 8. 모두 "팔로워 먼저". 카드 `2026-free-cards/`. 댓글 알림 8개도 번호·시각 맞춤(10/4·10/11 참여 글 알림 → 10/5·10/7 12:40으로 옮김)
- 인스타 12:00 훅 릴스 10/1~10/11 11개(REEL) 예약

### 10/12~10/25 약속 맞추기 (9/30 계속)
- 밤 질문 3개(10/13 회의, 10/19 월요일, 10/25 2027 바람)를 세 지도 테스트로 교체(`content/build_2026-w42tests.py`, `2026-w42tests/`)
- 10/15 돈 들어오는 띠 TOP3, 10/23 상강은 "특별편"으로 유지
- 남은 작은 틈(다음 월요일 작업): 10/3·5·6·9·10·12·14·16·18·20·21·22 밤 테스트에는 "내일 밤 9시" 예고가 없음. 10/13~10/25 띠 릴스는 TRIAL_REEL이라 프로필에 안 쌓임 → 일반 REEL로 바꿀지 10/5 성과 보고 결정. 10/12 12:00 인스타 릴스 없음

### 캐러셀 도입 (10/1 대표 결정: "캐러셀도 하고 릴스도 올리고")
- 대표가 다른 계정 캐러셀(teu.insight 등, 4:5 비율, 오른쪽 위 페이지 배지 N/M, 굵은 헤드라인 한 줄 강조+짧은 본문, 하단 계정 핸들) 참고 자료를 줌 → 3장 릴스에 다 욱여넣지 않고 **슬라이드 1장=메시지 1개**로 나누면 효과 없이도 안 지루하다는 결론
- **하루 구성을 릴스+캐러셀 둘 다로.** 08:00 자리(기존 "정보 카드")를 **캐러셀 5장**으로 교체(10/2부터). 12:00 릴스, 21:00 밤 테스트는 유지. 10/1만 08:00이 이미 발행돼 저녁 19:00에 캐러셀 추가 예약(Metricool id 385442840)
- 캐러셀 코드: 4:5(1080x1350), `base()`(사진+하단 그라데이션, reel2와 같은 원리), `page_badge()`, `headline()`(폭 맞춰 자동 크기, 한 줄 노랑 강조 가능), `body()`, `handle()`(계정 아이콘+이름). 이번 대화 마지막 스크립트 — **다음 할 일: `pipeline/carousel.py`로 정식 모듈화**(reel3.py와 같이 아직 임시 스크립트)
- **얼굴은 "하루 1개" 기준, 캐러셀 안에서는 바꾸지 않는다(10/1 대표 지적: 5장마다 다른 얼굴을 쓰면 13종 자산이 3일도 안 가 소진됨).** 참고 이미지들도 한 캐러셀 안에서는 같은 인물 사진을 계속 씀
- 그날 릴스에 쓴 얼굴을 그날 캐러셀에도 그대로 쓴다(병화=로우번, 정화=생머리 …). 13종이면 13일치, 그 이후 순환하거나 추가 변주 제작
- **7장 구성(10/1 밤 최종, 5장→7장 확장: "분량이 적다"는 지적 반영).** 기존 08:00 캡션의 "성격·사랑·일·돈" 네 영역을 각각 슬라이드로 분리: ①표지 ②성격 ③연애 ④돈 ⑤오행차트 ⑥조언 ⑦CTA. 각 본문 슬라이드 위에 작은 원소색 배지(성격/연애/돈/조언)를 얼굴 바로 아래에 둠
- 이전 5장 구성(참고용, 폐기)v2(10/1 밤 확정, 참고 계정 4개 반영): ①표지(원소색 강조, brand2.EL[오늘 오행] 사용 — 병화=불=코랄, 날마다 자동으로 바뀜) ②본문(흐린 배경+가운데 정렬 텍스트) ③차트(오행 막대그래프 — 그날 일간의 오행이 강조색으로 높게) ④본문(흐린 배경+가운데, 조언) ⑤CTA(위쪽 프로필을 가리키는 큰 화살표 + "프로필 링크 누르면 1초" + 하단 보조로 작은 댓글 유도)
- 캡션에는 "넘기면서 확인해 보세요 →" + 들어있는 영역 요약("성격·연애·돈까지 한 번에 봐요") 필수
- 참고한 것: teu.insight(페이지 배지·헤드라인 강조), seoa.notes(원소색 변주 아이디어), forceteller_official(프로필 위쪽 화살표 CTA), whopdwho(핸들을 이미지 안에 직접 노출)

### 인스타 비주얼 최종 확정 (9/30 밤, 대표 승인)
- **방식: 사진 위 자막 직접 오버레이.** 카드·액자·배지 틀 전부 폐기. 캐러셀 분리 대신 사진 전체화면 + 글자 오버레이(사주나루·fortune88 실측 방식)
- 배경: 사진이 없는 곳은 자오선 검정(정본 `assets/palettes/color_combos.json` `자오선_검정` 을 읽음 — 옛 진회색은 대표 2026-12-08 폐기, K-392) + "子午線" 또는 그날 한자(丙 등) 초대형 흐린 워터마크(우측)
- 인물: 누끼(characters/cut/)를 화면 전체 높이로 꽉 채워 배치(스튜디오 회색 배경 안 씀). 상단에 억지 어둡게 처리 넣지 말 것(이마에 선 생김, 9/30 발견)
- 텍스트: 전부 Pretendard Black, 검정 외곽선(stroke_width 3~5), 흰색 또는 노랑. 크기는 고정값 금지 — `render.fit_size()`로 안전폭(W-80)의 92~95%를 채우도록 자동 계산
- 하단 460px 검정 그라데이션 위에 글자 배치(가독성)
- 3장면 구성 유지하되 카드형 대신 매 장면 사진+오버레이: ① 훅+부제+계정핸들+좋아요표시 ② 오늘의 카드 제목+설명 2줄+팁(카드 없이 사진 위 직접) ③ 오늘 내용 맞춤 질문+노란 CTA버튼("+아이콘, 떠오르면 태그하고 팔로우까지")+다음 편 예고(내용 자동 반영, 템플릿 반복 금지)
- **캐러셀도 릴스와 같은 얼굴 보호 원칙.** 얼굴은 절대 블러/워터마크 처리하지 않고 선명하게 둔다(10/1 아침 대표 지적: "왜 얼굴을 흐리게 하고 그걸 또 텍스트로 가리냐"). 텍스트는 FACE_SAFE(H*0.40) 아래 구역에서만, 그 구역 안에서 세로 가운데 정렬 + 남는 공간 없이 크기 자동 확대
- **얼굴 보호 원칙(릴스, 9/30 밤, 사고 2번 겪고 확정): 자막은 항상 하단 그라데이션 구역에만.** 얼굴이 있는 상단은 절대 침범 금지. 구현: 아래서 위로 필요한 요소(예고→버튼→본문→제목)의 높이를 먼저 계산해 쌓고, 맨 위(top_y)가 "얼굴 보호선"(H-그라데이션높이+20)보다 위로 올라가면 글자 크기를 자동으로 줄인다. scene2(설명), scene3(마무리) 모두 이 방식. scene1(훅)은 원래도 하단에만 텍스트가 있어 안전
- **줄바꿈(9/30 밤 확정): 쉼표 기준으로 자연스럽게 끊는다.** 폭 맞춰 억지로 자르지 않는다("natural_lines" 함수, 쉼표 뒤에서 분리). 줄간격은 폰트 크기의 약 1.4배(LINE_GAP 0.42), 문장(쉼표 단위) 사이는 34px 추가 간격
- **크기(9/30 밤 확정): 찔끔찔끔 키우지 말고 폭의 92~98%까지 자동 계산(fit_size).** 제목류 캡 100~150px, 본문 56~80px, 질문 72~120px, 버튼 글자 52~64px. 고정 px 절대 금지 — 항상 fit_size로 그 줄에 맞는 값을 구한다
- **1번(훅)·3번(마무리)은 같은 배경 사진(같은 인물 크롭)을 써서 영상이 하나로 이어지게 한다.** 2번(설명)은 같은 사진을 써도 되고 표정 다른 변주로 바꿔도 됨(대표 선택 가능)
- 코드: `pipeline/reel2.py`에 `fit_size()` 있음. **실제 완성 함수(base_with_photo/cap_line/scene1/scene2/scene3)는 아직 임시 스크립트로만 존재 — 다음 세션이 가장 먼저 할 일: 이 대화 마지막 버전을 `pipeline/reel3.py`로 정식 모듈화할 것.** 10/1 완성물은 `2026-final3/` 폴더와 Metricool(uuid -682999539229110828)에 있음, 이걸 그대로 참고해서 코드를 재구성
- 10/1 릴스만 새 스타일 적용 완료(Metricool id 385088172). **10/2~10/11 나머지 9개는 아직 구 스타일 — 내일(10/1) 반응 보고 구조를 최종 확정한 뒤 한 번에 교체할 것.** 성급하게 오늘 밤 다 바꾸지 않기로 함(대표 9/30 결정: "일단 하나 반영해서 반응 보고 내일 이어서")
- 캐릭터: 로우 번(v1) 외 변주 13종 보유. 날짜별 다른 얼굴 적용은 구조 확정 후 순서대로

### 인스타 개편 1차 (9/30, 경쟁 분석 반영)
- 릴스 새 틀 `pipeline/reel2.py`: 어두운 바탕 + 정월 얼굴 크게 + 노랑 대형 자막 + 상단 노랑 배지("정월의 세 지도 #n" / "정월의 태어난 날"). 10/1~10/11 12:00 릴스 11개를 새 틀로 교체(`2026-w40reel2/`), 세 지도 릴스는 #1~#4(10/3·5·10·11). 정월 얼굴이 나오는 게시물은 isAiGenerated=true + 화면에 AI 표시
- 캐러셀 새 틀 `pipeline/brand2.py`: 크림·원소 색 + 정월 아치 액자(cover/test_card)
- **월간 정월**: 매월 1일 18:30 띠별 운세 캐러셀(인스타) + 스레드 글. 10월호 `2026-monthly-10/`. 다음은 11/1 11월호
- **정월의 카드 고르기** 릴스: 토 18:00, 카드 3장(東·西·數) → 풀이는 캡션에 공개(DM 없음). 10/3, 10/10 예약(`2026-pick/`)
- 다음 틈: 10/12~10/25 띠 릴스(TRIAL)도 새 틀로 바꿀지, 밤 테스트 카드(인스타 21:00)를 brand2 밝은 카드로 바꿀지 10/5 성과 보고 결정

### 9/30 밤 결정: 비주얼·내부 링크·클립·발행량
- 비주얼: 검은 바탕+금색 글씨는 다른 운세 블로그와 비슷해 보인다(대표 지적). 네이버·SNS 모두 새 체계(brand2: 크림·원소 색 + 정월)로 옮긴다. 정월은 누끼(`characters/jeongwol_base_cut.png`, rembg isnet-general-use) + 변주 8종(`characters/PROMPTS.md`, 대표가 이미지 생성 후 올리면 ①이 누끼·배경 합성)
- 네이버 내부 링크: 모든 새 원고 본문 끝(CTA 배너 위)에 "👇 유도 문구" + 발행된 다른 글 링크 카드. `make_page.add(..., related={"id":..., "phrase":...})`, 주소는 `naver/published.json`(대표가 발행 글 주소를 알려 주면 채움). 예약된 3~7편용 문구는 https://zaoseon.com/naver/links.html
- 손없는날 글은 대표가 직접 1편 링크 + "내년 내 운세는 어떨까요? 미리 준비하는 2027년 띠별 운세" 넣음
- 네이버 클립: 릴스 영상을 네이버 클립으로도 올린다(대표 업로드). 주간 원고 페이지에 클립용 영상·제목·태그 칸 추가 예정
- 발행량: 초반에 더 많이. 네이버 10/19 주부터 매일(주 7편)

### 2027 신년 감정서 10월 얼리버드 (9/30 대표 확정, A안)
- 가격: STANDARD 19,000→14,900 / DELUXE 39,000→29,000 / PREMIUM 59,000→45,000. 10/31까지 · 선착순 50명. 사이트 반영·크몽 등록·후기 쿠폰은 ③(ops/to-dev.md). **지인 연락은 하지 않는다(대표 결정)**
- 짧은 주소 zaoseon.com/ny → /report/#NY (utm_campaign=ny-earlybird)
- 예약: 10/2 18:30 인스타 캐러셀 5장(`2026-earlybird/`) + 스레드 공지, 10/16 18:30 스레드(보름 남음), 10/30 18:30 인스타·스레드(마감 하루 전)
- 판매 글 비율: 전체의 1/5 이하. 이후 제작 때 11월 정가 전환 안내 1개, 후기 모이면 후기 카드
- 여섯 운명학 표기: 동양 넷(사주·자미두수·당사주·하락이수) + 서양 둘(점성술·수비학). 주역은 따로 "정월에게 묻다"(육효)

### 스레드 무료 한 줄 사주 규칙 바뀜 (9/30 대표 제안)
- 스레드 회차: "스하리(팔로우·하트·리포스트) 해 주신 분 순서대로 답해요. 늦어지더라도 오늘 밤 10시(토 밤 회차는 자정)까지 남겨 주신 분께는 꼭 답글" — 선착순 10분 제한 없음, 마감 시각까지 들어온 댓글은 모두 답함
- 인스타 회차(10/17·10/24 밤)는 카드 문구와 맞춰 "팔로워 먼저, 선착순 10분" 유지
- 댓글 알림 8개 설명도 이 규칙으로 바꿈

### 스레드 개편 1차 (9/30, 스레드 경쟁 분석 반영)
- 점심 12:30 새 글 3개: 10/2 "GPT로 사주 보면 틀리는 3가지", 10/6 무료 풀이 자랑 + "댓글 달면 링크"(대표가 답글에 zaoseon.com/th, 10/6 12:40 캘린더 알림에 답글 문구 5개·자주 묻는 질문 답), 10/8 사주 궁합 vs 별자리 궁합
- 무료 한 줄 사주 8회 모두 마감 시각 추가(점심 회차 "오늘 밤 10시까지", 토 밤 회차 "오늘 자정까지")
- "댓글 달면 링크" 글은 대표 답글 부담이 있으니 주 1회 이하로

### 프로필 링크 (9/30)
- 짧은 주소: 인스타 zaoseon.com/ig, 스레드 zaoseon.com/th, 네이버 zaoseon.com/nb → 무료 풀이(#free), utm_source 붙음 (zaoseon-site public/_redirects)

### 주간 흐름 (9/30 대표 결정, 10/5 월요일부터)
- 매주 월 10:00 캘린더 반복 알림 → 대표가 "자오선 ① 시작" + 네이버 통계 캡처 3장(방문 조회수, 검색 유입어, 글별 조회수 순위)
- ①은 그날: ops 받은 일 처리 → 지난주 효과 분석(상황판 db `reports`) → 사이트 초안 모두 검토·매일 1편 공개 예약 → **네이버 원고 1주분(평일 5편, 3주 뒤부터 주 7편)을 월 20:00 전까지 /naver/에 올림** → SNS 제작·예약(인스타 스토리 매일 1개 추가)
- 매주 월 20:00 캘린더 반복 알림 → 대표가 /naver/ 목록을 한 번에 예약 → "예약 완료" → ①이 make_page.done 처리, 상황판 status
- 네이버 글은 사이트 글을 네이버용으로 다시 쓰거나(문장·구성 다르게), 띠별 캐러셀·세 지도 교차 카드를 글로 늘려 만든다. 한 주제 = 사이트 1 + 네이버 1 + 인스타 카드 1 + 스레드 점심 1
- **대표 이미지(9/30):** 붙여 넣은 이미지는 바깥 주소라 네이버에서 대표로 못 고른다. 그래서 첫 이미지는 본문 복사에서 빼고, 페이지의 "대표 이미지 저장"(zaoseon-site public/naver/img/, 같은 주소라 바로 내려받기) → 대표가 본문 맨 위에 사진으로 올린다. make_page.add가 자동 처리. 이미 예약한 3~7편은 https://zaoseon.com/naver/daepyo.html 에서 받아 예약 글을 고침
- 원고 페이지: 태그 10개까지, CTA 배너에 링크를 미리 걸어 둠(붙여 넣기 때 링크가 같이 가는지 대표 확인 대기), "다음 원고" 버튼

### 네이버 원고 전달 방식 (9/30 바뀜)
- **구글 문서는 이미지가 네이버로 복사되지 않는다(9/30 대표 확인).** 그래서 원고는 사이트의 숨긴 페이지 **https://zaoseon.com/naver/** 로 전달한다(noindex, robots Disallow). 글마다 `public/naver/<id>.html`: 예약 일시, 제목·태그·CTA 링크 복사 버튼, "본문 전체 복사(이미지 포함)" 버튼, 본문. 이미지는 raw.githubusercontent.com 공개 주소(네이버가 붙여 넣을 때 가져감). 목록 `public/naver/index.html`은 발행일 순
- 새 글을 만들면 페이지와 목록을 같이 갱신해 zaoseon-site에 푸시한다. **구글 문서는 만들지 않는다.** 드라이브 "자오선 네이버 블로그 원고" 폴더는 9/30 휴지통으로 옮김(대표 요청)
- **페이지는 `naver/make_page.py`로 만든다(9/30).** 순서: 제목 → 본문 전체 복사(+본문) → CTA 배너 링크 → 태그 → 예약 발행일("21시 00분"처럼 24시). 본문은 문장마다 한 줄, 문단 사이 빈 줄, 소제목 앞 빈 줄. 대표가 "예약 완료"라고 하면 `make_page.done(id)`로 목록·파일에서 빼고 상황판 db `blog`의 status를 scheduled로 바꾼다
- 원고를 올릴 때마다 알림을 만들지 않는다(9/30 대표: 알림이 너무 많아짐). 알림은 매주 월요일 두 개뿐(아래 주간 흐름)
- **네이버 예약 목록 보는 곳:** PC 글쓰기 화면 오른쪽 위 "예약 발행 N건" (모바일 앱은 PC 버전 보기 → 글쓰기)
- 태그는 **하나씩 복사하는 버튼**(쉼표 없이, 누르면 초록색)으로 만든다(9/30 대표: 쉼표까지 복사되면 네이버 태그가 안 먹음). CTA는 배너 이미지만(글자 링크 없음), 배너 파일 `naver_cta2_1초무료풀이.jpg`
- /naver/ 는 zaoseon@gmail.com 로그인으로 잠그는 중(③ 작업, ops/to-dev.md)
- 이미지가 네이버에서 안 붙으면: 본문 안 이미지마다 "사진 N" 자리 표시로 바꾸고 파일을 따로 주는 방식으로 되돌린다

### (이전) 구글 문서 방식 (9/29)
- **구글 드라이브 폴더 "자오선 네이버 블로그 원고"** (id 1jmB6y3EFQ_mxEFuxhbZZIozgHpvvwVud, brainbridge.com@gmail.com 드라이브)에 글마다 구글 문서 1개
- 문서 이름: "[2026-10-07 수 21:00 예약] 4편 제목" (날짜를 0 채워 써야 이름순 = 발행순). 맨 위에 예약 일시·제목·태그·CTA 링크, 그 아래 구분선부터 이미지가 배치된 본문. 대표는 본문을 통째로 복사해 붙이고, 태그만 따로 붙이고, 적힌 시간으로 예약 발행
- 만드는 법: Drive create_file(contentMimeType text/html, parentId 폴더). 이미지는 sns-images 공개 주소(raw.githubusercontent.com/.../naver/img/파일명 URL 인코딩)를 `<img width=600>`으로 넣으면 문서에 들어감(9/29 확인)
- 대표는 **격주 월요일 20:00**(캘린더 반복 알림, 첫 회 10/12) 폴더의 미예약 글을 한 번에 예약한다. 네이버 예약 발행은 최대 100개(사용자 보고). 그래서 ①은 2주 제작 때 **다음 격주 월요일 전까지** 2주분 네이버 문서를 폴더에 넣는다. 첫 예약은 9/30(수) 20:00 알림(3~7편 + 10월 손없는날)
- 3~7편 완료 (3편 이미지는 9/29 새로 만듦: naver_g01~g04)

### 검색 키워드 자동화 (9/29 요청 → ③ 구현)
- 명세 zaoseon-site `tools/seo/SPEC.md`. 매일 키워드 30개 `data/keywords/`, 초안 `blog/_drafts/`
- ①의 일: 초안 검토·사실 확인 → 날짜 정해 `blog/`로 옮김, 네이버용 키트 제작. 공개는 검토 후에만
- CTA: 사이트는 `blog/_cta.html`(utm_campaign=slug), 네이버는 `naver/img/naver_cta2_1초무료풀이.jpg` + 링크 https://zaoseon.com/?utm_source=naver&utm_medium=cta#free

### 사이트 블로그 초안 검토 (매일 06:00 초안 생성)
- 초안: zaoseon-site `blog/_drafts/YYYY-MM-DD-slug.md` (date 2099-01-01, 맨 위 주석에 "확인할 사실"). 키워드 표 `data/keywords/날짜.md`
- ①의 일: 확인할 사실을 웹 검색·engine으로 확인 → 고침 → 주석 두 개 지움 → date를 공개일로 → `blog/YYYY-MM-DD-slug.md`로 옮김(_drafts에서 삭제) → 썸네일 1200x630(가운데 배치, 한자 배경) `public/img/blog/slug.jpg` → `BLOG_ALL=1 python3 tools/build_blog.py`로 확인 후 public/blog 변경은 되돌림 → 커밋 → 상황판 db `blog`에 `site-slug` 추가
- 9/29: internet-saju → 10/1 공개. 고친 것: 주민등록 생일 음력 가능성, 절입 시각 1~2분 차이 안내, 무료 풀이 설명(밤 11시~자정 체크 칸)
- 공개일: 기존 짝수일 글 사이의 홀수일부터 채운다(10/1, 10/3, …)
- 키워드 표 2위 "10월손없는날"(검색 1.1만, 단가 높음)은 10월 초가 지나면 가치가 사라진다. 이런 시기 키워드는 초안을 기다리지 말고 바로 쓴다

### 댓글 알림 규칙 (9/29 대표 요청)
- 구글 캘린더 알림은 **무료 사주 글에만** 만든다. 일반 게시물마다 알림을 만들지 않는다
- 게시 10분 뒤 시작, 30분 길이, 팝업 알림(0분). 제목 "[자오선] 무료 한 줄 사주 N번째 댓글 답하기 (플랫폼)", 색 5(노랑), 설명에 답글 생성기·스레드 주소
- 매일 09:00·22:00 "댓글 답글" 반복 알림은 9/29 삭제 (대표가 인스타·스레드 앱 알림을 켜 둠)
- 댓글 대응 원칙은 그대로: 생년월일 → 답글 생성기, "죽고 싶다" 같은 말 → 풀이하지 말고 109 안내, 광고·욕설 → 숨기기
- 만든 것: 10/4·10/11 21:10(w40 참여 글), 10/12·14·19·21 12:40, 10/17·24 21:10. 2주 제작 때마다 새 무료 사주 글의 알림을 함께 만든다

### 사이트 블로그 진행 (9/29)
- 1차 8편 예약 완료: 9/30 도화살, 10/2 일간별 성격, 10/4 역마살, 10/6 2027 월별 흐름, 10/8 대운, 10/10 화개살, 10/12 오행, 10/14 11월 손없는날
- 원칙(대표): 검색이 많고 혹할 주제 + 알맹이(표, 계산 예시, 자주 묻는 질문). 본문 큰 이미지 금지. 목록용 가로 썸네일(1200x630, 가운데 배치)만 쓴다
- 문장마다 줄을 바꾼다(마크다운 줄 끝 공백 두 칸). 작업 도구: 원고를 blog/에 넣고 `BLOG_ALL=1 python3 tools/build_blog.py`로 확인한 뒤 public/blog 변경은 되돌리고 원고·썸네일만 커밋
- 다음 후보: 홍염살, 원진살, 삼재 풀이법, 일주 60개(③의 /ilju/와 연결), 2027 띠별 궁합, 12월 손없는날·동지, 신살 총정리, 용신 뜻
- 절기 날짜: engine 절기 계산 오류는 ③이 9/29 수정함(천문연과 1분 안팎). 이제 zaoseon-site `engine/`의 값을 그대로 써도 된다

## 5. 콘텐츠 원칙 (대표가 직접 정한 것)

> 조회수·수익화 전략과 네이버 일정은 `STRATEGY.md`(9/29 수립)를 먼저 읽는다.


- **주제 비율:** 성격·관계·연애 절반 이상, 일·돈 일부, 운명학 소개·절기. (처음에 재물운만 다뤄서 대표가 지적함)
- **전문용어는 반드시 풀어서.** "을사", "병오"만 쓰면 안 된다. 날 이름 = 앞 글자(하늘 기운) + 뒷 글자(땅 기운·띠 동물)를 설명한다. (대표가 지적함)
- **인스타 캡션을 따로 만든다.** 스레드 글 복사가 아니라 저장·공유 유도 문장 + 해시태그(기본 4개 #사주 #운세 #사주풀이 #자오선 + 주제별 3~4개)
- 고객 대면 글에 "엔진" 금지. 대시 대신 하이픈(-). 자연스러운 현대 말투.
- **첫 줄 = 후킹 문장 (25자 안팎).** "나/당신" 이야기로 공감이나 궁금증을 만든다. 운명학 용어는 둘째 줄부터. 예: "싫다는 말을 못 해서 늘 손해 보는 사람" → 둘째 줄 "태어난 날 이름의 첫 글자가 을(乙)인 사람의 이야기예요." (9/29 대표 지적: 정보 글 위주라 반응 없음)
- **스레드 주제 태그 1개 필수.** 스레드 본문 맨 끝에 `#사주` 한 개(첫 # 태그가 주제 태그가 됨). 연애 글 `#연애`, 돈 `#재물운`, 주간 `#운세`, 수비학·자미두수·당사주·점성술·주역·직장인 등 주제에 맞게. 인스타는 기존 해시태그 방식 유지
- **스레드는 하루 1개 정도를 이미지 없는 짧은 질문 글로.** 번호 고르기형이 반응이 좋다. 운명학 소개 글은 팔로워가 생긴 뒤로 미룬다(인스타는 저장용 카드로 유지 가능)
- 정월은 1인칭 마음 코치 캐릭터("저는 사주 하나만 보지 않아요"). **AI로 생성한 가상 캐릭터임을 숨기지 않는다.** 정월 얼굴 이미지에는 "가상인물 · AI로 생성한 캐릭터" 표시. 프로필 소개에 AI 활용 고지.
- 건강 판단, 공포 조장, 단정적 예언 금지. "재미로, 나를 돌아보는 계기로" 문구 유지.
- 참여 글("생년월일 댓글로")은 팔로워 수와 관계없이 주 1회. 내 글의 댓글에 답하는 것은 스팸 판정 대상이 아니다. 판매 문장은 게시물 5개 중 1개 이하(크몽 승인 후).

### 이미 쓴 주제 (반복 피하기)

주간 기운 2회, 헤어진 뒤 연락 방식 질문, 먼저 식는 편 질문, 직장에서 안 맞는 사람, 열 가지 일간(갑~계) 성격·사랑·일·돈 시리즈 + 모음, 연락 스타일 질문, 돈 안 모이는 공통점, 수비학 생일 숫자, 흔들린 해 질문, 태어난 계절과 일하는 방식, 자미두수 소개(재백궁), 기억에 남는 사주 한마디, 여섯 운명학을 함께 보는 이유, 사주와 점성술 차이, 한로·술월, 좋은 사람은 왜 늦게 오나(대운), 하락이수 소개, 당사주 소개, 내 날 기운 찾는 법, 참여 글.

### 다음에 쓸 만한 주제

열두 띠(뒷 글자) 시리즈, 궁합 기초(다섯 기운 서로 키움·부딪힘), 상강(10/23) 절기 글, 점성술 태양 별자리 시기(전갈자리 10/23~), 연애 질문형, 직장 인간관계, 수비학 개인년(2026년 숫자), 정월 캐릭터 소개 글.

## 6. 댓글 운영

- Metricool 커넥터로는 댓글을 읽거나 쓸 수 없다. 대표가 직접 한다.
- 도구: 정월 답글 생성기 https://claude.ai/artifact/S9gLYipozvZLdcqSGBod8j
  (한 개씩 / 여러 개 한 번에 / 자주 쓰는 답글 탭. 일주 계산식 `(jdn+49)%60`)
- 자살·자해 암시 댓글은 풀이하지 않고 자살예방상담전화 109 안내
- **남의 글에 다는 댓글은 하루 5개 이하, 문장을 매번 다르게, 시간 간격을 둔다.** 답글 생성기 결과를 그대로 여러 번 붙이면 스팸으로 삭제된다(9/28 실제로 5~6개 삭제됨). 새 계정일수록 조심

## 7. 겪은 문제와 해결 (다시 헤매지 않기)

- **Claude 작업 공간은 초기화된다.** 실제로 스크립트가 지워졌다. 도구는 반드시 이 저장소에 둔다.
- **Metricool 무료 요금제는 Google Drive 연결 불가.** 그래서 GitHub 공개 저장소를 이미지 호스팅으로 씀.
- 드라이브 커넥터로 이미지 업로드는 파일이 커서 비현실적.
- Metricool 연결 첫 화면에는 스레드가 없다. 프로필 → Connections에서 연결.
- 스레드 이어쓰기(descendants), 인스타 9장 슬라이드 모두 예약으로 정상 등록됨.
- GitHub 약관상 무료 개인 계정은 1인 1개 → 새 계정 대신 조직(zaoseon) 사용.
- 스레드 주제 태그는 Metricool에 전용 칸이 없다 → 본문 끝 `#태그`로 넣으면 스레드가 주제 태그로 바꾼다(9/29 확인).
- 게시물 수정은 updateScheduledPost에 전체 필드(media, providers, threadsData/instagramData, descendants)를 다시 보내야 한다. 수정하면 id가 바뀌고 uuid는 유지된다.
- **Metricool 서머타임 문제:** 계정 기준 시간대가 Europe/Madrid라서, 스페인 서머타임이 바뀌는 날(10월 마지막 일요일, 3월 마지막 일요일) KST 아침 예약이 1시간 어긋난다(2026-10-25 08:00이 07:00으로 저장됨, 09:00은 10:00). 그날은 10:00 이후로 예약하고 결과 시각을 꼭 확인한다.
- 대표는 수작업 운반(복사·붙여넣기·캡처)을 싫어한다. 도구로 직접 처리하고, 부득이하면 복사 버튼 달린 페이지로 준다.

## 8. 앞으로

- 자오선 사이트(zaoseon-site): 무료 결과 → 감정서 소개 → 주문(구글 폼) → 무통장입금 → 검수 후 이메일 발송. ㈜애비뉴 명의. Cloudflare Pages 게시 후 SNS 프로필 링크를 사이트로. SNS 2주 제작 때 사이트 블로그 글 1~2편 함께 발행 예정

- 브레인브릿지 SNS도 같은 구조로 복제 예정 (자오선 운영이 안정된 뒤, 10월 중순 이후).
  Metricool은 무료 요금제 브랜드 1개 → 별도 계정 또는 유료. GitHub도 별도 조직·저장소 권장.
  발달 특성 가족을 다루므로 콘텐츠 원칙을 따로 세운다.
- 규모가 커지면 Claude API + GitHub Actions + Metricool 유료 API로 완전 자동화 검토.

## 9. 네이버 블로그 (https://blog.naver.com/zaoseon, 반자동)
- 네이버는 자동 발행 불가 → Claude가 키트(제목·태그·본문 서식 복사 버튼)와 이미지를 만들고 대표가 붙여 넣어 발행
- 키트: https://claude.ai/artifact/2tDGQEP9WYMFLp5Tbfdsax
- 발행·예약 완료: 1편 2027 띠별 운세 총정리, 2편 2027 삼재띠(날삼재). 3편 띠별 궁합표는 키트에 준비됨(주말 밤 9시 예약 권장)
- 블로그 설정 완료: 주제 "취미", 카테고리 7개(2027 신년운세, 띠별 운세, 주간 기운, 절기 이야기, 태어난 날(일주) 이야기, 운명학 입문, 자오선 소식), 상단 메뉴 4개, 프롤로그 이미지 강조, 타이틀 3000×240, 모바일 커버
- **글 형식:** 제목 앞 검색어 / 첫 문장에 답 / 결론 먼저 / 📌 순서 / 소제목마다 검색어(22px 굵게) / 짧은 문단 / 이모지 약간 / FAQ / 댓글 유도("띠를 남겨 주시면 한 줄 답") / 외부 링크는 끝에 1개(zaoseon.com)
- **대표가 원하는 것:** 사람들이 관심 갖고 저장·공유할 주제와 정보(좋은 달·아낄 달, 행운의 색·숫자·방향, 표, 순위형, 궁합). 부실한 글·밋밋한 이미지는 "시큰둥"으로 거절됨
- **이미지 크기(두 번 지적):** 본문 이미지는 폭 640, 높이 200~280의 낮은 가로형. 정사각형은 대표 이미지 1장만. 1080 폭은 본문에서 과하게 커 보임
- 압축 파일 안 이름은 영문. 정월 얼굴에 그림자 금지, AI 표시는 우하단 연회색
- 같은 글을 네이버와 사이트에 그대로 올리지 않는다 (주제는 같게, 문장·구성은 다르게)
- 다음 주제 후보: 2027년 돈 들어오는 띠 TOP 3, 태어난 날로 보는 연애 스타일 10가지, 2027년 연애운 좋은 띠, 2027년 ○○띠 운세 12편(주 2편), 상강(10/23), 동지, 2027 입춘, 2027 손없는날(1월)

## 10. 할 일 (이 세션)
1. **10/12~10/25 SNS 제작·예약** (다음 차례). 전략: 매일 아침 2027 띠별 운세 시리즈(띠 하나씩, 12일, 첫 줄 후킹, "전체 풀이는 프로필 링크"), 밤은 이미지 없는 선택형 질문, 참여 글 주 1회("생년월일 남기면 한 줄" + "zaoseon.com에서 1분 만에 직접 확인"), 인스타는 띠별 캐러셀 5~6장
2. 네이버 3편 발행 확인 → 4편부터 주 1~2편 키트
3. 사이트 블로그 글: 2주치 8편 작성. **장치 완성(9/29, ③)** - 사용법:
   - 저장소 zaoseon/zaoseon-site의 `blog/`에 `YYYY-MM-DD-slug.md`로 저장해 push (형식 `blog/_예시.md`: title, date, slug, description, category, image)
   - date(한국 시간)가 되면 그날 00:05에 GitHub Actions가 자동 공개. 지난 날짜면 push 직후 공개. 주소 https://zaoseon.com/blog/slug/
   - 이미지는 `public/img/blog/`에 가로형으로. 본문 이미지는 높이 440px로 제한됨. 금지어(엔진·리포트·6체계·—)가 있으면 발행이 멈춤
   - 봇이 main에 커밋하므로 push 전에 `git pull --rebase`
   - 미리보기: `BLOG_ALL=1 python3 tools/build_blog.py` (결과는 커밋하지 말 것)
4. **새 상품 홍보: 연애·궁합 감정서 (9/29 판매 시작, ③)** - https://zaoseon.com/report/#LV
   - 나의 연애 방식 · 끌리는 사람과 오래 가는 사람 · 2027년 인연이 오는 달 / DELUXE부터 한 사람과의 궁합, PREMIUM은 두 사람의 2027년 달력
   - 19,000 / 39,000 / 59,000원. 샘플 5쪽은 감정서 페이지에 있음
5. **새 상품 홍보: 정월에게 묻다 (9/29 판매 시작, ③)** - https://zaoseon.com/ask/
   - 질문을 품고 동전 여섯 번 → 괘가 서는 연출 → 괘 이름과 뜻은 무료로 보임 → 풀이 감정서는 유료 (한 질문 15,000원 / 세 질문 35,000원)
   - 받는 질문: 연애·재물·직장·시험·계약 (건강·소송·투자 종목·재회 제외). 생년월일 불필요
   - 홍보 포인트: "무료로 괘를 세워 볼 수 있다", 던지는 연출, 샘플 5쪽은 /ask/ 에 있음
4. SNS 프로필 링크를 zaoseon.com으로 바꿨는지 대표에게 확인

## 11. 다른 세션에 넘길 일
- ② 고객 응대: 참여 글 댓글이 달리면 답글 (정월 답글 생성기 사용)

### 10/1 밤 캐러셀 정식화 + 네이버 8~12편
- `pipeline/carousel.py` (7장, CARD_STYLE_GUIDE 규칙) + `content/carousel_sets.py` (SETS 7개 = 10/2·3·4·6·7·8·9 아침, SPARE 갑·을). 이미지 `2026-w40car/MMDD_1~7.jpg`. 10/5(월)은 주간 기운 9장, 10/10은 열 가지 요약이라 캐러셀 없음
- 인스타 아침 7건을 7장 캐러셀로 교체(updateScheduledPost, isAiGenerated=true, 캡션에 "넘기면서 확인해 보세요 →" 추가). 스레드 아침은 그대로(1장)
- 편집기 프리셋 이미지는 샌드박스 글꼴 때문에 못 썼다. 편집기 문구(병·정·무·경)는 그대로 세트에 옮김. 무 표지 조사 "무(戊)라면"으로 고침
- 네이버 8~12편: `naver/build_naver_08_12.py`, 이미지 `naver/img/`(밝은 톤, `pipeline/naver2.py`). 10/8 토끼띠, 10/9 원숭이띠, 10/11 연애운 TOP5, 10/13 자오선 소개, 10/15 상강·손없는날(21:00). 대표 예약 대기
- 남은 일: 10/12~ 아침 캐러셀 확장 여부, 밝은 배경 누끼 시험(가이드 8번), 대시보드 blog db에 n08~n12 추가

### 10/1 밤 후속 (네이버 원고 구조·정월 이미지 규칙)
- **정월 v5는 수정본(v5_halfup_v2, 목선 올림)만 쓴다.** 원본 v5_halfup은 가슴골이 보여 금지. carousel.py·naver2.py가 원본 이름을 불러도 자동으로 수정본으로 바꾼다
- 네이버 원고 페이지 순서(10/1 대표 요청): 제목 → **대표 이미지 다운로드** → 본문 전체 복사 → 함께 볼 글 → CTA 링크 → 태그 → 예약 발행일. 대표가 본문 복사 후 다시 스크롤해 올라가는 번거로움을 없앤 것
- 네이버 8~12편은 대표가 10/1 밤 예약 완료(목록에서 제외). 13~15편은 **여섯 지도 교차 구조**로 추가(`naver/build_naver_13_15.py`): n13 10/10 같은 생년월일을 여섯 지도로(가상 예시, 엔진 계산값), n14 10/12 2027을 여섯 지도로(토성·해왕성 양자리, 목성 사자→7/27 처녀, 수비학 11→2, 정년 사화), n15 10/14 정월에게 묻다=육효 소개(시연용 괘는 실제 답이 아님을 명시)
- **앞으로 네이버 글은 사주만 쓰지 않는다.** 여섯 지도(사주·자미두수·당사주·하락이수·점성술·수비학) 중 그 주제에 계산 가능한 지도를 겹쳐 보여 주고 "겹침/갈림/선택"을 나눈다. 계산 못 하는 지도는 빼고 이유를 쓴다(당사주·하락이수는 개인 생년월일이 있어야 함)
- 발행 빈도: 지금은 하루 1편, 대표가 초기에 하루 2편도 가능하다고 봄(다른 블로그 사례). 판단은 평일 예약 부담과 원고 품질을 보고 한다
- AI 문구 표준: "만세력과 점성술 차트 등의 데이터를 분석하고 수치를 정리하는 데 AI를 활용하고, 코치가 직접 검수해요. 정월은 AI로 생성한 가상 캐릭터예요."
- 정월에게 묻다 = 주역에 오행을 더한 육효. 얼리버드 기간이 함께 쓰이면 가격을 네이버 글에 써도 됨

### 10/1 밤 결정: 네이버 하루 2편 (내일 10/2부터)
- 슬롯: **12:00(새로 추가) + 21:00(기존)**. 21:00은 10/3~10/15가 이미 채워졌고 10/2 저녁만 비어 있었다
- 12:00 슬롯 글은 SNS 밤 테스트의 세 지도 교차 데이터(content/*.json)를 글로 늘린 "정월의 세 지도" 시리즈(`naver/build_naver_16_22.py`, 이미지 `naver_zNN_a/b/c.jpg`, 밝은 톤). 여섯 지도 중 생일만으로 확인되는 세 지도(사주 일간·별자리·수비학)를 겹치고, 나머지 셋은 감정서에서 본다고 글에 밝힌다
- 만든 것: n16 10/2 12:00 눈물 많은 사람, n17 10/2 21:00 헤어진 뒤 연락, n18 10/3 12:00 돈 모이는 사람, n19 10/4 12:00 먼저 사과, n20 10/5 12:00 화나면 침묵, n21 10/6 12:00 혼자 여행(역마 찾는 법), n22 10/7 12:00 첫눈에 반함(도화 찾는 법)
- 남은 12:00 자리: 10/8~10/15 8편. 후보(content/*.json): 서운한 걸 참다 터지는 사람, 좋아해도 티 안 나는 사람, 말로 사람 움직이는 사람, 압박에 강한 사람, 혼자 일할 때 잘하는 사람, 빨리 달아오르고 식는 사람, 앞에 서면 빛나는 사람, 약속 취소에 속으로 웃는 사람(화개)

### 10/1 밤 날짜 변경 (대표 지시)
- n13→10/2 12:00, n14→10/2 21:00, n15→10/3 12:00 (교차 분석 3편을 먼저 발행). 밀린 세 지도 시리즈: n16 10/4, n17 10/5, n18 10/6, n19 10/7, n20 10/8, n21 10/9, n22 10/10 (모두 12:00)
- 비어 있는 자리: 12:00은 10/11~10/15, 21:00은 10/10·10/12·10/14

### 10/1 밤 실제 네이버 예약 현황(대표 캡처 14건) - 대시보드·기록은 이 날짜가 기준
- 예약 완료: n02 10/1 21:00 · n13 10/2 12:00 · n14 10/2 21:00 · n15 10/3 12:00 · n03 10/3 21:00 · n04 10/7 21:00 · n08 10/8 21:00 · n09 10/9 21:00 · n05 10/10 21:00 · n10 10/11 21:00 · n11 10/13 21:00 · n06 10/14 21:00 · n12 10/15 21:00 · n07 10/17 21:00
- n04~n07은 "압축 일정(10/4~10/7)"이 아니라 **예전 날짜로 예약돼 있다**(압축은 계획만 있었고 대표가 옮기지 않음). 앞으로 이 날짜를 기준으로 빈 자리를 채운다
- 아직 예약 전(원고 페이지에 있음): n16 10/4 12:00 · n23 10/4 21:00 · n17 10/5 12:00 · n24 10/5 21:00 · n18 10/6 12:00 · n25 10/6 21:00 · n19 10/7 12:00 · n20 10/8 12:00 · n21 10/9 12:00 · n22 10/10 12:00
- 빈 자리: 12:00은 10/11~10/15·10/17, 21:00은 10/12·10/16

### 10/1 밤: 원고 페이지 변경 3가지 (대표 요청)
- **카테고리 칸** 추가(CTA 링크 다음, 태그 앞). 대표 블로그 카테고리 7개: 2027 신년운세 / 띠별 운세 / 주간 기운 / 절기 이야기 / 태어난 날(일주) 이야기 / 운명학 입문 / 자오선 소식. 글 번호별 지정은 `make_page.py`의 CATS. **새 글을 만들면 CATS에 추가하거나 add(..., category=)로 지정**
- **함께 볼 글 유도 문구는 굵게**(`<b>👇 ...</b>`), **CTA 배너는 항상 본문 맨 마지막**(유도 문구 → 배너 순). 대표가 유도 문구 아래에 글 주소(링크 카드)를 붙인 뒤 배너가 바로 이어진다
- 순서: 제목 → 대표 이미지 → 본문 → 함께 볼 글 → CTA 링크 → 카테고리 → 태그 → 예약 일시
- 이미 예약된 14건은 카테고리가 전부 기본값(2027 신년운세)으로 올라가 있다. 발행된 뒤 글 관리에서 카테고리별로 모아 이동(CATS 표 기준)

### 10/1 밤: 네이버 n16~n25 예약 완료, n26~n33으로 10/11~10/17 빈 자리 채움
- 예약 완료: n16~n25(10/4~10/10). 이제 실제 예약된 글은 n02~n25(총 24건). 대표 블로그 카테고리는 CATS(make_page.py)로 지정
- 새 원고(예약 전, 모두 "태어난 날(일주) 이야기"): n26 10/11 12:00 티 안 나는 사람 · n27 10/12 12:00 말로 움직이는 사람 · n28 10/12 21:00 잘 맞는 사이(궁합) · n29 10/13 12:00 혼자 일할 때 · n30 10/14 12:00 빨리 달아오르고 식는 · n31 10/15 12:00 일단 하자 vs 한 번 더 · n32 10/16 21:00 앞에 서면 빛나는 · n33 10/17 12:00 약속 취소에 웃는(화개 찾는 법)
- 남은 빈 자리: 10/18 이후 전부. SNS 밤 테스트 주제 중 남은 것: 사주와 별자리가 다른 말을 할 때, 연인에게 듣고 싶은 말, 벌써 새해 계획 세우는 사람. 이후는 띠별 운세 8개(쥐·호랑이·용·뱀·말·닭·개·돼지), 절기(입동 11/7), 주간 기운 글이 필요

### 10/1 밤: 캐러셀을 편집기 자체로 다시 그림 (대표 지적: 샘플과 배지 크기·위치가 다름)
- 원인: 제가 가이드 문장만 보고 PIL로 따로 그려서 배지 크기·위치, 핸들 점(편집기는 반지름 18), 페이지 배지(편집기 기본 꺼짐) 등이 샘플과 달랐다
- 지금: `pipeline/carousel_editor.py`가 대표 편집기 HTML을 헤드리스 크롬으로 열어 **편집기의 그리기 코드 그대로** 렌더한다(글꼴 sans-serif만 Pretendard로 치환, 한자는 시스템 고딕). 바꾼 값은 겹침 방지뿐: 표지 부제를 제목 위로, 본문·질문 위치를 줄 수에 맞춰 내림, CTA 질문은 얼굴 아래로, 표지에만 AI 문구 2줄(우하단 회색), 핸들 zaoseon.com, 페이지 번호 배지 끔
- 출력 폴더 `2026-w40car2/`(캐시 때문에 새 폴더). 옛 `2026-w40car/`·`pipeline/carousel.py`(PIL 버전)는 쓰지 않는다
- 대표 샘플 PNG 원본이 없어 샘플과 1:1 비교는 못 했다. 편집기 기본값 기준. 어긋나면 샘플 한 장을 받아 수치를 맞춘다
- 릴스(reel3.py)는 아직 PIL 버전. 10/1 시안·가이드 기준으로 만들었고 편집기 기준이 아니다

### 10/1 밤 (2차): 대표 샘플(병·정 세트 PNG)을 받아 픽셀로 재서 캐러셀 재현
- 기준은 **정(丁) 샘플 7장**(최신). 편집기 렌더에 샘플에서 잰 값을 그대로 넣음: 배지 55, 본문 제목 100·표지 제목 113·부제 66, 본문 54.5, 핸들 38+점 18(y 1278), 표지 얼굴 배율 1.2/오프셋(230,800), 조언 슬라이드 얼굴 0.8/(0,-205)+패널 y625 h620, 본문·CTA 우주 배경 밴드(216~1132, 167~1160)와 패널 흐림·어둡기, 오행 차트 막대 140·간격 41, CTA 버튼/배지/힌트 크기. 글꼴은 샘플과 같은 **Noto Sans CJK KR**
- 검증: 정 샘플과 렌더 비교(`python3 pipeline/carousel_editor.py --compare`) 슬라이드별 평균 차이 2~9(글자 가장자리 수준), 위치 오차 1~3px
- 문구 규칙(샘플에서 확인): **의미 단위로 직접 줄바꿈**, 제목 2줄(줄당 약 11자), 본문 2~3줄(줄당 약 20자), CTA 질문 "주변에 *X* 같은\n사람이 있나요?", 버튼 "팔로우하고 같이 얘기 나눠요", 힌트 "프로필 링크에서 내 기운 1초만에 확인", 페이지 번호 배지 없음, 표지에만 AI 문구(우하단 2줄)
- 오행 차트 배경(음양 이미지)은 편집기에 없어 샘플 정-5에서 막대·글자를 지우고(인페인팅) 만든 판을 `pipeline/assets/chart_plate.png`로 보관. 원본 이미지 파일을 주시면 교체
- 출력 폴더 `2026-w40car3/`. 이전 `2026-w40car`, `2026-w40car2`, PIL 버전 `carousel.py`는 쓰지 않는다. 릴스(reel3.py)는 아직 이 기준으로 안 바꿨다

### 10/1 밤: 릴스를 캐러셀 샘플 배치로 재제작 (`pipeline/reel_editor.py`, 출력 `2026-w40car-reel2/`)
- 대표 지시: 릴스도 대표가 준 샘플 배치·레이아웃으로. 캐러셀 렌더(carousel_editor.py)와 같은 편집기·같은 값으로 9:16(1080x1920)에 얹음
- 장면(9.5초, 무음): 표지(훅) 2.4초 -> 성격 1.9 -> 연애 1.9 -> 돈 1.9 -> CTA 2.4, 페이드 0.25초. 세 지도 릴스는 성격/연애/돈 자리에 사주/별자리/수비학(값=제목, 설명=본문)
- 인스타 UI 안전 영역(위 230, 아래 340): 표지는 샘플 표지를 170px 아래로(얼굴은 화면 아래까지), 본문·CTA는 샘플 밴드를 세로 가운데(+285), 핸들은 표지 y1448(샘플과 같은 상대 위치)·그 외 y1528
- 샘플 밴드(우주 이미지) 위아래 빈 막대는 같은 이미지를 흐리고 어둡게(42%) 채움. 샘플엔 없던 보강이라 싫으면 post()의 backdrop 호출만 빼면 된다
- AI 문구는 정월 얼굴이 나오는 표지에만(우하단 2줄). 얼굴 v5는 v5_halfup_v2만
- 릴스 샘플은 받은 적 없다. 캐러셀 샘플 배치를 9:16으로 옮긴 것. 릴스 확정본이 따로 있으면 그걸 기준으로 다시 잰다
- 한 번에 10개를 렌더하면 300초 제한에 걸린다. 날짜를 2~3개씩 나눠서 돌린다
- 옛 `reel3.py`·`2026-w40car-reel/`은 쓰지 않는다

### 10/1 밤 (3차): 릴스를 캐러셀 샘플 규칙으로 다시 만듦
- 별도 릴스 샘플은 없고, **캐러셀 샘플(정 세트)의 규칙을 그대로** 쓴다는 대표 지시("릴스도 마찬가지"). 슬라이드(1080x1350)를 인스타 UI 안전 영역(위 230·아래 340)에 정확히 맞춰 1080x1920 캔버스에 놓는다 → 핸들·AI 문구·배지·글자 크기가 캐러셀과 같다
- 구성(10초, 무음): 표지 2.6초 → 성격 2.0 → 연애 2.0 → 돈 2.0 → CTA 2.6 (0.3초 페이드). 세 지도 릴스는 본문 3장이 사주(동양)·별자리(서양)·수비학(숫자)
- 코드 `python3 pipeline/carousel_editor.py --reels` → `2026-w40car3-reel/YYYY-MM-DD.mp4`. 옛 `reel3.py`, `2026-w40car-reel/`은 쓰지 않는다
- 예약: 10/2~10/11 12:00 인스타 릴스 10건 교체

### 10/1 밤 (4차): 확인 페이지 + 콘텐츠 섞기 방향
- 대표는 GitHub 화면 보기를 어려워함 → **확인할 결과물은 아티팩트 페이지로 보여 준다**: https://claude.ai/artifact/XRMDdAReycBzNuDDcVzDoQ (생성기 `pipeline/review_page.py`). 캐러셀 넘겨 보기·릴스 재생·항목별 피드백(👍/✏️/❌+메모)이 아티팩트 db `feedback/<id>`에 저장된다. 피드백 읽기: Artifact read_db (collection feedback). id: car-MMDD, reel-MMDD, mix, overall
- 대표 요청 정정(10/1 밤): "섞으라"는 **요일별 콘텐츠 형식이 아니라 캐러셀의 표지·CTA·본문 구성(레이아웃)을 세트마다 다르게 섞으라**는 뜻이었다. 아래 '섞기 제안(요일 표)'은 폐기. 샘플 병·정은 이미 구성이 달라(표지 순서·본문 배지 높이 y278/327~350·차트 배경 유무·조언 슬라이드 얼굴 유무) 변형 A/B로 쓸 수 있고, 병 샘플 측정값은 대화 기록에 있다(표지 배지 394x82@(90,117), 제목 98·피치118, 본문 배지 188x110 중심 y278, 본문 피치85, 핸들 y1251). 내일 새 샘플이 오면 `carousel_editor.py`에 표지/본문/CTA 변형 A/B/C와 세트별 배정표를 추가한다
- (폐기됨) 원래 요청 메모: 다음 날(10/2) 대표가 샘플을 더 만들어 올림 → 받는 즉시 `samples/`에 저장하고 알린다. 새 형식은 샘플 PNG를 픽셀로 재서 `carousel_editor.py`에 같은 방식으로 추가
- 섞기 제안(페이지에 게시): 월 주간기운 / 화 일간 캐러셀 / 수 세 지도 캐러셀 / 목 정보 카드 / 금 질문 카드·띠별 / 토 정월에게 묻다 / 일 감정서·후기 카드(판매 1/5 이하). 릴스도 일간·세 지도·설명형·한마디로 섞기
- 지금 예약은 아침 10/2~10/9가 전부 일간 캐러셀(7일 연속). 샘플이 오면 10/4 이후를 형식별로 재배치

### 10/1 밤 사고 기록: 예전 디자인 병 캐러셀이 발행됨 + 재게시
- 10/1 19:00에 병 캐러셀(Metricool id 385458022, https://www.instagram.com/p/Dd8ptUziq2I/)이 **샘플 이전의 예전 디자인(얼굴 위 글자, 핸들 zaoseon.jeongwol)** 그대로 발행됨. 원인: 이미 예약돼 있다고 보고 내용을 확인하지 않았음. 대표가 인스타 앱에서 삭제함(Metricool은 발행된 인스타 글 삭제 불가)
- 재게시: 병 샘플 7장(`2026-w40car3/byeong_1~7.jpg`, 샘플1~7 그대로)을 **10/2 19:00** 예약(Metricool id 385861938, isAiGenerated true). 캡션은 기존 그대로
- **규칙: 예약된 모든 이미지는 발행 전에 샘플 방식과 대조한다.** 대조 결과(10/2~10/5 인스타)
  - 새 방식: 08:00 일간 캐러셀 10/2·3·4, 12:00 릴스 10/2~10/5, 10/2 19:00 병 재게시
  - 샘플 이전 디자인(대표 판단 필요): 10/2 18:30 감정서 얼리버드 5장, 10/2·3·4·5 21:00 세 지도 한 장 카드, 10/3 18:00 카드 고르기 릴스, 10/5 08:00 주간 일진 9장

### 10/1 밤 (5차): n11 완료, 릴스 기준 7가지 + 음악
- **n11 문구 2곳은 대표가 이미 수정함. 미완료 목록에서 제거.**
- 릴스 기준 문서 `samples/reel_reference_2026-10-01/REEL_RULES.md`(스레드 @edit.lab_kr 7가지). 대표는 **음악 사용을 원함**
- 인스타 음악 라이브러리는 Metricool `audioConfiguration`이 이 계정에서 403(Business 계정 + 페이스북 페이지 연동 필요) → 사용 불가. 대안: `pipeline/reel_v2.py`가 **직접 작곡한 음악(96BPM, 저작권 문제 없음)**을 영상에 넣고, 컷을 박자에 맞춘 하드 컷 + 조언(반전) 장면 + 마지막 CTA 떡밥. 시안 `2026-w40car3-reel/v2/2026-10-02.mp4`. 대표 승인 전에는 예약 교체 안 함
- 병 릴스 예약(10/3 20:00 제안)은 대표 답 대기

### 10/1 밤 (6차): 릴스 v2(음악·박자 컷·반전 장면) 전체 교체
- 대표가 "릴스에는 음악을 쓰면 좋다"고 이미 말했는데 승인 질문을 반복해 짜증냄 → **이미 정한 사항은 다시 묻지 말고 진행**
- 10/2~10/11 12:00 인스타 릴스 10건을 v2로 교체(Metricool id: 10/2 385901762, 10/3 385901861, 10/4 385901962, 10/5 385902050, 10/6 385902150, 10/7 385902233, 10/8 385902348, 10/9 385902444, 10/10 385902518, 10/11 385902604). 13.1초, 96BPM 직접 작곡 음악(저작권 문제 없음), 컷은 박자에 맞춘 하드 컷, 뒤쪽에 조언(반전) 장면, 마지막에 다음 편 예고. 세 지도 릴스는 결론 장면("셋 중 두 개 이상 겹쳤다면") 추가
- 병 릴스 v2: 10/3 20:00 예약(id 385902697). 영상 `2026-w40car3-reel/v2/*.mp4`, 코드 `pipeline/reel_v2.py`
- 인스타 음악 라이브러리(Metricool audioConfiguration)는 이 계정에서 403이라 쓸 수 없음

### 10/2 점검: 콘텐츠 캘린더 · 감정서 신청 경로
- **콘텐츠 캘린더 = 콘텐츠 상황판의 '캘린더' 탭**(https://claude.ai/artifact/FRSBs2mojChdkoCMEDn9YY): 인스타·스레드는 Metricool을 읽어 예약 변경이 자동 반영, 네이버는 db `blog`(naver-02~33) 갱신 완료. 구글 캘린더 알림은 규칙대로 무료 사주 글에만 만든다(게시물별 일정 만들지 않음)
- **신청 경로(소스 기준 점검, 라이브 접속·결제는 자동 접속 차단 때문에 못 함)**: 인스타 프로필 링크 zaoseon.com/ig → 홈 '2027 신년 감정서 10월 얼리버드 보기' → /report(패키지·가격) → 주문하기 → /order(폼 → 정보 확인 단계 → 카드/무통장) → 이메일 발송. 가격 14,900/29,000/45,000, 10/31, 선착순 50이 인스타·네이버·사이트에서 일치하고 서버(`pay/_prices.js`의 priced)가 가격을 직접 계산
- 발견: ① 주문 폼 패키지 목록이 정가로 먼저 보이고 /api/seats 응답 뒤에 얼리버드 가격으로 바뀜(응답 실패 시 정가 그대로) ② 무통장 예금주가 대표 개인 이름(회사는 주식회사 애비뉴) ③ 프로필 링크 zaoseon.com/ig 는 무료 풀이로 가서 감정서까지 한 단계 더 필요(짧은 주소 /ny 는 얼리버드 신청 소개로 바로 감)
- 사이트는 robots로 자동 접속을 막아 web_fetch 불가. 실제 결제 시험은 대표가 직접(카드·무통장 각 1회, 주문 메일 수신 확인)

### 10/2 아침: 사이트 유료 상품 노출 개선(대표 요청 "유료상품 결제 경로·안내가 찾기 힘들다")
- 문제 확인(휴대폰 크기로 직접 촬영): 홈 첫 화면에 유료 안내가 메뉴의 작은 글자 "감정서"와 보조 버튼뿐, 상품 소개가 홈 4,706px 아래, 주문 폼 패키지가 정가로 먼저 보였다가 바뀜
- 고침(zaoseon-site, 커밋 후 push): ① 모든 페이지 최상단 **얼리버드 띠**("2027 신년 감정서 14,900원부터 · 10월 얼리버드 · 50명 한정 · 신청하기 →", 마감/자리 없음이면 자동 숨김) ② 메뉴 "감정서" → **"감정서 신청" 금색 버튼** ③ 홈 히어로 두 번째 버튼 "신년 감정서 14,900원부터" + 한 줄 안내 ④ 홈에서 무료 풀이 바로 아래 **상품 4종 바로가기**(신년/연애·궁합/재물·사업/정월에게 묻다) ⑤ 주문 폼은 얼리버드 기간이면 **처음부터 얼리버드 가격**으로 표시하고 /api/seats가 마감이라 답하면 정가로 복귀(서버 가격은 원래 서버가 계산)
- 코드: `tools/products_ui.py`(ANN_HTML, SHOP_HTML, BUY_URL, CSS), `build_home/pages/2027/ask.py`. 모든 링크에 utm_medium(topbar, nav, hero, home-shop)을 붙여 어느 입구에서 신청이 나오는지 센다
- 라이브 결제 시험·화면 확인은 자동 접속 차단 때문에 못 함 → 대표가 휴대폰으로 zaoseon.com 열어 확인

### 10/2 새벽: 사이트 변경 요약 (zaoseon-site, 대표 지시)
- 환불 규정 B안 확정: **제작은 결제(입금) 확인 후 24시간 이내에 시작**, 시작 전 취소 전액 환불, 시작 후 단순 변심·불만족 환불 어려움(전자상거래법 제17조 제2항, 별도 동의 칸 a3), 약속과 다르면 전액 환불 또는 재작성. 대표 의도는 "시작되면 '지금 작업 중'이라고 답할 수 있게"이므로 **실제 제작 시작 시각을 주문 시트에 기록**해야 한다(허위로 '작업 중'이라 답하면 안 됨). `order_mail.gs`는 소스만 24시간으로 고쳤고 **구글 Apps Script에서 새로 배포해야 무통장 메일에 반영**된다(대표 작업, 미완)
- 패키지 비교 구조 적용(/report 신년·연애·재물): 패키지를 제품 제목 바로 아래로, 카드 3장 + 구성 보기 + DELUXE 추천 + 비교표 펼침 + 하단 고정 바. 이벤트 pkg-open/pkg-select/bar/pick. 코드 `tools/products_ui.py`(pkgs, PKG_JS, CSS). 2주 뒤 이벤트로 추천 배지·표 위치 재판단
- 문서: `docs/competitors_2026-10-02.md`, `docs/refund_and_orderform_proposal_2026-10-02.md`, `docs/package_compare_brief_2026-10-02.md`
- 남은 일: 주문 폼 개선(3단계, 태어난 시간 모름 버튼, 하단 고정 가격 바, 입력 보존), 정월에게 묻다 패키지 구조, 후기 수집 장치, 입문 상품 검토, 휴대폰 번호 필수 여부 확인

### 10/2: 주문 폼 3단계 적용 (zaoseon-site)
- /order: ① 패키지·이름 ② 출생 정보 ③ 연락·결제 3단계, 하단 고정 가격 바(얼리버드 정가 취소선, 다음/주문하기), "태어난 시간을 몰라요" 체크(시간 칸 "모름"), 입력 보존(sessionStorage `zs_order_v1`, 주문 완료 시 삭제). 코드: `tools/order_steps.js`(build_pages.py가 스크립트 끝에 붙임), build_pages.py 마크업·CSS. 기존 입력 id·제출 검사·카드 결제 연결은 그대로, 검사 실패 시 해당 단계로 이동
- 시험(로컬, 결제·전송 차단): 단계 이동, 필수 칸 검사, 새로고침 보존, 뒤로가기, 확인 창까지 통과. **카드 결제 실제 시험과 정월에게 묻다 주문은 못 함 → 대표가 올린 뒤 확인**
- 남은 일: 휴대폰 번호 필수 여부(결제 대행사 요구 확인), 이메일 오타 경고, 후기 수집 장치, 입문 상품, 정월에게 묻다 패키지 구조, 구글 Apps Script 새 배포(무통장 메일 24시간 기준), 작업 시작 시각 기록 방식

### 10/2: 패키지 하단 바 수정 (대표 지적)
- 문제: 비교표 아래 바에 상품명이 나오고, 처음 고른 패키지가 표를 보고 내려와도 고정돼 바꿀 수 없었다
- 수정: 바에서 상품명 제거(패키지명+가격만), 바 위에 STANDARD/DELUXE/PREMIUM 칩, 표 머리글(버튼)·카드·칩·하단 바가 하나의 선택 상태를 공유(선택한 열 강조). 주문서(3단계)는 대표가 확인 완료

### 10/2: 휴대폰 선택화, 시작 시각 자동 기록, 후기 수집 장치 (zaoseon-site)
- **휴대폰 번호:** 코드상 용도는 카드 결제창(KCP)에 넘기는 buyr_tel2와 주문 시트 기록뿐. 무통장입금·감정서 발송(이메일)에는 안 쓰임 → **무통장은 선택, 카드는 필수 유지**(KCP가 요구하는지 공식 문서로 확인 못 함). 카드에서도 선택으로 줄이려면 `/order/?p=TEST-1`(1,000원)로 휴대폰 비우고 시험 결제 후 결정
- **제작 시작 시각 자동 기록(대표 제안):** 카드 = 결제 후 3시간(사이트 JS가 기록), 무통장 = 입금 확인 후 2시간(order_mail.gs confirmPaid). 안내 문구도 "결제 확인 후 3시간 뒤(무통장은 입금 확인 후 2시간 뒤)에 시작"으로 통일(주문 화면·약관·메일·결제 안내). 앞서 쓴 "24시간 이내" 문구는 제거. **환불 요청이 오면 요청 접수 시각과 시트의 작업시작 시각을 비교**
- **후기 장치:** /review/(noindex, 링크의 주문번호+키로만 열림) → /api/review → Apps Script reviewAdd(시트 "후기"에 쌓임, H열 Y 승인) / /api/reviews(승인 후기, 10분 캐시) → 감정서 소개 페이지 패키지 위에 후기 3개 이상일 때만 표시. 발송 완료 하루 뒤 후기 요청 메일 자동(dailyClean → reviewRequests_, `public/mail/review.html`). 개인정보 처리방침에 후기 항목 추가
- **대표 작업(출근 후): `tools/order_mail.gs` 전체를 Apps Script에 붙여 새 버전으로 배포.** 절차 `docs/appscript_deploy_2026-10-02.md`. 배포 전에는 후기 접수가 오류 안내를 보이고 후기 영역은 안 보인다(다른 기능은 영향 없음)

### 10/2: 정월에게 묻다 카드 구조 (대표 승인)
- /ask 가격 영역을 신년·연애·재물과 같은 카드 2장(한 질문 15,000원 / 세 질문 35,000원)으로 정리: "구성 보기"로 펼침, "던지러 가기"(기존 data-pk 동작 유지), 비교표·추천 배지 없음. 세 질문 카드와 상단 선택 칸에 "한 질문 3번(45,000원)보다 10,000원 저렴해요"(가격에서 자동 계산). 판매 데이터가 쌓이면 추천 배지 재검토
- /ask 메뉴에 빠져 있던 "감정서 신청" 금색 버튼 추가(이전 패치가 중간에 실패해 누락돼 있었음)

### 10/2: 대표가 붙여 준 현재 배포본 Apps Script와 비교
- 백업: zaoseon-site `docs/appscript_deployed_2026-10-02.gs`. 새 버전(`tools/order_mail.gs`)과 비교한 결과 상수(BANK, HOLDER, API_TOKEN)는 같고, **현재 배포본에는 `nyCount`(선착순 카운트)가 없다** → 사이트 `/api/seats`가 항상 count=0(남은 자리 50)으로 계산해 **선착순 50명 마감이 작동하지 않는 상태**(주문이 50건을 넘어도 얼리버드가 안 닫힘). 새 버전 배포로 해결
- 새 버전이 현재 배포본에서 바꾸는 줄은 2줄뿐(KEEP에 '후기요청' 추가, 무통장 작업 시작 3시간→2시간). 나머지는 추가(nyCount, 후기 기능)이고 삭제되는 기능은 없다

### 10/2 오전: Apps Script 새 버전 배포 완료·확인 (대표)
- 배포 ID는 사이트가 쓰는 주소와 같고 버전 3(10/2 11:20). 확인 화면: `/api/seats` → `"counted":true,"left":50`(신년 주문 0건 기준), `/api/reviews` → `"ok":true,"count":0`. 이로써 선착순 카운트(nyCount)와 후기 접수·목록, 무통장 작업 시작 2시간, 후기 요청 메일 로직이 모두 배포됨
- 앞으로 사이트가 Apps Script 연결 이상을 알려 주는 방법: `/api/seats`의 `counted:false`+`why`, `/api/reviews`의 `ok:false`+`msg`
- 아직 실제 흐름으로 시험하지 않은 것: 후기 요청 메일 발송(reviewMailTest), 후기 접수→시트→승인(H열 Y)→사이트 표시(승인 3개 이상일 때), 무통장 입금 확인 메일의 작업 시작 2시간

### 10/2: 결정 - 카드 결제 휴대폰은 필수로 유지 (시험 결제 안 함)
- 대표 판단: 시험 결제는 하지 않는다. 카드는 휴대폰 필수(KCP 결제창에 넘기는 값), 무통장은 선택(이미 적용). **이 항목을 남은 일 목록에 다시 올리지 말 것.** 나중에 카드도 선택으로 줄이고 싶을 때만 `/order/?p=TEST-1`(1,000원)로 휴대폰을 비운 시험 결제 후 결정

### 10/2: 후기 감사 이용권 배포 (사이트 올림, Apps Script는 대표 배포 대기)
- 결정(대표): 후기를 제출한 **모든 분께** 정월에게 묻다 **한 질문 이용권 1회**, **유효기간 30일**, **이메일 링크(/ask/?v=ASK-XXXXXX)로만 사용**, 이용권 주문에는 이용권 미발급, 별점 3점 이하 후기는 대표에게 알림 메일. 후기 카드의 "감사 선물" 배지는 빼고 후기 영역 맨 아래에 작은 한 줄 안내만(경제적 이해관계 공개). 후기는 카드 3줄 접기+더보기, 3개 초과면 "후기 모두 보기"(최대 12개)
- 사이트: /review/ 감사 선물 안내·완료 문구, /ask 링크 처리(주소에서 코드 제거→sessionStorage zs_voucher, 안내 띠), /order 이용권 경로(한 질문 ASK-1에서만 0원, 결제 방법·입금자명 숨김, 결제 "이용권"으로 접수, 카드 호출 없음), /api/coupon, 메일 템플릿 coupon.html·voucher.html·review.html 문구, 약관 "감사 이용권", 개인정보 항목
- Apps Script(`tools/order_mail.gs`, 안내 페이지 https://claude.ai/artifact/A9Nb5dDcn469cGumjLqdWQ): reviewAdd_가 코드 발급·메일, couponCheck_/couponUse_, handle_의 이용권 주문 처리(무효 코드는 접수 메일 없이 대표 알림), 후기 시트 12열. **대표가 전체 덮어쓰기 + 새 버전 배포 필요.** 배포 전에는 이용권이 발급되지 않는다 — 그 사이 후기 요청 메일(사이트 템플릿)에 이용권 약속 문구가 들어 있으니 **발송 완료 후 1일 이상 지난 주문이 있으면 배포를 서둘러야 함**
- 시험 못 함: 실제 구글에서의 발급·확인·사용 처리, 메일 디자인(이용권 메일, 이용권 주문 접수 메일)

### 10/2 낮: 이용권 시험 결과(대표) 반영
- 대표 시험: 후기 제출→시트 후기 줄·이용권 코드(ASK-KCC9YE, 만료 11/01)·이용권 메일 발송 기록, 이용권으로 주문→후기 시트 사용 칸 기록까지 정상. 피드백 5건 반영(사이트 올림)
- ①후기 보내기 대기: 진행 안내(5초 뒤 "10~20초" 안내, 25초 뒤 안심 문구). 서버는 Apps Script가 느려서(메일 만들기) 템플릿 10분 캐시(tpl_) 추가 → **Apps Script 3차 배포 필요(속도 개선용, 필수 아님)**
- ②메일 버튼 가운데 정렬(coupon·review) ③④/ask 메뉴 금색 버튼 글자 안 보이던 원인=`on` 클래스가 글자색을 금색으로 덮음(해결) ⑤이용권은 질문 1개 안내(안내 띠·세 질문 선택 경고·주문 화면 상자) ⑥"이미 사용하신 이용권입니다" 등 문구(사이트가 reason을 매핑하므로 Apps Script 재배포 없이 적용됨)
- 패키지 선택 칸 안쪽 글자 조각에 테두리가 생기던 CSS 문제와 이용권 안내 띠 모양도 수정

### 10/2 낮: Apps Script 3차 배포 완료 확인 (대표)
- 버전 5 배포, `/api/coupon?c=ASK-KCC9YE` → "이미 사용하신 이용권입니다."(새 코드 적용 확인). 이용권·후기 기능 배포·시험 완료. 시트에 시험 주문(이름 '시험')과 시험 후기 줄이 남아 있음 → 정리 필요(주문 줄은 이름 '시험', 후기 시트 2행은 지워도 됨. 이용권 코드 ASK-KCC9YE는 이미 사용 처리됨)
- 남은 일: 주문 폼 이메일 오타 경고, 내일 새 샘플 대응(표지·본문·CTA 변형), 다음 시험 때 후기 제출 소요 시간 확인(길면 이용권 메일을 따로 보내는 구조로)

### 10/2 낮: 주문 폼 이메일 오타 안내
- `tools/order_email.js`: 주요 메일 도메인(gmail, naver, daum, hanmail, kakao, nate, icloud, outlook, hotmail, yahoo)과 글자 거리 2 이하이거나 알려진 오타(daum.com, gmail.con 등)면 이메일 칸 아래에 "혹시 ~가 맞나요?" [네, 바꿀게요]/[아니요, 그대로 쓸게요]. 고르기 전에는 주문하기(하단 바·Enter 제출 모두) 막음. 오타 16건·정상 주소 16건 시험 통과(회사·해외 도메인은 제안 안 함). 이벤트 email-hint / email-fix / email-keep으로 효과 측정 가능
- 이용권 주문도 같은 폼이라 같은 확인을 거친다

### 10/2 낮: 캐러셀 편집기(아티팩트 "자오선 캐러셀 편집기") 정리 (대표 지시: 시작 화면 빈 세트 + 완성 세트 최신화)
- 이유 확인: 편집기 코드가 열 때마다 `PRESET_DEFS.byeong`(병 세트)로 시작했고, 목록에는 병·정·무·경 4개만 옛 문구로 들어 있었다(저장 기능 없음)
- 변경: ① 시작은 **빈 새 세트**(표지 제목을 입력하세요 등 안내 문구, 얼굴 v1) + 안내 문구 ② "완성 세트 불러오기" 목록을 **병·정·무·기·경·신·임·계 8개**로, 문구·색·얼굴을 현재 확정본(`content/carousel_sets.py`, 병은 병 샘플)으로 맞춤. 다음 편 제목은 병→정→무→기→경→신→임→계→"열 가지 한눈에 편" 순서로 통일(날짜 일정 문구 "이번 주 기운 편"은 뺌) ③ 편집기에 없던 얼굴 이미지 2개 추가(계 v6_winter, 신 v13_horn_glasses). v5는 v2(halfup_v2)만 있음(원본 없음)
- 렌더 파이프라인 영향 없음 확인: 정 샘플 비교(`--compare`) 결과가 이전 편집기와 7장 모두 완전히 같음
- 한계: 편집기 안에서 불러온 세트는 편집기 기본 배치다. 대표 샘플 배치(표지 얼굴 위치·본문 밴드 등)는 `pipeline/carousel_editor.py`의 LAYOUT_JS로 렌더할 때만 적용된다 → 편집기 화면과 게시 이미지의 모양이 다르다. 샘플 배치를 편집기에도 넣을지는 대표 결정
- 백업: `pipeline/assets/carousel_editor_before_2026-10-02.html`(변경 전), `carousel_editor_2026-10-02.html`(변경 후)

### 10/2 낮: 캐러셀 편집기에 샘플 기본값(하단 URL·AI 문구·크기값) 넣음 (대표 지시: 처음에 말했던 것)
- 편집기(아티팩트 "자오선 캐러셀 편집기")가 이제 **정(丁) 샘플에서 잰 값을 기본값으로** 쓴다: 하단 왼쪽 `zaoseon.com`(크기 38, 점 18, y 1278), 표지 오른쪽 아래 **AI 안내 2줄**(22px, 회색, 오른쪽 끝 1052), 배지 55, 본문 제목 100, 본문 54.5, 표지 제목 113·부제 66·kicker 51, 본문 밴드(y216~1132 blur6 dark102)·조언 패널(y625)·CTA 밴드(y167)·오행 차트 배경(`chart_plate`)·페이지 배지 꺼짐. 빈 새 세트, 완성 세트 8개 불러오기, "+ 슬라이드 추가"(본문형 기본값 샘플) 모두 같은 값
- 구조: 편집기 안 `SAMPLE`·`defaultSlide`·`applySampleLayout`(본문이 3줄 이상이면 위로 올리는 규칙 포함). 편집기 그리기 코드에는 오른쪽 정렬 한 줄만 추가(`drawRichLine` align 'right'). 시작 빈 세트는 글자 폭을 재지 않는 lite 모드, 불러온 세트는 폭을 재서 줄 수를 정한다
- **이미지 자동 제작(carousel_editor.py)은 영향 없음**: LAYOUT_JS가 `__rawBuild` 플래그로 편집기의 자체 배치를 건너뛰고 기존 방식으로 덧씌움 → 정 샘플 비교(`--compare`) 7장 결과가 편집기 수정 전과 완전히 같음(2.40/6.30/5.75/6.63/2.56/8.90/2.91). 편집기에서 정 세트를 불러온 슬라이드 데이터도 렌더러가 만든 데이터와 슬라이드 2~7 완전히 같음(표지만 AI 문구를 right 정렬로 가진 차이, 화면은 같음)
- 주의: 글자 폭은 대표 브라우저의 글꼴로 재므로, 경계에 걸리는 긴 줄은 이 환경(Noto)과 한 줄 차이가 날 수 있다
- 파일: 샌드박스 환경에서 같은 페이지의 글자 폭이 처음 쓴 글꼴 굵기 순서에 따라 달라지는 현상이 있어(같은 줄이 932px/946px), carousel_editor.py의 build_html이 `BODY_W/BODY_WEIGHT` 상수를 환경에 맞게 치환한다. 편집기 백업: `pipeline/assets/carousel_editor_2026-10-02_v2.html`

### 10/2 오후: 대표 무(戊) 샘플 7장 → 변형 레이아웃(표지·조언·CTA) 추가, 예약 무 게시물 교체
- **받자마자 저장**: `samples/carousel_2026-10-01/무-1~7.png` (+ 게시용 `2026-w40car3/mu_1~7.jpg`)
- **무 게시물 교체(Metricool)**: 인스타 10/3 08:00 캐러셀(id 386390421)을 대표 무 샘플 7장으로 교체, 문구도 샘플 내용에 맞춤(제목 "듬직해서 다들 기대는 사람", 성격·연애·돈·조언 한 줄씩). 스레드 10/3 08:00(id 386390447)도 표지 mu_1 + 같은 문구. 이전 id 385704582/383857556은 새 id로 바뀜. 무 릴스는 예약된 것 없음(10/3은 세 지도 릴스)
- **변형(섞기)**: 표지 C1 정형(정) / C2 병형(병 샘플1) / C3 무형(무-1). 조언 A1 정형(얼굴+패널) / A2 본문형(해·달 배경, 병·무 샘플). CTA T1 정형(해·달 밴드, 정·병) / T2 무형(어두운 바탕, 얼굴 오른쪽 아래, 무-7)
- **측정 방법**: 얼굴 배치는 SIFT 특징점 매칭(정 샘플의 알려진 값 1.2/230/800, 0.8/0/-205를 정확히 복원해 검증), 글자·패널은 편집기 그리기 코드로 직접 그려 샘플과 차이가 줄어드는 쪽으로 좌표하강(`pipeline/variant_fit.py`). 샘플과의 평균 차이: C3 표지 1.83, T2 CTA 1.51(정 샘플 2.4~8.9 수준보다 작음), C2 표지 5.23(맞춤 값, 병 샘플은 AI 문구 없음→변형에서는 AI 문구 유지). 값은 `carousel_editor.py` LAYOUT_JS 끝의 변형 블록과 편집기에 같음
- **얼굴 정렬**: 얼굴이 다른 세트(v1~v6, v13)도 기준 얼굴의 머리 위치에 맞추는 `adjFace`(알파 채널로 머리 윗선·중심 계산)를 적용
- **배정(carousel_sets.VARIANTS)**: 정 C1/A1/T1(게시됨), 병 C2/A2/T1(샘플), 무 C3/A2/T2(샘플), 기 C2/A1/T2, 경 C3/A2/T1, 신 C1/A1/T2, 임 C2/A2/T1, 계 C3/A1/T2. 새 이미지: `2026-w40car4/MMDD_N.jpg`. 확인 페이지 https://claude.ai/artifact/2XZipHWLTP4CBA295NgEBe — **대표 승인 전에는 예약 교체 안 함**. 승인되면 기·경·신·임·계 캐러셀 5건과 같은 날 릴스 5건(`--reels`, 변형 자동 적용)을 교체
- **편집기(아티팩트)**: "레이아웃" 선택 칸 3개(표지 C1~C3 / 조언 A1·A2 / CTA T1·T2) 추가, 완성 세트(병·정·무·기·경·신·임·계)를 불러오면 배정된 변형이 적용됨. 무 완성 세트는 대표 샘플 문구·색(#f48c04)으로 맞춤. 편집기에서 무 세트가 대표 샘플과 이미지 차이 1.83/11.39*/4.51/4.60/8.02*/4.68/1.51(*본문 줄바꿈·차트 제목 크기 차이). 백업 `pipeline/assets/carousel_editor_2026-10-02_v3.html`
- 남은 한계: 병 C2 표지·차트 슬라이드 크기·무-2 본문 줄바꿈은 완전 일치가 아니다

### 10/2 오후: 네이버 클립 업로드 준비 (대표 승인: "그렇게 하자")
- 방침: 인스타 릴스 영상을 네이버 클립에도 올린다(보조 채널, 처음 2주는 일주 릴스 위주 주 3~4편). 네이버 클립은 블로그 앱(＋→클립 만들기)·클립 크리에이터에서만 올릴 수 있어 **자동 예약 불가(수작업)** → 업로드 키트로 편당 약 2분으로 줄임
- 영상: `2026-w40car3-reel/naver/{byeong,jeong,mu,gi,gyeong,sin,im,gye}.mp4` (13초, 1080x1920, 직접 작곡 음악, 마지막 장만 네이버용: 배지 "다음 편", 힌트 "블로그에서 내 기운 확인", 변형 레이아웃 미사용=인스타 예약 릴스와 같은 모양). 코드 `pipeline/naver_clips.py`(reel_v2.render 재사용). 무 릴스는 인스타에 없고 네이버용만 새로 만듦(무 세트 색 #f48c04)
- 키트 페이지: https://claude.ai/artifact/UUUEy3yd2CTqi9mv2Rxgx2 (제목·설명·해시태그 20개·추적 주소 복사 버튼, 영상 열기, "올렸어요" 체크는 브라우저 저장). 문구 원본 `content/naver_clip_kit.json`
- 추천일 제안: 정 10/2 · 무 10/5 · 기 10/7 · 경 10/9 · 신 10/12 · 임 10/14 · 계 10/16 · 병 10/11(일주 순서, 주 3~4편)
- 설명에는 사이트 주소와 AI 가상 캐릭터 안내를 넣었다. 클립에 연결할 블로그 글은 일간별 글이 아직 없어 선택 사항(같은 주제 글이 발행돼 있으면 연결). 사이트 일간 페이지 `zaoseon.com/ilgan/<slug>/?utm_source=naver&utm_medium=clip` 로 유입 추적
- 확인 못 한 것: 네이버 클립의 AI 생성물 표시 규정(업로드 화면에 칸이 있으면 체크), 사주 분야 클립 노출 성과, 광고 인센티브 참여 조건

### 10/2 오후: 릴스 재제작 (대표 지적 3건: 음악이 별로 · 모든 릴스가 같은 구조 · 병 조언 배지가 패널 밖으로 삐져나옴)
- **조언 배지**: 본문이 3줄이면 글자를 40px 올리면서 패널은 그대로 두어 배지가 패널 밖으로 나온 것이 원인 → 패널도 같이 올림(`panel(0,625-up,1080,620+up)`). 렌더러(`carousel_editor.py` LAYOUT_JS)와 편집기(applySampleLayout·applyVariant A1) 모두 수정. **같은 날 캐러셀 새 이미지(기·신·계 등 A1)에도 적용됨 → `2026-w40car4`는 이 수정 전 렌더이므로 승인 시 다시 렌더 필요**
- **음악**: `pipeline/reel_music.py` — MIDI 작곡 + FluidSynth(FluidR3_GM 사운드폰트, `apt install fluidsynth fluid-soundfont-gm`)로 실제 악기 소리. 스타일 4종(피아노 로파이·별빛 오르골·따뜻한 기타·맑은 팝) × 조성·진행·템포(84~110 BPM) 릴스마다 다르게. 컨테이너가 바뀌면 재설치 필요. 제가 귀로 들을 수 없어 대표 청취 확인 필요
- **구조**: `reel_v2.STRUCTS` S1 기본 / S2 차트형 / S3 짧은형, 컷은 박자에 맞춘 하드 컷. 길이 8.7~14.8초
- **계획표** `pipeline/reel_plan.py`: IG 10개(`2026-w40car5-reel/ig/`: 10/3~10/11 + 병)와 네이버 8개(`.../naver/`)를 구조·음악·조성·시드 지정해 렌더. 일주 릴스는 캐러셀 변형(C/A/T)을 따르고, 병·정·무는 대표 샘플 PNG 장면(네이버 CTA만 새로 그림)
- 확인 페이지 https://claude.ai/artifact/BfRpB3c8EikPCpMCLudWsk (18개 재생). **Metricool 예약 릴스는 아직 안 바꿈(승인 대기)**: 10/3·4·5·6·7·8·9·10·11 12:00 릴스 9건 + 병 10/3 20:00 → 새 파일로 교체 예정. 정 10/2 릴스는 이미 게시됨
- 네이버 클립 키트의 영상 주소를 새 파일(`2026-w40car5-reel/naver`)로 교체함

### 10/2 오후: 네이버 클립 프로필(바이오·이미지)
- 키트 페이지(https://claude.ai/artifact/UUUEy3yd2CTqi9mv2Rxgx2) 맨 위에 "프로필 만들기": 이름·소개 3안(A 기본형=권장, B 짧은형, C 검색어형) 복사 버튼 + 프로필 이미지 `characters/profile/jeongwol_profile_1080.png`(정월 얼굴 1080x1080, 원형 크롭 시험)
- 소개 문구 원칙: 점치지 않고 함께 본다(세계관), 일간을 "태어난 날 첫 글자(일간)"로 풀어 씀, 사이트 주소, **AI 가상 캐릭터 안내** 포함. 글자 수 제한은 확인 못 함(A안이 길어 잘리면 B안). 링크 칸 유무도 미확인
- 네이버 클립 프로필은 앱에서만 만들 수 있어 대표가 직접 입력(자동 불가)
- 참고: 새로 푸시한 파일의 raw.githubusercontent 주소가 몇 분 404였다가 열림(임시 지연) → 새 파일 주소를 외부에 넘길 때 열리는지 확인 후 사용

### 10/2 저녁: 릴스 음악을 경쾌하게 다시 (대표: "쳐지는 느낌, 상큼·발랄·살짝 빠르게")
- `pipeline/reel_music.py`에 **compose_up** + 스타일 4종 추가(`UP`): 상큼 팝(전기 피아노 뒷박·글로켄·피크 베이스, 120~128 BPM) / 발랄 우쿨렐레(나일론 스트럼·휘파람·셰이커, 114~120) / 경쾌 신스팝(4박 킥·16분 아르페지오·열린 하이햇, 124~128) / 통통 마림바(마림바·피치카토·트라이앵글, 116~122). 박수·킥·하이햇으로 리듬을 살리고 **컷마다 작은 박수**, 첫 컷에 심벌. 이전 4종(로파이·오르골·기타·맑은 팝)은 코드에 남아 있으나 쓰지 않음
- `reel_v2.py`: 장면 길이를 **초 단위**로(`STRUCT_SECS`: 본문 2.0초·훅/조언/CTA 2.2~2.5초) 정하고 템포에 맞는 박 수로 바꿔 컷을 박에 맞춤 → 빨라도 글자 읽을 시간 유지. 영상 길이 11.8~13.7초
- `reel_plan.py`: 스타일을 4종 경쾌 스타일로 교체, 출력 `2026-w40car6-reel/{ig,naver}`(IG 10개: 10/3~10/11 + 병, 네이버 8개). 이전 `car5`는 사용 안 함
- 확인 페이지(같은 주소) https://claude.ai/artifact/BfRpB3c8EikPCpMCLudWsk 갱신, 네이버 키트 영상 주소 car6으로 교체. **Metricool 예약은 아직 안 바꿈 — 대표 "교체해" 대기**(릴스 10건 + 기·경·신·임·계 캐러셀 5건은 조언 배지 수정 후 다시 렌더 필요)
- 한계: 제가 귀로 들을 수 없음(대표 청취 확인 필요), 장르 취향 피드백 받아 스타일 가감

### 10/2 저녁: 대표 음악 피드백 "훨씬 낫다" → 경쾌한 4스타일(car6) 음악 확정
- 남은 승인: 변형 배정표(https://claude.ai/artifact/2XZipHWLTP4CBA295NgEBe)의 기·경·신·임·계 캐러셀 새 이미지. 릴스(IG 10건)는 같은 날 캐러셀의 변형(C/A/T)을 따르므로 **배정표 승인과 함께 교체**해야 모양이 맞는다. 승인되면: 캐러셀 5건은 조언 배지 수정 반영해 `2026-w40car4`를 다시 렌더 후 교체, 릴스 10건은 `2026-w40car6-reel/ig`로 교체

### 10/2 17:30: 변형·경쾌한 음악·스레드 릴스 교체 완료 (대표 "이대로 가자" + "스레드에는 이거 안 올려?")
- **Metricool 교체 완료**(이미지·영상 주소는 raw.githubusercontent, Metricool이 자체 보관본으로 바꿔 둠. 수정하면 post id는 바뀌고 **uuid가 유지**됨 → 이후엔 uuid 기준)
  - 인스타 캐러셀(08:00) 5건 새 이미지(`2026-w40car4/MMDD_N.jpg`, 조언 배지 수정 반영): 10/4 기 uuid -5548732355355326824, 10/6 경 -3454922433365850206, 10/7 신 -1521663697966248560, 10/8 임 -4914599030802201326, 10/9 계 -6349261955028794892
  - 인스타 릴스(12:00) 9건 + 병(10/3 20:00) 새 영상(`2026-w40car6-reel/ig`): 10/3 -5212000789490548090, 10/4 7199722865090839517, 10/5 8409957077580137595, 10/6 1691367472684878581, 10/7 -4202012127100976691, 10/8 -4808156760300239933, 10/9 -2186514499978834952, 10/10 7082929253200907394, 10/11 6138669417933980083, 병 -7827204118678843669. 10/2 정 릴스는 이미 게시됨(이전 음악)
  - 스레드 08:00 5건 표지 이미지를 새 표지로: 10/4 -2265542060761529728, 10/6 4505160183831937160, 10/7 -5007194017317895483, 10/8 3712945871076869586, 10/9 1643188659452593271 (10/3 무 스레드는 앞서 샘플 표지로 교체)
  - **스레드 릴스 신규 10건**(같은 영상, 짧은 문구+#사주): 10/3 12:30(세 지도#1) 6898366647555738561, 10/3 20:30(병) -3495685430039852441, 10/4 12:30 776055464526169886, 10/5 12:30 -4665648019705017731, 10/6 12:30 6162983941492654347, 10/7 12:30 6462478159257881766, 10/8 12:30 6328788859697516347, 10/9 12:30 -581544626884751809, 10/10 12:30 7538012651249222431, 10/11 12:30 956392219933950624
- **문구 정정**: 경·신·임·계 캐러셀/릴스/스레드 문구가 이전 기획 제목("말이 세게 나가서…" 등)이라 새 이미지 표지·한 줄과 달랐음 → 이미지 내용(carousel_sets)에 맞춰 제목·성격·연애·돈·조언 한 줄로 다시 씀. 기는 기존 문구가 이미지와 맞아 유지. 무는 앞서 교체
- 남은 확인: ①스레드 영상 업로드가 Metricool에서 실제 게시되는지(첫 게시 10/3 12:30 후 확인) ②10/2 정 릴스 스레드는 시간이 지나 올리지 않음 ③네이버 클립은 대표가 수동 업로드(키트 사용)

### 10/2 17:35: 규칙 추가 — 같은 캐릭터 얼굴이 연속 슬라이드에 나오지 않게 (대표 지시, 기 예시)
- 원인: 조언 A1(얼굴)과 CTA T2(얼굴)가 연달아 있는 조합 = 기·신·계. **규칙: A1이면 CTA는 T1, T2이면 조언은 A2.** `content/carousel_sets.py`에 `check_variants()`(import 때 검사)로 고정
- 수정 배정: 기 C2/A1/**T1**, 신 C1/**A2**/T2, 계 C3/A1/**T1**(나머지 변경 없음). 편집기 완성 세트 3곳도 수정(아티팩트 갱신은 다음에 편집기를 열 때 반영하려면 재게시 필요 — 편집기는 이번 턴에 재게시하지 않음)
- 재렌더·교체: 캐러셀 `2026-w40car4/{1004,1007,1009}_N.jpg`, 릴스 `2026-w40car6-reel/ig/`, 네이버 클립 `.../naver/{gi,sin,gye}.mp4`. Metricool: 인스타 캐러셀 3, 인스타 릴스 3, 스레드 릴스 3건을 같은 uuid로 업데이트(URL에 ?v=2). 스레드 08:00 표지는 표지 변형이 그대로라 변경 없음
- 네이버 키트의 영상 주소는 같아서(기·신·계 파일이 새 영상으로 덮어쓰기됨) 변경 없음. 대표가 이미 기·신·계 클립을 올리기 전이라면 새 영상으로 올릴 것
- 확인 페이지 "변형 배정표" 최종본으로 갱신

### 10/2 17:45: 규칙 정정 — 6·7번 슬라이드 중 **한 곳에만** 캐릭터 (대표: "6에 넣었으면 7은 안 넣고, 6에 안 넣었으면 7에 넣는다")
- 앞선 "둘 다 얼굴 금지"는 반쪽이었음. 정확한 규칙: **(A1+T1) 또는 (A2+T2)만 허용**(A1=6장 얼굴 있음, T2=7장 얼굴 있음). `carousel_sets.check_variants()`가 `face6 != face7`를 검사
- 최종 배정(날짜별로 P1(A1+T1)/P2(A2+T2) 번갈아, 표지 C1→C3→C2 순환): 정 C1/A1/T1, 무 C3/A2/T2, 기 C2/A1/T1, 경 C1/A2/T2, 신 C3/A1/T1, 임 C2/A2/T2, 계 C1/A1/T1. **병은 대표 샘플 그대로 A2/T1(둘 다 없음) = 규칙 예외**
- 재렌더·교체 완료: 캐러셀 경·신·임·계, 릴스 경·신·임·계(`2026-w40car6-reel/ig`), 네이버 클립 경·신·임·계. Metricool 15건 업데이트(인스타 캐러셀 4, 릴스 4, 스레드 릴스 4, 스레드 08:00 표지 3(경·신·계, 표지 변형이 바뀜)) — 모두 uuid 그대로, URL에 ?v=3. 기는 변경 없음
- 편집기 아티팩트 재게시(완성 세트 배정 반영, `pipeline/assets/carousel_editor_2026-10-02_v4.html`), 배정표 최종본 갱신
- 네이버 클립: 경·신·임·계 영상 내용이 바뀜(같은 주소). 이미 올렸다면 새 영상으로 교체

### 10/2 17:46: 인스타 릴스를 프로필 그리드에서 뺌 (대표 "A로") — 캐러셀(08:00)과 같은 내용이 그리드에 두 개 생기는 문제
- 방침 A: 인스타 릴스 10건을 `showReelOnFeed:false`(그리드 표시 안 함, 릴스 탭·추천에만)로 변경: 10/3~10/11 12:00 릴스 9건 + 병 10/3 20:00. 응답에서 모두 `showReelOnFeed:false` 확인. 이후 id: 병 386465828, 10/3 386465872, 10/4 386465912, 10/5 386465952, 10/6 386466002, 10/7 386466038, 10/8 386466095, 10/9 386466180, 10/10 386466245, 10/11 386466332 (uuid는 그대로)
- 인스타 릴스 영상 주소는 Metricool 보관본(static.metricool.com)을 그대로 사용(재업로드 없음)
- 10/2 정 릴스는 이미 게시됨 → 대표가 앱에서 "프로필 그리드에서 삭제"(대표 직접 하기로 함)
- 확인할 것: 설정이 인스타에 실제로 반영되는지는 첫 릴스 게시(10/3 12:00) 후 그리드에 뜨는지로 확인. 뜨면 앱에서 직접 삭제
- 스레드는 시간순이라 중복 문제 없음, 네이버 클립은 해당 없음

### 10/2 저녁: 상황판에 네이버 클립 반영 (대표 "그것도 상황판에 반영하는 거지?")
- 상황판(https://claude.ai/artifact/FRSBs2mojChdkoCMEDn9YY): `blog` 컬렉션에 채널 `clip` 문서 8건 추가(clip-01-jeong … clip-08-gye, no 101~108, 20:00, 상태 planned). 추천일: 정 10/2 · 무 10/5 · 기 10/7 · 경 10/9 · 병 10/11 · 신 10/12 · 임 10/14 · 계 10/16
- 화면: 라벨 "네이버 클립"(점선 테두리), 통계 칸 "네이버 클립 게시물", 블로그 반응 탭에서 클립 행에 **"올렸어요" 버튼**(누르면 발행으로, 다시 누르면 예정으로)과 조회·공감·댓글 입력. 캘린더에는 날짜별로 함께 표시
- 네이버 클립은 Metricool 예약이 아니므로 자동으로 읽히지 않음 → 대표가 "올렸어요"를 눌러야 발행으로 바뀜(또는 세션에서 갱신). 클립 URL은 올린 뒤 알려 주시면 문서에 넣음
- 백업: `pipeline/assets/status_board_before_2026-10-02.html`(변경 전), `status_board_2026-10-02.html`(변경 후)
- 대기: 대표가 메리디안 인트로 수정 중 → 수정본이 오면 받는 즉시 저장하고 이어서 진행(감정서 표지·홈 배경 목업 → 세 지도 릴스 시험). 그때까지 사이트·릴스·캐러셀에 반영하지 않음

### 10/2 저녁: 네이버 클립 영상에서 음악 제거 (대표: "네이버 클립 음악은 내가 앱에서 선택 가능, 네이버용은 음악 다 빼줘")
- `2026-w40car6-reel/naver/{byeong,jeong,mu,gi,gyeong,sin,im,gye}.mp4` 8개를 **음악 없는 영상**으로 교체(7개는 영상을 다시 인코딩하지 않고 오디오만 제거, 무는 silent 옵션으로 새 렌더). 같은 파일 주소라 키트 링크는 그대로. 음악이 있던 원본은 `2026-w40car6-reel/naver_music/`에 보관. 공개 주소에서 받은 파일의 오디오 스트림이 없는 것을 확인
- `reel_v2.render`에 `silent` 옵션(장면 길이는 초 단위 그대로, `-an`), `reel_plan.naver_defs`는 항상 silent. 인스타·스레드 영상은 음악 그대로
- 키트에 "음악은 영상에 없어요. 클립 앱 편집 화면에서 직접 골라 넣어요" 안내 추가, 확인 페이지의 네이버 섹션을 음악 없는 미리보기로 교체
- 이미 정(丁) 클립을 음악 있는 영상으로 올렸다면 그대로 둬도 되지만, 앱에서 음악을 바꿀 수 없으니 필요하면 새 영상으로 다시 올릴 것

### 10/2 밤: 네이버 클립 앱 화면(UI) 안전 영역 반영 (대표 스크린샷: "UI가 릴스랑 다르다")
- 스크린샷 `samples/naver_clip_ui_2026-10-02/clip_editor_screen.jpg`(클립 편집 "음악 고르기" 화면). 영상 미리보기 틀 683x1220(9:16 확인, 배율 0.6324)으로 환산한 **앱이 영상을 덮는 곳(1080x1920 기준)**: 왼쪽 위 클립 로고 (60,98)-(202,248) / 오른쪽 아이콘 줄(하트·댓글·저장·더보기) (874,1039)-(988,1841) / 아래 프로필·제목·태그 줄 (49,1486)-(988,1872). 스크린샷에서 하트·댓글 아이콘이 본문 글자 끝을 실제로 덮고 있었음(인스타 릴스 배치를 그대로 쓴 탓)
- 대응: 네이버용만 슬라이드(1080x1350)를 **0.78배로 줄여 (20,320)에 배치**(x 20~862, y 320~1373) → 세 영역을 모두 피함. 코드: `reel_plan.NAVER_SAFE`, `reel_v2.render`의 `cfg["safe"]`. 인스타·스레드 릴스는 그대로(인스타 릴스는 자체 안전 영역 기준 유지)
- 영상 8개 다시 만듦(음악 없음 유지, 같은 파일 주소). 겹침 확인표(색 영역 겹침 없음) 통과. 키트 안내 추가: 화면이 조금 작고 비어 있는 것이 정상, 음악 고를 때 "AI가 비트에 맞춰 자동으로 컷 편집해요"가 보이면 켜지 말 것(장면 길이가 바뀔 수 있음)
- 미확인: 위 AI 자동 컷 편집이 업로드한 영상 장면을 실제로 다시 자르는지는 확인 못 함(대표가 한 편으로 시험 필요). 클립 재생 화면(시청자 쪽) UI가 편집 화면과 완전히 같은지도 미확인 — 실제 게시 후 스크린샷이면 한 번 더 맞춤
- 대표가 이미 올린 클립은 이전 배치(인스타 릴스와 같은 배치)라 아이콘에 글자 끝이 가려질 수 있음 → 필요하면 새 영상으로 교체

### 10/2 밤: 네이버 업로드를 상황판으로 통합 (대표: 클립은 제목 없이 해시태그 5개, 프로필은 지움, 올린 것 체크하면 목록에서 사라지고 상황판에 반영, 네이버 원고도 같게)
- 클립 구성(대표가 참고 클립 캡처로 알려 줌): **제목 칸 없음, 설명 본문 + 해시태그 5개**. 설명 = 표지 한 줄 + 설명 + 성격·연애·돈·조언 한 줄씩 + 일간 확인 링크(utm_source=naver&utm_medium=clip) + AI 가상 캐릭터 안내 + `#사주 #○일간 #일간별성격 #성격유형 #자오선`
- 키트 아티팩트(https://claude.ai/artifact/UUUEy3yd2CTqi9mv2Rxgx2)는 **상황판으로 옮겼다는 안내만 남김**(프로필 섹션 삭제). 체크박스가 상황판 DB에 써야 해서(아티팩트끼리는 DB 공유 불가) 상황판 안에 "네이버 업로드" 탭을 만듦
- 상황판(https://claude.ai/artifact/FRSBs2mojChdkoCMEDn9YY) 새 탭 "네이버 업로드"(배지에 올릴 개수): ①클립 카드(썸네일, 영상 열기·저장, 설명 복사, **"클립 업로드 완료" 체크** → status published) ②블로그 원고 카드(원고 열기 = `zaoseon.com/naver/nXX.html`, 발행 주소 입력, **"네이버에 올렸어요(예약 포함)" 체크** → 발행 시각이 아직이면 `scheduled`, 지났으면 `published`) ③체크하면 목록에서 사라지고 "올린 것 N건 보기"에 접혀 들어가며 체크를 풀면 `planned`로 복귀. 달력·블로그 반응 탭은 같은 `blog` 컬렉션을 읽어 자동 반영
- 데이터: `blog` 컬렉션 clip-01-jeong … clip-08-gye에 `desc`·`video`·`thumb`·`tags5` 추가, naver-26~33에 `ms`(원고 주소) 추가. 원고 todo = `channel==="naver"` & `ms` 있는 것 중 `planned`(현재 naver-26~33, 8건)
- 시험: 가짜 DB로 브라우저 시험(체크→상태 변경·목록에서 사라짐·접힘·되돌리기, 오류 없음). **실제 상황판에서의 저장은 대표가 한 번 체크해서 확인 필요**
- 백업: `pipeline/assets/status_board_2026-10-02_v2.html`(이 시점), 변경 전 `/tmp/board_before_upload.html`은 보관 안 함(위 `status_board_2026-10-02.html`이 바로 이전 버전)

### 10/2 밤: 네이버 클립 설명 300자 형식 (대표가 300자 제한 때문에 아래처럼 직접 넣음)
- 대표 입력 형식(정 클립 기준): 표지 한 줄 / "태어난 날 첫 글자가 ○(한자)인 분의 이야기예요. ○의 기운을 닮았어요." / 빈 줄 / 성격·연애·돈·조언 한 줄씩 / 빈 줄 / "내 태어난 날 첫 글자 확인하기 → zaoseon.com" / 해시태그 5개 `#사주 #○일간 #일간별성격 #성격유형 #자오선`. **AI 가상 캐릭터 안내 문장과 긴 추적 주소는 뺌**(네이버 화면의 "AI 활용" 표시로 대신한 것으로 보임)
- 상황판 클립 8건의 `desc`를 이 형식으로 다시 씀: 정은 대표 입력 그대로(zaoseon.com), 나머지 7건은 링크를 `zaoseon.com/nc`로 → 길이 195~220자(줄바꿈 포함)로 300자 안. 상황판 복사 버튼에 글자 수 표시
- 사이트 `public/_redirects`에 `/nc` → `/?utm_source=naver&utm_medium=clip#free`(302) 추가(+3자로 유입 추적). 기존 /ig /th /nb /ny와 같은 방식. 인라인 주석은 파싱 문제 가능성이 있어 별도 줄로 둠. **배포 후 실제 동작은 확인 못 함**(대표가 zaoseon.com/nc 한 번 열어 보면 확인)
- 저장소 `content/naver_clip_kit.json`도 새 설명으로 갱신(title 비움)

### 10/2 밤: 메리디안 인트로 — 수정본(사이트 폰트) 확인, 글꼴 재생성·용량 축소·모바일 진하게 (대표: "글꼴 니가 다시 만들고, 용량 줄이고, 모바일에서 진하게, 캐릭터는 동일한 거 아냐?")
- 받은 패키지 보관: `samples/meridian_2026-10-02_sitefont/`(zip 포함). 수정본에서 해결돼 있던 것: 사주 고리(천간 10·지지 12) 포함 SVG 차트, 완성 구도 4종, AI 표시("AI 생성 캐릭터 · 상징적 차트"), MP4에 문구, 사이트 폰트(제목 Noto Serif KR 900, 본문 Pretendard Variable), 차트가 2.0~3.9초에 사라졌다 돌아오는 순서(얼굴에 선 비침 방지)
- **캐릭터**: 대표 확인 "동일한 거"(웨이브 머리·남색 별달 자수 재킷은 정월의 다른 옷차림) → 정월로 취급. 인트로에 AI 표시 유지
- **발견·수정한 문제**: 차트 SVG의 한자·별자리·숫자가 `<text>`(글꼴 "Noto Serif CJK SC" 시스템 의존)이라 기기에 글꼴이 없으면 깨지고, **♈~♓가 컬러 이모지로 바뀜**(이전 판 PC/모바일 스크린샷에서 색 점으로 확인). → 43개 글자를 모두 도형(outline)으로 변환(한자·숫자 Noto Serif KR 400, 별자리 DejaVu Sans). 원본 대비 픽셀 차이 0.85(글자 위치 동일)
- **글꼴 재생성**: 제목 Noto Serif KR 900 = 24자(자오선+브랜드 글자 SAFE_TITLE) 5KB woff2, 본문 Pretendard Variable 400~700 = 153자 19KB woff2. 문구를 고치면 `python3 build.py`로 재생성(제목 새 글자도 자동 포함). 원본 글꼴: Noto Serif KR variable은 google/fonts에서 받음(`NOTO_SERIF_KR` 환경변수)
- **용량**: index.html+assets 10.1MB → **452KB**, 단독 HTML 8.4MB → 585KB. 캐릭터 275KB·밤하늘 63KB(WebP), 차트 SVG 40KB
- **모바일 진하게**: 650px 이하에서 `assets/chart-m.svg`(선 1.5→3.6, 불투명도 +0.28, 글자 1.28배+테두리, 색 #efd49a) 사용(`<picture><source media>`). 이전 판과 나란히 비교해 확연히 진해진 것 확인
- 산출물: `meridian_intro/`(src 원본, build.py, out/ 결과, `meridian_intro_v3.zip` 5.6MB). out에는 index.html·assets·단독 HTML·`meridian_intro_v3.mp4`(1280x720, 24fps, 6초, 0.7MB)·`compositions/03·04`(새 판에서 다시 뽑음, 01·02는 패키지 원본 그대로)·README
- 확인용 아티팩트: 인트로 https://claude.ai/artifact/BrGVd9JKiMEnirPhtUktRb , 비교 페이지 https://claude.ai/artifact/YFrehvqZxDCmQ8hPttWes2
- **아직 사이트·SNS에 반영 안 함.** 대기 중인 다음 순서: 감정서 표지·홈 위쪽 배경 목업 → 세 지도 릴스 시험. 사이트 반영 시 사이트가 이미 쓰는 폰트 파일 재사용, 차트는 "예시 이미지" 표기 확인
- 한계: 모바일 실기기에서 직접 보지 못함(헤드리스 브라우저 확인). 제목 글꼴 SAFE_TITLE 밖 글자를 쓰면 build.py 재실행 필요

### 10/2 밤: 메리디안 인트로 영상 — 릴스·클립용으로만(사이트 반영 안 함), 버튼 제거, 세로 안전 영역판 (대표: "MP4는 릴스나 클립에 활용하고 사이트에는 올리지 말고… 다시 재생·일시 정지 버튼 꼭 있어야 해?")
- **방침**: 인트로 MP4는 **릴스·클립에만** 쓴다. **사이트에는 올리지 않는다**(이전에 제안한 홈 배경·인트로 사이트 반영은 취소). 감정서 표지·홈 배경 목업 제안은 대표가 사이트 반영을 원하지 않으므로 보류(대표 재요청 전까지 진행하지 않음)
- **버튼**: 영상에는 필요 없음(웹 페이지용 UI가 영상에 찍혀 있었음) → 두 영상 모두 제거. 웹 페이지의 버튼은 차트가 140초 한 바퀴 계속 도는 움직임을 멈출 수단(접근성)이라 사이트에 올릴 때만 필요
- 새 영상(`meridian_intro/out/video/`): ①`meridian_intro_vertical.mp4` 1080x1920 30fps 6초 소리 없음 약 1MB — 전용 배치 `src/reel.html`(그림 y150~980, 글자 y1012~1415, AI 표시 y1426~1452, 오른쪽 x<905 안쪽): 네이버 클립 재생 화면 가림 영역(위 y<125 / 오른쪽 x≥905,y830~1780 / 아래 y≥1485)과 인스타 릴스 아래 영역 회피, 실제 앱 UI 조각을 얹은 시뮬레이션으로 겹침 없음 확인 ②`meridian_intro_pc_nobuttons.mp4` 1280x720 24fps 6초 소리 없음 0.7MB. 공개 주소에서 받은 파일에 오디오 없음 확인
- 빌드: `build.py`가 `src/README.txt`를 복사하고 `out/video`·`out/compositions`는 보존하도록 수정(이전 빌드가 영상·구도를 지워서 compositions를 다시 만들어 복원). 구도 01·02는 패키지 원본, 03·04는 v3에서 다시 뽑음
- 확인 페이지 https://claude.ai/artifact/QWSnE1QvM8B4MSHJyTAcWw (미리보기+원본 열기 버튼, 버튼 필요 여부 표). 원본 주소 `https://raw.githubusercontent.com/zaoseon/sns-images/main/meridian_intro/out/video/<파일>.mp4`
- 쓰는 법: 인스타는 음악을 입혀 예약 도구로, 네이버 클립은 앱에서 음악 선택. 일주 릴스 앞에 붙이면 "첫 1초 정지 없음" 기준 확인 필요(6초 길이)
- 미확인: 인스타 릴스 실제 화면에서의 가림(네이버 캡처 기준으로 맞춤), 6초 인트로가 단독 릴스로 반응이 나는지

### 10/2 밤: 사이트 홈 히어로 수정 + 캐릭터 영역 연출 (대표: "전체 인트로 말고 캐릭터 영역만 동적으로 / AI 안내는 이미지 하단 코너에 연한 글씨 / 신년 감정서 정가 취소선+14,900원부터 / 얼리버드 문구는 감정서 버튼 아래로")
- **올린 것(사이트 `zaoseon-site` main 커밋 1c66ebc8, `tools/build_home.py` + `public/index.html`)**: ①신년 감정서 버튼 = "신년 감정서 ~~19,000원~~ **14,900원부터**"(정가는 `PRODUCTS["NY"]["pk"][0][2]`, 얼리버드가는 `EARLY["NY"]["S"]`에서 가져옴). 얼리버드 종료(`/api/seats` active=false) 후에는 `.rg`로 "신년 감정서 19,000원부터"로 바뀜(시험 확인) ②"10월 얼리버드 · 선착순 50명 · 10월 31일까지" 문구를 신년 감정서 버튼 바로 아래 가운데로(원래는 두 버튼 아래 왼쪽 정렬이라 무료 버튼 밑처럼 보였음) ③휴대폰(≤520px)에서는 버튼을 한 줄에 하나씩, 문구 한 줄 ④AI 안내: 이미지 맨 아래 오른쪽 모서리, 배경 없이 연한 글씨(rgba 201,204,211 / .5, 10.5px). 로컬에서 320·390·768·1280·1920px 시험(가로 넘침·오류 없음, 버튼·문구 위치 확인). 공유 CSS의 `.btns a{flex:1 1 140px}`가 새 구조에서 세로로 늘어나는 문제를 `.hero .rep .btn{flex:none}`로 고침
- **실제 사이트 반영은 확인 못 함**: 이 환경에서 zaoseon.com 접속이 `403 host_not_allowed`(네트워크 허용 목록 밖), GitHub 배포 상태 API도 토큰 권한 없음. 푸시는 성공(원격 main = 1c66ebc8). 대표가 사이트를 열어 확인 필요
- **캐릭터 영역 연출(아직 사이트에 안 올림, 대표 확인 대기)**: 히어로 `.portrait` 자리만 바꾸는 방식. 캐릭터가 0.8초 페이드인(첫 화면 지연 없음) → 뒤쪽 차트가 켜지며 -38°에서 0°로 돌아 제자리(3.2초) → 4초 안에 끝, 계속 움직이지 않음(정지 버튼 불필요, `prefers-reduced-motion`이면 완성 모습만). 차트가 캐릭터 뒤에만 있어 얼굴에 선이 안 비침(처음에 차트를 앞서 나오게 했더니 페이드 중 얼굴에 비쳐서 순서를 바꿈). 파일: `meridian_intro/hero/{character.webp 186KB, chart.svg 41KB, hero_anim.css}`(현재 히어로 jeongwol.jpg 148KB → +약 80KB). 실제 홈에 끼운 모습(휴대폰·PC)과 다시 재생 데모: https://claude.ai/artifact/De13ZBSJVkefuS5k6Vdsa5
- 대표가 "올려" 하면: `public/img/hero/`에 두 파일 복사, `build_home.py`의 `<figure class="portrait">`를 `.pa` 구조로 교체(`<div class="pa-wheel"><img src="/img/hero/chart.svg"></div><img class="pa-char" src="/img/hero/character.webp" fetchpriority="high">` + AI 안내), 연출 CSS를 홈 CSS에 추가. 이때 AI 안내 스타일은 `.pa .tagai`로 이미 정의됨
- 메리디안 인트로 MP4(릴스·클립용)와 사이트 연출은 별개: 영상은 `meridian_intro/out/video/`

### 10/2 밤: 홈 캐릭터 연출에 배경 추가 (대표: "배경은 기존처럼 이걸 은은하게라도 깔아줘야 허전하지 않을 거 같다", 업로드 `태양과_달의_천상_궤도.png`)
- 원본 보관: `samples/hero_bg_2026-10-02/sun_moon_sky_original.png`(1536x1024, 3.0MB). 사이트용 `meridian_intro/hero/sun_moon_bg.webp`(1000px, q60, 114KB)
- 배경 층 `.pa-bgw`/`.pa-bg`(CSS는 `meridian_intro/hero/hero_anim.css`에 통합): 배경 폭 = 캐릭터 상자의 156%, 해가 왼쪽 가장자리·달이 오른쪽 가장자리에 걸치고 구름이 아래에 오도록 정렬(기존 히어로 이미지 구도 재현), 불투명도 .5, 옆은 13% 구간 페이드·위/아래는 세로 페이드로 사각형 모서리가 안 보임, 상자 안에서만 잘려 PC에서 왼쪽 글자 칸을 덮지 않음(배경 왼쪽 677px > 글자 칸 오른쪽 637px)
- 처음 시안에서 배경 위쪽에 가로 줄(이미지 경계)이 보이고 상자 밖으로 번져 글자 칸과 겹칠 수 있어서, 가로·세로 페이드를 겹쳐 두 번 감싸는 방식으로 고침. 우리 차트(천간·지지 포함)는 그대로 앞에 두고 배경 안의 차트는 은은하게만 보임
- 이미지 합계 캐릭터 186KB + 차트 41KB + 배경 114KB = 약 341KB(현재 히어로 148KB 대비 약 +190KB)
- 확인 페이지(같은 주소) https://claude.ai/artifact/De13ZBSJVkefuS5k6Vdsa5 갱신: 다시 재생 데모 + 실제 홈에 끼운 휴대폰·PC 완료 상태. **아직 사이트에 안 올림 — 대표 "올려" 대기**
- "올려" 시 작업: `public/img/hero/`에 character.webp·chart.svg·sun_moon_bg.webp 복사 → `build_home.py`의 `<figure class="portrait">`를 `.pa` 구조(`.pa-bgw > .pa-bg > img`, `.pa-wheel > img`, `.pa-char`, AI 안내 figcaption)로 교체하고 `hero_anim.css`를 홈 CSS에 추가, 기존 jeongwol.jpg는 `.portrait` 규칙과 함께 정리. LCP 이미지는 캐릭터에 `fetchpriority="high"`, 배경은 `decoding="async"`·`loading="lazy"` 불필요(첫 화면). 배포 반영은 이 환경에서 zaoseon.com 접속이 막혀 직접 확인 불가 → 대표 확인 요청

### 10/2 밤: 정정 — 배경 이미지는 이미 저장소에 있었음 (대표: "이 이미지 이미 저장소에 있는데 또 뭔소리냐")
- 업로드한 `태양과_달의_천상_궤도.png`는 **`sns-images/characters/cut/bg_sunmoon.jpg`(900x600)와 같은 그림**(비교 차이 0.4, 캐러셀 슬라이드 배경으로 이미 쓰는 파일). 새 자료로 취급해 `samples/hero_bg_2026-10-02/`에 3MB 원본을 중복 저장한 것은 실수 → **삭제함**
- 홈 연출용 `meridian_intro/hero/sun_moon_bg.webp`는 이제 저장소의 `characters/cut/bg_sunmoon.jpg`에서 만듦(900px, 약 90KB대). 연출 모양은 그대로
- 규칙: **대표가 이미지를 주면 먼저 두 저장소(`sns-images`, `zaoseon-site`)에서 같은 그림이 있는지 비교한 뒤** 새 자료일 때만 보관한다. 이미 있으면 기존 파일 경로를 쓰고 새로 저장하지 않는다

### 10/2 밤: 홈 히어로 버튼 길이 수정 (대표: "갑자기 신년감정서 버튼 크기는 왜 저렇게 길어졌는데")
- 원인: 얼리버드 문구를 버튼 아래로 옮기려고 만든 `.rep` 묶음에 `flex:1 1 300px`/`width:100%`를 줘서 감정서 버튼이 칸 폭만큼 늘어났고(태블릿 525px), 휴대폰은 두 버튼을 칸 가득(346px)으로 쌓았음 + 공유 규칙 `.btns a{flex:1 1 140px}`가 무료 버튼도 늘림
- 수정(커밋은 zaoseon-site): `.hero .rep{flex:0 0 auto}`, `.rep .btn{width:auto}`, 무료 버튼도 `flex:0 0 auto`(좌우 28px), 휴대폰은 `align-items:flex-start`로 알약 크기 그대로 쌓기. 측정: 320·390·768·1280px 모두 무료 189px, 감정서 257px(종료 후 197px), 문구는 감정서 버튼 폭에 맞춰 가운데, 가로 넘침 없음
- 교훈: 버튼 레이아웃을 바꿀 때는 해당 칸이 아니라 **다섯 화면 폭 모두에서 버튼 폭을 측정**한 뒤 올린다(이번엔 PC 폭만 보고 올려서 태블릿·휴대폰에서 늘어난 것을 놓침)

### 10/2 밤: 홈 "상담가, 정월" 영역 + 떠 있는 금색 버튼 수정 (대표 스크린샷 요청 4건) — zaoseon-site main 푸시
- ①**소개 이미지 교체**: 기존 `jeongwol-face.jpg`(히어로 이미지 얼굴 자른 것) 대신 새로 만든 `public/img/jeongwol-about.jpg`(720x720, 51KB) — `characters/cut/v8_gesture.png`(네이비 재킷, 손짓으로 설명하는 상담가 컷)를 짙은 남색 배경(은은한 금빛 고리 둘·별)에 합성. 히어로(새 캐릭터 연출 대기 중)와 옷·머리가 다르게. 기존 jeongwol-face.jpg는 메일 템플릿 여섯 곳(coupon/paid/voucher/review/order/confirm)이 쓰므로 **삭제하지 않음**
- ②**AI 안내**: 이 영역은 "AI 생성 캐릭터"(짧게), 이미지 오른쪽 아래 모서리 10px 연한 글씨(60%, 배경 없음, 그림자만). 옆의 긴 안내 상자(※ 정월은 AI로 생성한 가상 캐릭터이며… 검수·보완해 완성)는 그대로. 히어로는 아직 "AI로 생성한 가상의 캐릭터입니다"(연한 글씨) — 같이 줄일지 대표 확인 필요
- ③**노란 글씨 "정월 · 자오선의 상담가" 삭제**(`.who` 줄과 CSS)
- ④**떠 있는 금색 버튼**(오른쪽 아래, 위로 버튼 위): 아이콘(문서 그림)을 빼고 글자 "감정서 신청", 글자 10.5px→16px·굵게, 원형 52px → 알약 모양(높이 48px). `tools/products_ui.py`의 TOTOP/CSS를 고쳐 전 페이지 빌드(build_home/2027/ask/ilgan/pages/blog) 재실행 → fabbuy가 있는 35개 페이지 모두 새 모양, 옛 마크업 0
- 점검: 소개 이미지가 처음 `width/height` 표기를 720으로 넣어 세로로 늘어났음 → 360 표기 + `.jw figure img{aspect-ratio:1/1;height:auto}`로 고침(휴대폰 276·346px, 태블릿·PC 360px 모두 정사각형 확인). 320·390·820·1280px 가로 넘침 없음, 오류 없음, 위로 버튼과 겹치지 않음(휴대폰: 금색 버튼 y718~766, 위로 776~828)
- 한계: zaoseon.com 접속이 이 환경에서 막혀 실제 사이트 반영은 확인 못 함. 푸시는 성공(원격 main 일치). 로컬 서버에서 빌드 결과로 확인

### 10/2 밤: 홈 상품 카드 — 모두 같은 테두리 + 배지 (대표: "신년감정서에만 테두리가 있는데 다른 상품들도 테두리 다 쳐주고, 차라리 뱃지로 안내해. 추천·New·Best·인기 같은 것")
- zaoseon-site main 푸시(`tools/products_ui.py` CSS·SHOP_HTML, `public/index.html`). 모든 카드 테두리 `1px rgba(201,164,95,.5)`(금색 50%), 호버 시 금색·1px 위로. 신년만 금색이던 `.shopc.ny` 규칙 삭제
- 배지(카드 오른쪽 위 알약): **신년 감정서=추천**(금색), **연애·궁합 / 재물·사업 / 정월에게 묻다=NEW**(은청색). NEW는 `data-until="2026-10-31"`이 지나면 스크립트가 자동으로 숨김(11/2로 가정해 시험: 추천은 보임, NEW 3개 숨김)
- **BEST·인기는 일부러 안 씀**: 판매 수치가 없는 상태에서 쓰면 근거 없는 표시(표시·광고 공정화 문제)가 될 수 있음. 주문이 쌓이면 `.bdg` 클래스 `rec`/`new` 옆에 `best`를 추가해 근거(예: 최근 30일 주문 1위)와 함께 바꿀 것. 모든 상품이 10/1 출시라 NEW 3개는 약 한 달 한정
- 확인: 320·390·1280px 가로 넘침 없음, 오류 없음, 배지가 긴 소제목과 겹치지 않게 `small{padding-right:58px}`. 이전에 흐리게 보이던 "재물·사업" 제목은 스크린샷 시점의 호버/포커스 상태로 보이며 코드상 색 차이 없음
- 한계: zaoseon.com 접속 불가로 실제 반영은 대표 확인 필요(푸시 일치 확인)

### 10/2 밤: 사주 사이트 벤치마킹 + 무료 결과 → 유료 연결 카드 (대표: "돈 쓸 사람들에게 어필이 안 된다, 잘 나가는 사주 사이트 벤치마킹 좀 하라고")
- 정리 페이지(출처 포함): https://claude.ai/artifact/AmLyAiSu5zxTLRJjFTwvNz . 직접 열어 본 곳: 명리닷컴(saju.myungri.com: 제목 바로 아래 생년월일 폼, "첫 풀이 무료", 14장 목차+장마다 한 줄 약속, "가려진 풀이" 잠금, 결과 7일 보관, 추가 질문 3회, 카톡·채널톡), 고려사주(kfortunelab.com: 풀이권 1,900원부터, "무료로 먼저 보기", 명리 원전 근거 표기, 환불 규정 노출), 사주플러스, 간지사주(2027 신년 19,900원, 멤버십 50%), 크몽 판매자 6곳(PDF 신년운세 20,000~40,000원대, 후기 516개/741건 판매 등), 점신(1900만)·포스텔러(900만, 200쪽 이상)는 앱 소개로만
- 결론: **값이 문제가 아님**(우리 14,900원(정가 19,000원)부터는 비슷하거나 쌈). 문제는 ①첫 화면이 이야기 중심 ②무료→유료 연결 약함 ③홈에 후기·환불·샘플 0회 ④숫자 증거 없음 ⑤입력이 첫 화면에 없음
- **올린 것(zaoseon-site 942e36ff)**: 무료 풀이 결과 아래 연결 카드 `.bridge`(tools/home_tool_markup.html·css): 감정서에 들어 있는 것 4가지(월별 언제 움직일지·큰 결정 달·돈/일/사람/컨디션 리듬과 행동·근거 부록 PDF), 12개월 잠금 칩, 정가 취소선+14,900원부터(+10월 얼리버드·선착순 50명, 종료 후 `.rg`로 19,000원부터), 버튼 "샘플 보고 2027 감정서 신청하기"(`gcEvent free-ny-eb`), 신뢰 문구는 **기존 정책 그대로**("결제 전 샘플 확인 / 제작 시작 전 전액 환불 / 영업일 2~4일 안에 이메일로 PDF"; 정책: 제작은 결제 확인 3시간 뒤 시작, 무통장 2시간). 기존 금색 단순 버튼 대체. 320px에서 팔로우 버튼(.sb)이 가로 넘침하던 기존 문제도 수정. 시험: 320·390·1280px, 얼리버드 진행/종료 둘 다, 가로 넘침·오류 없음
- 남은 제안(대표 결정 대기, 우선순위): ①홈 첫 화면 문구를 이익 중심으로(브랜드 말투 변경이라 확인 필요) ②홈에 샘플 미리보기+환불·발송 한 줄 ③홈 첫 화면에 생년월일 입력 ④실제 후기 5개 모이면 평점·후기 노출(그 전엔 후기 칸 만들지 않음) ⑤감정서 12장 각 장 "내게 뭐가 달라지는지" 한 줄
- 일부러 안 함: 근거 없는 이용자 수·BEST·인기, "소름 돋는 정확도" 같은 과장, 가격 인하
- 한계: 경쟁 사이트 방문자·전환율은 알 수 없음(화면 구조와 공개 가격·후기만 읽음), 점신·포스텔러 유료 결제 화면은 못 봄, 실제 사이트 반영은 접속 불가로 확인 못 함, 효과는 가설 → 무료 결과→감정서 클릭(`free-ny-eb`)을 이전과 비교

### 10/2 밤: 떠 있는 금색 버튼 정정 (대표: "똑같이 동그라미로 하고 문서 아이콘 빼고 글자를 키우고 볼드로 넣으라니까")
- 요청은 **모양은 그대로 동그라미, 아이콘만 빼고, 글자를 "감정서 신청"으로 키우고 굵게**였는데, 제가 앞서 멋대로 **알약 모양**으로 바꿨음(실수). 지시받지 않은 모양 변경은 하지 말 것
- 정정(zaoseon-site, `tools/products_ui.py`, 35개 페이지 재빌드): 동그라미 52×52px 그대로(위로 버튼과 같은 크기·오른쪽 정렬·간격 10px), 아이콘 없음, 글자 "감정서<br>신청" 두 줄, 14px / 굵기 800(원래 10.5px). 시험: 휴대폰·320px·PC·일간 페이지에서 크기 52, 반지름 50%, 글자 상자 39×32px가 원 안에 들어감, 오류 없음
- 한계: zaoseon.com 접속 불가로 실제 반영은 대표 확인 필요(푸시 일치 확인)

### 10/2 밤: 벤치마킹대로 홈 개편 (대표: "벤치마킹 한대로 진행해") — zaoseon-site 푸시
- **①첫 문구 이익 중심**: h1 "2027년, 언제 움직이고 언제 쉴지 월별로 알려 드려요" / 설명 "여섯 운명학이 같은 곳을 가리키는 지점부터 읽어요. 이직·이사·창업처럼 큰 결정을 할 달과 조심할 달까지, 열두 달 타이밍을 상담가가 검수한 PDF 감정서로 보내 드려요."(기존 "동양과 서양의 하늘이 만나는 선에서, 당신을 읽어요"는 히어로에서 빠짐. 東西 장식·소개 영역은 그대로. 기존 문구가 필요하면 `tools/build_home.py` 백업 `/tmp` 아님 → git 이전 커밋 942e36ff·4d617461에서 복원)
- **③첫 화면 생년월일 입력**: 히어로에 입력칸+"무료로 풀어 보기"(자동 띄어쓰기 1990 05 21) → 같은 페이지의 무료 풀이 폼에 값을 넘겨 제출, 결과로 스크롤. 잘못된 입력이면 무료 영역으로 이동해 오류 문구 표시(시험: 정상→병술(丙戌)일생 결과, 잘못된 값→오류). 기존 "무료로 내 기운 보기" 버튼은 입력칸으로 대체, 신년 감정서 버튼(정가 취소선+14,900원부터)+얼리버드 문구는 그 아래. 이벤트 `hero-free`(입력 제출)
- **②샘플+신뢰 줄(상품 카드 아래, products_ui SHOP_HTML)**: 실제 샘플 3쪽(표지·3쪽 한눈에 보기·11쪽 컨디션 리듬, 이미지에 SAMPLE 표기) + "제작 시작 전에는 전액 환불 / 결제 후 영업일 2~4일 안에 이메일로 PDF / 상담가가 원국과 풀이를 검수"(기존 정책 그대로) + "샘플 더 보기 →". 이벤트 `home-sample`
- **④⑤후기**: 상품 카드 아래에 `.revsum` 자리 + 리포트와 같은 `review_show.js`·CSS 재사용 → **승인 후기가 3개 이상이면 자동으로 나타나고 그 전에는 안 보임**(0개 숨김, 3개 노출 시험). 거짓 후기·숫자 없음
- **⑥미완료**: 감정서 각 장 "내게 뭐가 달라지는지" 한 줄은 상품 구성(리포트 페이지의 "받게 되는 것")을 확인해 사실과 맞게 써야 해서 아직 안 함
- 시험: 320·390·820·1280px 가로 넘침 없음, 오류 없음. 한계: zaoseon.com 접속 불가로 실제 반영은 대표 확인 필요, 효과는 가설 → `hero-free`·`home-sample`·`free-ny-eb` 클릭 수를 비교

### 10/2 밤: 홈 휴대폰 넘침 수정 + 히어로 캐릭터 연출(인트로) 적용 (대표 휴대폰 캡처: 제목·설명·입력칸·버튼이 오른쪽으로 잘림. "조정해주고 인트로도 올려") — zaoseon-site 푸시
- **원인**: 히어로 제목 덩어리("2027년, 언제 움직이고")가 줄바꿈 금지(`.ch` inline-block)인데 격자 칸 `1fr`(=minmax(auto,1fr))이 그 폭만큼 늘어나, 칸 전체(설명·입력칸·버튼)가 화면 밖으로 밀려 잘림. 대표 폰은 글자가 크게 나오는 설정이라 덩어리가 더 넓어져 드러남. **내 이전 시험은 제목 글꼴(CDN)이 막혀 대체 글꼴로 돌아서 못 잡았음**
- **수정(`tools/build_home.py`)**: 히어로 격자 `minmax(0,1fr)`(PC는 `minmax(0,1.05fr) minmax(0,.95fr)`)+`.hero .copy{min-width:0}`, 제목 덩어리 `max-width:100%; white-space:normal; word-break:keep-all`(넘치면 띄어쓰기에서 줄바꿈), 제목 최소 글자 32→28px(`clamp(28px,7.4vw,46px)`), 휴대폰에서 감정서 버튼·얼리버드 문구 줄바꿈 허용(`white-space:normal`)
- **시험 방법(앞으로도 사용)**: `/tmp/NotoSerifKR-var.ttf`(google/fonts, 22MB)를 `@font-face`로 주입해 실제 제목 글꼴로 측정 + 히어로 글자를 1.0/1.2/1.35/1.5배로 키워 폰 글자 확대를 흉내. 폭 320·340·360·375·390·412·430·520·768·1280px × 확대 → **넘침 0건**
- **히어로 캐릭터 연출 적용**: `public/img/hero/{character.webp 191KB, chart.svg 43KB, sun_moon_bg.webp 97KB}`(합 331KB, 기존 jeongwol.jpg 152KB 대비 +180KB, jeongwol.jpg는 홈에서 더 안 씀·파일은 보존), `.pa` 구조+`hero_anim.css`(CSS 인라인). 캐릭터 0.8초 페이드인 → 차트 켜지며 -38°→0° → 4초 안에 끝, 계속 움직이지 않음. 시험: t=100ms 캐릭터 0.2/차트 0/배경 .07, 1.5초 캐릭터 1/차트 .72/배경 .5, 4.5초 차트 .95(끝 상태 유지), 동작 줄이기 설정이면 애니메이션 0개·완성 모습. 320·390·820·1280px 가로 넘침 없음
- **AI 안내**: 히어로도 "AI 생성 캐릭터"(짧게, 이미지 오른쪽 아래 모서리 연한 글씨)로 통일(상담가 영역과 같게). 긴 문구가 필요하면 `.pa .tagai` 텍스트만 되돌리면 됨
- 한계: zaoseon.com 접속 불가로 실제 반영은 대표 확인 필요(대표 폰에서 캡처가 오는 것으로 보아 직전 배포는 반영됨)

### 10/2 밤: 대표 휴대폰 캡처 8장 반영 (히어로 문구·작은 글씨·간격·정오 줄바꿈·버튼 위치·가격 줄) — zaoseon-site 푸시
- **히어로**: 기존 문구 "동양과 서양의 하늘이 만나는 선에서, 당신을 읽어요"를 h1로 복원(대표: "히어로문구는 있는 게 좋을 거 같음"). 이익 문장 "2027년, 언제 움직이고 언제 쉴지 / 월별로 알려 드려요."는 그 아래 **굵은 첫 줄**(`.lb` 19px/800, PC 22px)로, 이어서 설명 한 문단. 입력칸·"무료로 풀어 보기"·감정서 버튼은 그대로
- **작은 글씨 키움**: "가입 없이 1초"(금색 굵게)+"사주×별자리×숫자로 보는 내 태어난 날 기운"(15.5px/600, 휴대폰은 두 줄로 나눠 점이 줄 앞에 안 남게), 얼리버드 문구 15px/700 금색, 무료 풀이 안내 `.note` 12.5→14.5px, `.limits` 13→14px, `.mapnote` 13.5→14.5px, "태어난 날 첫 글자 10가지 모아 보기 →" 16.5px/800, 상품 카드 소제목 12.5→13.5px/700
- **간격**: `section.s` 72→44px(PC 60px), `.pblock` 48→24px(PC 36px), `.sub` 아래 30→20px, h2 아래 14→10px, 홈 `#report .phero` gap 22px(리포트 페이지는 그대로). 섹션 사이 실제 빈 칸 190~230px → 89~104px(측정)
- **정오 문장**: "자오선은 하늘을 남북으로 가르는 선이고, / 해가 이 선을 지나는 순간이 / 바로 정오(正午)예요." — `<span class="nb">`(줄바꿈 금지)+`<br>`. 실제 렌더 줄 내용으로 확인(자동 문장 나눔 `textfix.py`가 이음말에서 쪼개던 것을 막음)
- **감정서 버튼**: 대표 "신년감정서 버튼 너무 오른쪽으로 치우쳐져 있음" — 어느 버튼인지 특정 못 해 두 곳 조치: ①히어로 신년 감정서 버튼과 얼리버드 문구를 왼쪽 정렬(`.rep{align-items:flex-start}`, 글자를 키우자 문구가 버튼보다 넓어져 버튼이 가운데로 밀려 보일 수 있었음) ②떠 있는 "감정서 신청" 원·위로 버튼의 오른쪽 여백 16→24px(콘텐츠 오른쪽 여백과 맞춤). 그래도 다른 버튼이면 캡처로 확인
- **가격 줄 어긋남**: "던지기는 무료 · 풀이 15,000원부터"와 신년 가격 줄을 `inline-flex; align-items:baseline`으로 기준선 정렬(측정: 라벨 아래 4484 / 숫자 아래 4485px), "부터" 앞 틈 보정(`b{margin-right:-4px}`)
- 시험: 320·360·375·390·412·430·768·1280px × 글자 확대 1.0/1.2/1.35배 — 화면 전체 폭 넘침 0(해달 배경 그림은 영역 안에서 잘림), 오류 없음. 한계: zaoseon.com 접속 불가로 실제 반영은 대표 확인 필요

### 10/2 밤: 대표 PDF 주석(프레젠테이션1.pdf, PC 화면 캡처 14장) 전체 반영 — zaoseon-site 푸시(4c83ee50)
- **사이트 전반 글자 키움(자동)**: `tools/gen_readability.py`가 빌드된 10개 페이지를 PC(1280)·휴대폰(390)으로 열어 글자 크기를 정한 요소를 찾고, 16.9px 미만이면 한 단계(PC 12→14.5, 13~13.5→15.5, 14~14.5→16, 15~15.5→17, 16~16.5→17.5 / 휴대폰은 한 단계 작게) 키운 규칙 117개를 `tools/readability_gen.css`로 생성. **다시 생성할 때는 반드시 `ZS_NO_RD=1`로 모든 build_*.py를 돌린 뒤 실행**(이미 키운 페이지를 읽으면 이중으로 커짐). 주입은 `tools/textfix.py`의 `_readability()`가 모든 페이지 `</head>` 앞에 한다(35개 공개 페이지; 404·admin·naver·mail 제외)
- **손으로 쓴 규칙** `tools/readability_manual.css`: 선택자 앞에 `html body `를 자동으로 붙여(`_pfx`) 자동 규칙보다 항상 이김. **주의: 이 파일과 JS에 블로그 금지어(엔진·리포트·6체계·—)를 쓰면 build_blog가 막힘**(실제로 주석의 "리포트" 때문에 한 번 막혔음)
- 항목별: ①메뉴 17.5px/700(휴대폰 15·14·13px 단계) ②히어로 東西 15→34px(휴대폰 27px) ③히어로 신년 감정서 버튼은 입력칸과 같은 폭(470px)·18.5px·가운데 정렬, 얼리버드 문구 16.5px 가운데 ④무료 영역 "태어난 날 첫 글자 10가지 모아 보기 →" 19.5px/800 ⑤섹션 간격 PC 46px·휴대폰 34px, `.pblock` 30/22px ⑥배지(추천·NEW) 높이 28px 글자 정중앙, 상품 태그(.ptag) 16px ⑦홈 샘플 안내 줄 둘째 줄 글자 시작 맞춤(hanging indent) ⑧정오 문장: PC는 "선이고," 뒤 줄바꿈, 휴대폰은 "순간이" 뒤(`br.pcbr`/`br.mobr`) ⑨상담가 영역 PC에서 이미지 높이를 글 영역에 맞춤(cover) ⑩상품 소개: 이름 줄 18px, 가격 줄(숫자 28px+부터 19px, 틈 2px), 얼리버드 혜택 상자 17.5px 위치는 CTA 줄 아래 ⑪감정서 소개 페이지 패키지 선택·가격·주문하기 바 가운데 정렬(칩 16px, 가격 27px, 버튼 19.5px) ⑫샘플 이미지 `.strip img` 클릭 확대(`tools/readability.js`, ESC·바깥 클릭으로 닫기, 모든 상품·정월에게 묻다 동일) 아래 설명 가운데 17px ⑬가격 카드(.pcard) 높이 같게(flex, 버튼 아래 맞춤; 정월에게 묻다 두 카드 513×215) ⑭2027: "…가진 것을 익히고 / 실속을 챙기는 흐름이 강해요." 줄바꿈, 띠별 카드 글자 16px·이름 18px
- **정월에게 묻다(/ask) 구조 변경**: 위에서부터 제목·한 줄 설명·받는 질문 → **"주역과 육효, 이렇게 읽어요" 설명 카드 6개**(주역·효와 효사·육효점·변하는 효/바뀌는 괘·오행과 육친·정월은 이렇게 답해요 + 몽괘 "初筮告 再三瀆" 한 줄) → 버튼 "질문하러 가기"/"샘플 보기" → 질문 폼(`#toss`)은 **숨김**, "질문하러 가기"(또는 `#toss` 주소·이용권 `zsvc`·진행 중인 던지기 상태)일 때 열림. 폼 마지막 버튼 "질문을 정했어요"→**"동전 던지러 가기"**. 대표 요청 "효시"는 효사(爻辭)로 해석. 설명 문구는 대표가 확인 필요(주역 용어 정확성)
- 시험: 12개 페이지 × 8개 폭(320~1280px) 가로 넘침 0 (처음에 ask 320px에서 설명 카드가 넘쳐 `minmax(0,1fr)`+`overflow-wrap:anywhere`로 고침, 블로그 목록은 원래부터 휴대폰에서 넘치던 것을 `[style*=inline-block]{max-width:100%}`로 함께 고침). 확대 열림·ESC 닫힘, `/ask/`·`#toss` 열림 동작 확인
- 한계: 대표 폰 실제 화면 미확인(접속 불가), 일부 문구·크기는 대표 눈으로 최종 확인 필요. 본문 크기 기준을 더 키울 때는 `gen_readability.py`의 `bump()` 표를 고치고 위 절차로 재생성

### 10/2 밤: 대표 2차 지시 — "본문 글자 더 키우고, 볼드 필요 없음, 다 흰색, 캡처한 곳만 말고 사이트 전체, 남는 간격 전체 조정" — zaoseon-site 푸시
- **글자 크기(2차)**: `tools/gen_readability.py` 크기표(`bump()`)를 올림 — PC 본문 20px(12.5→16.5, 13.5→17.5, 14.5→18, 15.5→19, 16.5→19.5, 17.5→20), 휴대폰 18.5px. 버튼·입력칸·내비·배지는 상한(PC 17.5 / 휴대폰 16.5). 18.5px 이상(제목)은 안 건드림. **규칙 150개**(`readability_gen.css`)
- **생성 방식을 고친 이유(실수 3번 잡음)**: ①이름 없는 span·b를 부모로 올릴 때 크기가 다르면 올리지 않음(상품 카드 설명이 14px로 남던 것) ②`div.in p` 같은 넓은 태그 선택자가 `p.lead`보다 우선해서 히어로 설명이 16.5px로 줄던 것 → 이름 없는 태그 선택자는 `:where()`로 우선순위 0 ③넓은 규칙이 큰 글자를 줄이던 것(상담가 인용 23px→16.5px) → 모든 값을 `font-size:max(Xpx,1em)!important`로 냄(부모 크기보다 작아지지 않음). 다시 생성할 때는 `ZS_NO_RD=1`로 모든 build를 돌린 뒤 `python3 tools/gen_readability.py`
- **색**: `readability_manual.css`에서 `:root{--paper:#fff;--dim:#fff}`(+`[data-theme=dark]`)로 본문·보조 글자를 모두 흰색. 금색(강조·링크·라벨)·버튼 위 검은 글씨·배지는 그대로. 푸터는 `#686357` 12px → 흰색 15.5px, `.say figcaption` 9.5px → 14px, 얼리버드 상자 글씨 흰색. 블로그·첫 글자 페이지는 밝은 모드에서도 어두운 배경이라(실측: 밝은 모드 열어도 배경 rgb(16,19,28), 글자 흰색) 문제 없음. 측정: 히어로 설명 20px/흰색, 무료 영역 설명 19.5px, 소개 문단 19.5px, 상품 카드 설명 19px, 상담가 인용 23px(유지)
- **간격**: 먼저 `/tmp/gaps.py`(빈 칸 측정기: 내용 사이 N px 넘는 빈 칸을 요소 이름과 함께 나열)로 전체를 측정 — 홈 PC에서 72px 넘는 빈 칸 10곳·합계 1041px(최대 131px) → 5곳·355px(최대 75px). 규칙: `section.s` 26px(휴대폰 19px), `.pblock` 20px(14px), 섹션·블록 마지막 요소 아래 여백 0·첫 요소 위 여백 0, 히어로는 글 칸을 그림 높이의 가운데에(`align-items:center`)·아래 여백 0, 푸터 위 여백 18px, 2027 머리 영역·제목 위 여백 축소. 감정서 소개 페이지의 "받게 되는 것" 위 200px대는 달라붙는 패키지 바(sticky) 때문에 측정에 잡히는 착시(화면으로는 정상)
- **그 밖에**: 히어로 굵은 첫 줄 25px(본문보다 크게), 안내 줄은 두 줄 고정, 휴대폰 감정서 버튼 16.5px로 줄바꿈 방지, 홈 상품 카드 영역 폭 720→940px(글자가 커져 카드가 좁아지던 것)
- 시험: 전체 페이지 유형 × 폭 4~8개 가로 넘침 0(긴 시험 한 번이 브라우저 드라이버 오류로 끊겨 3~4개씩 나눠 재시험). 한계: 대표 폰 실화면 미확인, zaoseon.com 접속 불가로 반영 여부 직접 확인 불가

### 10/2 밤: 대표 3차 지시 — "버튼 안 글자·강조할 것은 크게 굵게, 로고도 굵게, 왜 글자를 작게 만드냐" — zaoseon-site 푸시
- **원칙(앞으로 모든 산출물에 적용)**: 대표는 글자가 작다는 지적을 이번 세션에서 5번 했음. 사이트·확인 페이지·문서를 만들 때 **본문 ≥ 20px(PC)/18.5px(휴대폰), 버튼·칩 글자 ≥ 22px/19px 굵게(800), 강조할 것(가격·혜택·핵심 문장)은 더 크게+굵게**를 처음부터 쓴다. 내가 만드는 확인용 페이지(artifact)도 13~15px 표를 쓰지 말 것
- 로고 30px/900(휴대폰 22px, 320px 19px). 버튼류 `.btn/.pbtn/.go/.hb a/.hform button/a.sgo/a.bgo/a.ilgan/.ig-pair a` 22px/800(휴대폰 19px), `.pbtn.more` 20px, 칩 `.pch/.thsel` 18.5~19px/800, 질문 종류·질문 수 칩 19px, `summary`(FAQ) 21px/800
- 히어로 신년 감정서 버튼 안: 이름 25px/800, 정가(취소선) 22px, 얼리버드가 30px/900(휴대폰 20/17/23px), 얼리버드 문구 20px/800. 홈 상품 카드 가격 24px/800 금색(정가는 흰색 취소선 19px), `.pn` 18px/800, 배지 16px/900·높이 32px, 태그 18px/800, 상단 띠 17.5px(금액·신청하기 800), 떠 있는 감정서 신청/위로 버튼 66px·글자 17px/900
- **우선순위 사고**: 수동 규칙은 `:root:root body …`로 주입(textfix `_pfx`)해 자동 규칙(`a.btn.p` 같은 (0,2,1))보다 항상 이김. 처음엔 `html body`라서 `a.btn.p`·`a.pbtn.pr`가 19px로 남았음(버튼 스캐너 `/tmp/btns.py`로 발견)
- **고친 부작용**: ①버튼이 커져 히어로 입력칸 안내 글자("생년월일 8자리 · 1990 05 21")가 잘림 → 안내 문구를 "생년월일 1990 05 21"로 줄이고 입력칸 폭 확보(PC 288px·글자 186px), 휴대폰은 입력칸·버튼을 세로 전체 폭으로. 중간에 휴대폰에서 `flex:1 1 230px`가 세로 방향이라 입력칸이 230px 높이로 커진 것을 스크린샷으로 잡아 고침 ②로고가 커져 390px 헤더 메뉴가 7px 넘침 → 430px 이하에서 로고 22px·메뉴 간격 축소
- 시험: 페이지 유형 × 폭 4~6개 가로 넘침 0. 한계: 대표 폰 실화면 미확인, 반영 여부 직접 확인 불가
- 질문 남김: 감정서 PDF(상품) 본문 글자도 키울지 대표 확인 필요(이번 지시의 "문서"가 PDF 포함인지 불명확, 임의로 안 건드림)

### 10/2 밤: 샘플 분량 실측 + 샘플 안내 문구 (대표: "샘플을 키워 보니 양이 너무 작다. 실제 감정서가 저렇게 허술한 건 아니지? 샘플이라 구성만 참고하라고, 실제로 진행하면 내용이 추가된다고 안내해줘") — zaoseon-site 푸시
- **실측(엔진으로 샘플 PDF를 직접 렌더, weasyprint·pymupdf 설치 후)**: 신년 감정서 STANDARD 17쪽·한글 4,960자 / DELUXE 18쪽·5,410자 / PREMIUM 20쪽·5,856자(쪽당 약 290자, 쪽별 41~506자). 연애·궁합 샘플(PREMIUM) 14쪽·4,013자(쪽당 287자). 정월에게 묻다(한 질문) 9쪽·2,635자(쪽당 293자). 재물·사업은 저장소에 샘플 원고가 없어 측정 못 함. 사이트 샘플 이미지 5장은 **엔진 샘플 PDF의 실제 쪽**(신년: 3·4·7·12쪽과 부록)이고 모든 패키지에 공통인 쪽(쪽별 글자 수가 S·D·P 동일)
- **결론(대표에게 그대로 보고)**: 샘플은 줄인 것이 아니라 **실제 감정서와 같은 엔진·같은 분량**이다. 그래서 "실제로 진행하면 내용이 추가된다"는 문구는 **사실이 아니라 넣지 않았다**(표시·광고 문제, 환불 분쟁 위험). 추가되는 것은 DELUXE의 "궁금한 점 답변·2028 미리보기"(1쪽), PREMIUM의 "함께하는 분의 2027년"(2쪽)뿐. 샘플 문장은 손으로 쓴 것(엔진 `render_ask_sample.py` 머리말: "문장은 샘플용으로 손으로 쓴 것")이고 실제 주문 원고는 주문마다 작성하는데, 힌트 구조가 같아 분량도 샘플 수준이 된다
- **시장 비교(앞선 벤치마킹)**: 크몽 PDF 신년운세는 10쪽 안팎(20,000원)~100쪽(33,000원, 질문 무제한), 포스텔러는 "200쪽 이상" 홍보. 우리는 글 분량이 가볍다 → **분량 확대는 상품 결정사항(대표 판단 대기)**. 방향 제안: 쪽당 글자 수를 늘리는 쪽보다 장별 "왜 그렇게 읽었는지" 근거 문단·월별 풀이 깊이·상황별 선택지를 늘리고, 표현가이드 11번("반복으로 분량 채우지 않기")을 지킬 것
- **올린 것**: ①샘플 위 안내 상자(`.snote`): 가상 인물 예시 / 전체 N쪽 중 몇 쪽만 / 실제는 주문하신 분의 생년월일시로 새로 계산 / (신년) DELUXE부터 궁금한 점 답변 쪽, PREMIUM에 함께하는 분의 쪽이 더해짐. 상품별 문구 `products_ui.SAMPLE_NOTE`(NY·LV·MB), 정월에게 묻다는 `build_ask.py`. 홈 샘플 상자에도 한 줄 ②샘플 쪽을 누르면 **1240px 고해상도**로 확대(`public/img/hi/` 14장 1.6MB, `tools/gen_sample_hires.py`가 썸네일과 같은 쪽을 PDF에서 찾아 생성). 연애궁합 `lv-p04`는 맞는 쪽을 못 찾아(이전 판 샘플) 썸네일 그대로, 재물·사업은 샘플 원고가 없어 썸네일 그대로
- 시험: 감정서 소개·정월에게 묻다·홈 320~1280px 가로 넘침 0, 확대 이미지 실제 폭 1240px 확인. 한계: 반영 여부 직접 확인 불가

### 10/2 밤: 정월에게 묻다 위쪽 가운데 정렬 (대표 캡처: "여기도 중앙 정렬 해줘") — zaoseon-site 푸시
- 가운데 정렬 대상: 제목 h1·한 줄 설명·"주역 육효점 · 받는 질문" 줄, "주역과 육효, 이렇게 읽어요" 제목, 설명 카드 6장(한자 아이콘 위·제목·본문 모두 가운데, 카드는 세로 한 칸 폭 516px), 몽괘 안내 글, "질문하러 가기/샘플 보기" 버튼(가운데 오차 0). 이전엔 카드가 한자 왼쪽·글 오른쪽 배치였음
- 시도했다가 되돌린 것: PC에서 카드를 2열로 두면 카드 폭이 약 260px로 좁아져 가운데 정렬 글줄이 4~7글자씩 끊겨 보여 1열로 유지(1열 폭 516px)
- 대표가 가리킨 곳 외에 같은 위쪽 영역 전체를 함께 맞춤(제목만 왼쪽이면 어긋나 보여서). 아래 "받게 되는 것"·가격·샘플 영역은 지금 모양 그대로(왼쪽 정렬 목록과 가운데 정렬 제목이 섞임: 대표가 원하면 같이 정리). 320~1280px 가로 넘침 0. 반영 여부 직접 확인 불가

### 10/2 밤: 네이버 크리에이터 비즈니스 스쿨 강의 분석자료(SOP) 대조 (대표 제공 문서, 별도 지시 없음 → 대조·적용안 작성) — 코드 변경 없음, 문서만
- 문서: zaoseon-site `docs/naver_sop_apply_2026-10-02.md`(SOP 27절 개요 + 대조 + 프롬프트 2종 + 콘텐츠 카드 칸 + 진행 순서). 확인 페이지(글자 20px, 복사 버튼): https://claude.ai/artifact/1MrNkbtpMR57QtSNRfddx3 . SOP 원문은 대표가 대화에 붙인 글이라 파일로 받지 않았고 저장소에는 개요만 보관(전문 필요하면 대표에게 다시 받을 것)
- 판정: SOP 뼈대는 우리 운영과 대부분 일치. **블로그 구조는 이미 따름**(글 안에 '오해·사실은' 사이트 7/12·네이버 7/8, 사례 5/12·8/8, 확인할 것 7/12·2/8, 무료·감정서 안내 11/12·8/8 — 키워드로 센 대략치). **큰 차이 2개**: ①네이버 클립 8개는 일간 카드 영상 재사용이라 블로그 글에서 파생되지 않음(영상 끝 문구는 "블로그에서 내 기운 확인") ②글·클립 클릭이 주문까지 측정되지 않음(대표가 조회·좋아요·댓글 숫자만 선택 입력). 부분: '일간별 성격 총정리'는 SOP의 나쁜 예(허브 글로 두고 질문형 글 파생), 네이버 원고 확인할 것 2/8, 썸네일 문구가 제목 반복인지 점검 필요, 업로드 전 체크리스트 없음
- 그대로 안 쓰는 것: 주 3글+9클립 권장량(우리는 네이버 글 주 5→7편이라 넘침 → 성과 좋은 글 주 2편에만 클립 3종), 30초 고정(근거 수치 없는 2차 자료 → 12초판과 30초판 1개를 시험해 시청 완료율로 결정, 네이버 클립 길이 규정은 확인 못 함), 예시 문장(표현가이드·금지어 우선), AI 표시('AI 활용') 계속 켬
- 진행 순서(대표 확인 대기, 질문 2개: 12초 먼저+30초 1개 비교 / 클립 3종은 주 2편부터): 1단계 블로그 초안 프롬프트(`tools/seo/daily.py` KOS_SEO_BLOG_DRAFT_V1 → V2, 네이버 원고 규칙)에 첫 150자 결론·확인할 것 3개·질문형 제목·썸네일 문구 3개 추가(**API 키 없어 이 환경에서 시험 불가** → 반영 후 첫 초안을 같이 확인) 2단계 클립 3종 대본+12초판 렌더(`reel_plan`/`reel_v2` 사용), 30초판 1개 3단계 콘텐츠 ID(`JAOSUN-날짜-주제-번호-CLIP1~3`)를 클립 설명 링크 `utm_campaign`에 넣고 상황판 클립·글 칸에 조회·시청 완료율·프로필 이동·링크 클릭 입력 칸 추가(GoatCounter가 utm_campaign을 캠페인으로 가르는지는 적용 때 확인)
- 현재 전략과의 관계: STRATEGY.md 1-1은 "1단계 목표는 팔로워·참여, 매출 기대 안 함"인데 대표는 오늘 "돈을 벌어야 한다"고 함 → 측정 칸(주문까지)을 먼저 넣는 3단계가 두 목표 모두에 도움

### 10/2 밤: 네이버 SOP 1·2단계 진행 (대표 "진행해" + 첫 답변 자료 추가) — sns-images·zaoseon-site 푸시
- **대표가 추가로 준 첫 답변(공식 강의 목록 해석)**: 네이버 비즈니스 스쿨 콘텐츠 과정 12개 중 공개 인덱스로 확인된 것은 9개 목록+일부 상세 커리큘럼이고 12개 영상 자체는 못 들었다고 스스로 밝힘 → **영상 내용이 아니라 재구성**. 새로 얻은 것: 블로그 1,500~2,500자 권장(우리 사이트 글은 3,000~4,500자, 네이버 원고 평균 약 1,660자), 클립 2~4개 파생, 블로그 제목은 검색어/클립 제목은 멈출 이유(역할 분리), 10개 검사표, 애드포스트는 부가 수익. **"정보 태그"가 해시태그인지 앱의 구조화 정보 태그인지는 근거 없음 → 대표 앱 업로드 화면에서 확인 필요**
- **정정**: 앞 보고의 "네이버 원고 확인할 것 2/8"은 키워드 정규식 과소집계. n26~n33 8편 모두 "이번에 해 볼 것 3가지"가 이미 있음(글 구조 차이는 더 작음)
- **1단계(완료·푸시)**: ①`zaoseon-site tools/seo/daily.py` SYSTEM → PROMPT_VERSION **V2**(첫 150자 결론, "## 흔한 오해", "## 이렇게 확인해 보세요" 3가지, 확인할 사실 주석에 썸네일 문구 후보 3개 줄, 한 글=질문 하나). 분량 3,000~4,500자는 유지(SEO). **API 키 없어 호출 시험 못 함, 문법만 확인** → 다음 자동 초안(매일 06:00)이 나오면 구조 확인. `kos/prompts.json` 버전 갱신 ②`sns-images naver/make_page.py`에 썸네일 문구 후보 상자(2-1)·콘텐츠 ID 상자·올리기 전 확인 6칸(9) 추가, `pages.json`의 n26~n33에 thumbs·cid(`naver-nNN`) 입력, `public/naver/n26~n33.html` 다시 그림. 새 글을 만들 때는 `add(..., thumbs=[3개], cid=...)`를 채울 것
- **2단계(완료·푸시)**: 렌더러 `pipeline/clip_sop.py`(글자 중심 1080x1920, 소리 없음, 캐릭터 없음→AI 생성 표시 불필요, 네이버 안전 영역 x70~880·y190~1440, 실제 앱 UI 캡처 위에 얹어 가림 없음 확인, 브랜드 한자는 Noto Serif CJK Bold 사용(Pretendard에 한자 없음)), 원고 `content/clips_sop.py`(문장은 글 n28·n33 본문에 있는 내용만), 결과 `clips_sop/`(영문 파일명 `n28-c1_12s.mp4`, `_30s`, `_thumb.png`, `_first.png`). 6편 12초 + 비교용 n28-c1 30초 1편(모두 1080x1920·30fps·오디오 없음). 재생성: `python3 pipeline/clip_sop.py`
- **상황판 등록(완료)**: db `blog`에 `clip-sop-n28-c1-12s` 외 7건(channel clip, status planned, no 201~207, video=raw.githubusercontent 주소, desc에 utm 링크·태그 5개, thumb 160x288). 올릴 날: n28 → 10/13·10/15·10/17 20:00(글 발행 10/12 다음 날부터), n33 → 10/18·10/20·10/22 20:00(글 발행 10/17 다음 날부터), n28-c1 30초판 10/21 12:00(길이 비교, 날짜가 달라 완벽한 비교 아님). 링크 `https://zaoseon.com/?utm_source=naver&utm_medium=clip&utm_campaign=<클립 id>#free`. **GoatCounter가 utm_campaign을 클립별로 가르는지는 미확인**
- 확인 페이지(미리보기 7편·정정·한계): https://claude.ai/artifact/3nwGgiFxyHA3UhswtUcTiL
- 남은 일(3단계): 상황판 클립 칸에 조회·시청 완료율·프로필 이동·링크 클릭 입력 칸 추가(대표 판단 대기: 지금 입력 칸 수·위치), 클립 대본을 "주 2편" 기준으로 계속 만들 때는 성과(조회·완료율) 상위 글에서 고를 것

### 10/2 밤: 클립 3단계(성과 입력) + 클립 영상 v2 재제작 (대표: "클립 영상이 너무 성의없다")
- **3단계 완료(상황판)**: 탭 "클립 성과" 추가(https://claude.ai/artifact/FRSBs2mojChdkoCMEDn9YY). 올린(published) 클립마다 카드: 조회수·시청 완료율(%)·프로필 이동·링크 클릭 입력 칸(글자 22px), 적는 즉시 db `blog` 문서에 저장(필드 views·compl·prof·clicks·perfAt, 완료율은 0~100 밖이면 거부), 링크 클릭률 실시간 계산, 위에 유형별·길이별 조회수 가중 평균 요약표("무엇이 먹히나"). 클립 문서에 `ctype`(질문형·오해 교정형·체크리스트형·일간 카드)·`len`(12/30)·`topic` 필드 추가(기존 일간 카드 8편은 ctype "일간 카드", len 12). 시험: 가짜 db로 카드 수·가중 평균·저장 필드·범위 거부·다른 탭 정상 확인. **실제 db에 시험 값은 쓰지 않음**. 한계: 실제 사이트의 viewer에서 입력 저장은 대표가 한 번 확인 필요(권한: 쓰기 권한 있는 사람만 저장)
- **영상 v2**: 대표가 첫 버전(남색 바탕에 글자만 바뀜)을 "성의 없다"고 지적 → 새 엔진 `pipeline/clip_motion.py` + 장면표 `content/clips_motion.py`. 줄마다 시간차 등장·금색 강조·장면 끝에 위로 사라짐, 배경 별 반짝임·도는 십이지 고리·진행 막대, 정월(characters/cut v1·v2·v3·v8)이 처음·끝 장면에 올라오고 영상에 "AI 생성 캐릭터" 표시, 그림: 세 지도 카드·오행 상생 고리·불/공기/흙/물 짝·숫자 무리·충전 배터리·체크 표시(그려짐)·취소선·알림 말풍선·점수 줄·펄스 CTA. 1080x1920·30fps·소리 없음. 12초 6편(약 2.4~3.0MB) + 30초 1편(5.5MB). 재생성: `python3 /tmp/mrender.py n28-c1:12` 형태(저장소에는 `python3 content/clips_motion.py <id> <12|30>`). **렌더 속도 1코어 약 0.16초/프레임(12초 약 58초, 30초 약 135초)**, 백그라운드(nohup) 렌더는 세션이 끝나면 죽으니 앞에서 실행할 것(30초 렌더가 48바이트에서 멈춰 있어 발견)
- 시험에서 고친 것: Pretendard에 없는 글자(① ② ③)가 네모로 나와 "첫째·둘째·셋째"로, 배터리 안 글자가 금색 채움 위에서 안 읽혀 글자를 배터리 위로, 아래쪽이 비어 보여 그림 위치·크기 키움, CTA는 글·알약 아래에 정월 배치. 실제 네이버 클립 화면 캡처 위에 얹어 가림 확인
- 이전 v1(`clip_sop.py`·`content/clips_sop.py`)은 글자 슬라이드판으로 남겨 둠(대본·설명·태그 데이터는 `clips_sop.py`의 CLIPS를 v2도 같이 씀). 상황판 문서의 영상 주소·설명·썸네일은 v2로 갱신 완료(같은 파일명)
- 확인 페이지(새 영상 7편): https://claude.ai/artifact/3nwGgiFxyHA3UhswtUcTiL

### 10/2 밤: 대표 지적 2건 — "화질이 구리다" + "상황판 체크박스를 눌러도 바뀌는 게 없다"
- **체크박스(상황판)**: 원인은 확정 못 함(대표 화면에서 저장이 거부된 것으로 추정: 이전 코드는 저장 실패 시 말없이 체크를 되돌려 "아무 변화 없음"으로 보였음). 고친 것: 저장 도우미 `upd()` — ①누르는 즉시 화면 반영(카드가 목록에서 바로 이동) ②첫 저장 전 `permissions`로 db 권한 요청 ③저장 실패 시 체크를 되돌리고 **화면 아래에 오류 코드가 보이는 알림**을 20초 띄움 ④`user.can("data.write")`가 false면 맨 위에 "보기 전용" 배너 ⑤체크박스 32px. 상태 변경 3곳과 숫자 입력 전부 `upd` 경유. 가짜 db 시험 3상황(저장 성공=즉시 사라지고 유지 / 거부=카드 복귀+오류 코드 알림 / 읽기 전용=배너) 모두 확인. **실제 저장이 되는지는 여전히 대표 화면에서만 확인 가능 → 안 되면 알림에 뜨는 오류 코드를 캡처해 달라고 요청함**. 시험 중 playwright `check()`가 다시 클릭해 두 장이 체크된 것은 도구 특성(페이지 오류 아님)
- **화질**: 원본 mp4는 100% 확대해도 선명(글자·캐릭터 모두). 흐리게 보였을 곳은 확인 페이지의 미리보기(360x640 crf31)와 상황판 썸네일(160x288)로 판단 → 미리보기 720x1280(crf25, 30초판 540x960), 썸네일 270x480 q84로 교체. 원본도 인코딩 개선: crf 18→14(약 5.5Mbps, 12초 약 7~8MB·30초 15MB), bt709 색 표시(이전엔 표시 없어 플레이어마다 색 차이 가능), aq-mode 3, 배경 고정 알갱이(어두운 하늘 띠 방지). 디코딩 색 차이 평균 1.5로 정상. 7편 모두 다시 렌더·푸시, 상황판 썸네일 갱신. 네이버가 올릴 때 한 번 더 압축하므로 업로드본은 그만큼 떨어질 수 있음
- 확인 페이지: https://claude.ai/artifact/3nwGgiFxyHA3UhswtUcTiL

### 10/2 밤: 상황판 체크박스 근본 원인 확정·수정 (대표 캡처: "저장하지 못했어요 (오류: invalid_argument)")
- **원인(내 코드 버그, 어제부터 있었음)**: 상황판 스냅샷 처리 `var x=d.data();x._id=d.id;return x`에서 **런타임이 돌려주는 `d.data()`는 얼려 있어(수정 불가)** `_id` 붙이기가 조용히 실패 → 모든 저장이 `doc(undefined)`로 가서 `invalid_argument`(문서 경로 오류). 읽기·목록은 문서 번호가 필요 없어서 정상으로 보였음. 그래서 "올렸어요" 체크, 블로그 반응 숫자, 클립 성과 입력이 **전부 실제로는 저장 안 됨**이었음. 이전 시험이 통과한 이유: 가짜 db의 `data()`가 얼리지 않은 복사본을 줘서
- **수정**: `Object.assign({},d.data())`로 복사한 뒤 `_id` 부착. 시험 도구도 고침(**가짜 db가 `Object.freeze`한 데이터를 주도록**, `doc(undefined)`면 invalid_argument) → 수정 전 코드로 같은 증상 재현("올릴 카드 2→2, 잘못된 문서 번호 undefined"), 수정 후 정상(2→1, 성과 입력 저장, 체크 풀면 복귀). `/tmp/frozen_test.py`, 백업 `pipeline/assets/status_board_2026-10-02_v3.html`
- **교훈(앞으로 아티팩트 db 코드 규칙)**: ①`d.data()`는 얼려 있으니 항상 복사해서 쓴다 ②가짜 db 시험은 반드시 얼린 데이터를 주고, `doc(id)`의 id가 문자열인지 검사한다 ③"저장 확인은 대표가 해야 한다"로 넘기기 전에 가능한 한 실제 계약(`/mnt/user-data/outputs/artifacts/_contract/<버전>/db.d.ts`)을 먼저 읽고 시험을 현실과 맞춘다
- 같은 패턴 점검: 캐러셀 편집기는 db 미사용(문제 없음). 알림 문구는 권한 문제로 안내하는 것을 유지(실패 시 코드 표시). 이전 턴에서 "권한 문제일 수 있다"고 안내한 것은 틀린 추정이었음

## 네이버 이미지 새 규격 (10/3 대표 결정, 대표 이미지 정사각 + 본문 이미지 컴팩트)
- **(10/15 대표 재지적, K-034) 대표 이미지는 정월 얼굴을 가운데 위에 둔다.** 네이버 목록은 1200x720 가로 판을 정사각으로 자를 때 가운데가 아니라 얼굴 쪽으로 자른다(n20·n26·n29·n12 상강 잘림, 모두 얼굴 오른쪽). 글자형 구도 QL·QK·CH 는 쓰지 않고 `thumb_sq` 의 **QCS**(얼굴 가운데, 글자 폭 864 안)로 그린다. 표·달력·큰 숫자형(BIG·N·ring·trio·gua·cal)은 잘린 사례가 없어 그대로. 이미 올린 이름은 덮어쓰지 않고 새 이름 `*_c.jpg` 로 추가, pages.json 에 `cover_layout: "QCS"`. 검사 `python3 naver/cover_audit.py`(qa_all 에도 들어감).
- 문제: 네이버 홈·목록은 대표 이미지를 정사각 중앙으로 잘라 보여 준다. 가로 960x480에 글자를 왼쪽에 둬서 글자가 잘리고 정월 사진만 남았고, 패션 블로그처럼 보였다. 제목도 앞 10자 안에 핵심어가 없어 잘렸다.
- 근거: 네이버 목록은 1:1, 권장 800x800, 글자는 사방 10% 안쪽(블로그 썸네일 가이드 자료), 본문 이미지는 폭 966 이하(규격 정리 자료). 상위 운세 블로그를 직접 열어 보지는 못했다(검색 도구가 네이버 블로그 글을 가져오지 못함).
- 대표 이미지: `naver/thumb_sq.py` (표 T에 글마다 구도·문구). 1:1, 글자 중앙, 정월은 작은 원형 배지, AI 표시 우하단 연회색, 밝은 바탕만, 문구는 제목과 다른 말. 구도: QL(왼쪽 정렬)·QC(가운데)·QK(흰 카드)·N(큰 숫자+칩)·gua(괘 6줄)·ring(띠 한자 원)·trio(세 띠)·cal(달력). 같은 구도는 연달아 2개까지만. 파일은 `naver/img/sq_<id>.jpg`(800x800), 사이트는 `public/naver/img/sq_<id>.jpg`.
- 새 글 만들 때: ①`thumb_sq.py` T에 `nNN` 항목 추가(구도, 원소색, 문구 2줄, 소제목, 한자) ②build 스크립트는 그대로 `cross()`를 쓰면 `naver2.hero`가 알아서 정사각을 만든다(`naver2.py` 끝에 기본값 교체해 둠).
- 본문 이미지: `naver/compact.py` 640x280 낮은 가로형(표와 해 볼 것 모두 같은 틀), CTA 배너는 `naver_cta3_1초무료풀이.jpg` 640x200. `naver2.table/rows`가 이 함수로 바뀌어 있다.
- 적용 범위: n26~n33은 새 규격으로 다시 만들어 원고 페이지에 반영(`naver/rebuild_26_33.py`). 이미 올라갔거나 예약된 26편(n01~n25, s10)은 네이버에 로그인한 대표만 교체 가능하므로 `zaoseon.com/naver/daepyo.html` 교체 작업판(글별 이미지 저장·제목 복사·완료 체크, 전체 zip)로 넘김. 이미 올라간 글 본문 안의 옛 이미지는 아직 그대로다(교체 여부는 대표 판단).

### 10/3 저녁 수정 (대표 피드백: 얼굴 잘림, 레이아웃 단조, 검은 바탕도 섞기, 조사 부족)
- 얼굴 배지: 머리 폭 기준으로 크기를 맞추고 위 여백을 둠(`thumb_sq.head_circle`). 예전 방식은 원 마스크가 머리카락과 턱을 잘랐다.
- 구도 추가: BIG(굵은 고딕 큰 숫자·키워드, 예 TOP3·6가지), CH(정월 상반신 크게+글자 위). 어두운 판(dark)은 발행 순서로 4번째마다(약 1/4), 금색 강조.
- 조사 근거(BlogKit 블로그 썸네일 가이드 2건, 2026-03): 손톱 크기에서 0.5초 안에 읽힐 것, 정보형은 굵은 글씨+숫자+라벨 하나, 핵심 문구는 면적 절반 이상, 강조는 색·박스 중 하나, 폰트·색을 일관되게 쓰면 홈이 정돈됨, 문구 패턴(숫자+리스트·대상 특정·연도·궁금증). 상충: 일관성 권고 vs 대표 요구(구도 변주·어두운 판) → 폰트·라벨 위치·로고·AI 표시·원소색은 고정하고 구도만 돌리는 것으로 절충.
- 한계: 상위 사주·운세 네이버 블로그 썸네일은 검색 도구가 못 가져와 직접 보지 못함. 대표가 캡처를 주면 그 기준으로 비교.
- 교체 작업판 재생성: `python3 naver/publish_swap_page.py` (zip·페이지 갱신 후 zaoseon-site 푸시).


## 블로그 ↔ 블로그 ↔ 클립 연결 (10/3 대표 지시: 띠 글로만 보내지 말고 클립 연결까지 고려)
- 표 하나가 기준: `naver/links_plan.py` (함께 볼 글 REL, 글 안에 넣을 클립 EMBED, 클립 스티커 글 CLIP, 규칙 설명·`python3 links_plan.py`로 시간 규칙 검사). 원고 적용: `naver/apply_links_26_33.py` (rebuild_26_33.py 끝에서 자동 실행).
- 흐름: 클립 →(블로그 스티커)→ 블로그 글 →(맨 아래 배너)→ 무료 풀이 → 감정서. 클립 설명에는 사이트 주소를 넣지 않는다(스티커가 블로그로 보냄). 영상 끝 화면 알약은 "블로그 스티커 눌러 보기"(`pipeline/clip_motion.py` cta 기본값), SOP 클립 7편 다시 렌더 완료.
- 시간 규칙: ①함께 볼 글은 이 글보다 먼저 발행된 글만 ②글에 넣는 클립은 글 발행 전에 이미 올라가 있어야 함 ③클립의 스티커 글은 클립 올리는 날보다 먼저 발행. 기존 클립 업로드 날짜를 일간 글 발행 다음 날 20:00으로 옮김(계 10/5, 무 10/6, 기 10/7, 경 10/8, 임 10/9, 병 10/10, 신 10/14). 궁합·화개 클립은 글보다 늦게 올라가므로 클립 카드의 "글에도 넣기(선택)"로 처리.
- 상황판 문서 새 필드: 클립 `stickerPost/stickerTitle/embedLaterPost/embedLaterTitle/stickerTodo/stickerNote`, 원고 `relPost/relTitle/relPhrase/embedClips`. 화면 변경: 클립 카드에 스티커로 고를 글, 원고 카드에 함께 볼 글·넣을 클립, "이미 올린 클립에 스티커 추가" 칸(정 클립 -> n23). 소스 `pipeline/assets/status_board_2026-10-03.html`.
- 함께 볼 글 주소: 네이버 글 주소를 알 수 없는 글은 원고 페이지에 제목만 보인다(글 관리 > 공유 > URL 복사). 상황판 원고 카드의 "발행 주소"에 적으면 `naver/urls.json`으로 옮겨 다음 렌더부터 자동 표시(옮기는 일은 세션에서 상황판 DB를 읽어서).
- 연결 대상 현황(n26~n33): n26->n22, n27->n20, n28->n03, n29->n21, n30->n17, n31->n24, n32->n27, n33->n29. 새 글을 쓸 때는 표에 항목을 추가하고 check()가 위반 없음이어야 한다. 한 글이 3번 넘게 대상이 되지 않게 돌릴 것.
- 아직 안 한 것: 이미 예약된 n02~n25 본문에는 클립을 넣지 않았고 함께 볼 글도 그대로(대표가 올려 둔 글 수정이 필요해서). 필요하면 별도 작업으로.


## 네이버 클립 영상에 음악 다시 포함 (10/3 대표: PC에서 올리면 음악을 못 넣으니 영상에 넣어 달라, 경쾌하게)
- 10/2 저녁 결정("네이버용은 음악 다 빼줘, 앱에서 고름")은 **10/3로 뒤집힘**. 이유: 클립 PC 업로드·예약은 음악 추가 불가. 기본값을 음악 포함으로 바꿈.
- 일간 클립 8편: `pipeline/reel_plan.py naver <키>`가 기본 음악 포함(`NAVER_SILENT=1`이면 무음). 스타일·시드·조성은 10/2 대표가 "훨씬 낫다"고 한 경쾌 4종 그대로(상큼 팝·발랄 우쿨렐레·경쾌 신스팝·통통 마림바). 렌더에는 편집기 HTML이 필요해 `pipeline/assets/carousel_editor_2026-10-02_v4.html`을 `/mnt/user-data/outputs/artifacts/4c728a9e-f8e6-479f-b4cb-53a0b2b79d6f/index.html`로 복사해서 쓴다(세션마다 없음).
- 궁합·화개 SOP 클립 7편: `pipeline/clip_music.py`(작곡 → 장면 바뀌는 박에 작은 박수 → 영상 복사 없이 오디오만 입힘). 사전 도구: `pip install mido`, `apt install fluidsynth fluid-soundfont-gm`.
- 확인: 15편 모두 영상+오디오 스트림, 평균 약 -19dB(최대 -2~-4dB). **귀로는 못 들었음** — 대표 청취 확인 필요.
- 정(丁) 클립(101)은 이미 음악 없이 올라가 있음 → 새 영상으로 바꾸려면 삭제 후 재업로드(대표 결정).


## 연결은 "예약을 거는 날 이미 발행된 글"만 (10/3 대표 지적: 예약만 걸린 글을 어떻게 연결하냐)
- 원인: 이전 표는 "이 글 발행 시각보다 먼저 발행되는 글"만 확인했다. 그런데 대표는 글을 **미리 예약**하고, 예약만 걸린 글은 주소가 없고 클립 블로그 스티커에서도 고를 수 없다. 기준이 "발행 시각"이 아니라 **"예약을 거는 시각"**이어야 한다.
- `naver/links_plan.py`: 발행 시각을 `published.json`·`pages.json`에서 읽고(`POST_DT`), 글마다 `reserve_window(p)`로 (함께 볼 글이 발행된 때, 클립까지 넣을 수 있는 때)를 계산, 클립은 `clip_make_after(c)`(스티커 글 발행 뒤). `check()`는 ①연결 글이 먼저 발행 ②예약 가능 시작이 발행 24시간 전 이전 ③연결 대상 중복 없음 ④스티커 글이 클립 올리는 때보다 먼저 발행을 검사. 예약 일정을 바꾸면 이 표를 다시 돌릴 것.
- n26~n33 연결(예약 거는 날 이미 발행된 글): n26->n23, n27->n20, n28->n03, n29->n21, n30->n17, n31->n24, n32->n25, n33->n16. 글마다 "예약 가능 시작"을 원고 페이지 맨 위와 상황판 카드에 표시. 가장 늦은 시작은 n31의 클립(임 10/9 20:00)이고, 한 번에 하려면 **10/9(금) 21:00 이후**. 마감은 각 글 발행 전(가장 빠른 n26은 10/11 12:00)이라 격주 월요일 20:00 알림(10/12)은 너무 늦다.
- 병·신 클립은 n27·n30·n32·n29보다 늦게 올라가므로 `LATER`로 "클립 올린 뒤 그 글에 추가(선택)" 처리(병: n27·n30·n32, 신: n29). 정 클립은 이미 올라가 있어 n27·n31에 넣는다(정 클립을 삭제 후 재업로드하면 글에 넣은 것이 풀리므로 먼저 결정할 것).
- 글 주소: 예약 글 중 지금까지 주소를 아는 것은 n01·s10뿐. 발행된 글 주소는 네이버 글 관리에서 복사(원고 페이지에 안내). 상황판에 n02~n25 카드는 없어 주소 칸이 없다 → 블로그 RSS(rss.blog.naver.com/zaoseon.xml)를 한 번 받으면 `naver/urls.json`으로 일괄 채울 수 있음(세션에서 가져올 수 없음: 네이버 도메인 차단).
- 상황판 필드 추가: 클립 `stickerAfter`, 원고 `reserveFrom/reserveClips`.


## 이미 예약·발행한 글(n02~n25)의 함께 볼 글도 같은 기준으로 다시 짬 (10/3 대표: "블로그 내부 글 링크도 마찬가지")
- 현황(수정 전): n13~n25는 거의 전부 n01(띠 운세)로, n12·n15는 s10(손없는날)로 연결. 예약만 걸린 글은 주소가 없어서 서로 연결할 수 없었다.
- `naver/links_plan.py`의 `REL_FIX`(19편)·`FIX_KEEP`(바꾸지 않는 5편: n02·n03·n05→n01, n12·n15→s10) + `check_fix()`. 기준: 연결 글은 "수정하는 날 이미 발행된 글", 아직 발행 전인 글은 연결 글이 발행 12시간 이상 앞서야 함, 한 글이 3번 넘게 대상이 되지 않게(n01은 허브라 2번).
- 연결: n13->n14, n14->n13, n16->n13, n23->n15, n17->n23, n24->n13, n18->n24, n25->n24, n19->n17, n20->n19, n21->n25, n22->n03, n04->n02, n08->n04, n09->n18, n10->n22, n11->n14, n06->n04, n07->n10.
- 수정 방법: 글을 두 번 열지 않게 `zaoseon.com/naver/daepyo.html`(예약 글 수정 작업판)에 합침 — 카드마다 대표 이미지 + 함께 볼 글(유도 문구·연결 글 제목·주소 복사, 지금 들어 있는 문구, "지금 가능/연결 글 발행 후" 표시, 링크 교체 완료 체크). 옛 `links.html`(3~7편용)은 작업판으로 이동 안내만 남김. 재생성: `python3 naver/publish_swap_page.py`.
- 주의: 작업판은 대표 브라우저 localStorage에 체크 상태를 저장(기기마다 따로). 네이버 글 주소는 n01·s10만 알고 있어 나머지는 글 관리에서 복사.


## 게시물 클립(이미지+짧은 글) 시작 + 앱 반영 (10/3 대표 승인, WorthIT 블로그 두 글을 읽고)
- 근거: 개인 블로거 글(2차 자료, 8월): 블로그=상세, 동영상 클립=발견, 게시물 클립=저장. 글 1편당 영상 1+게시물 1이면 충분, 우선순위는 숫자·표·날짜로 결론나는 글. 규격·수익 범위·마감일은 공식 확인 못 함.
- `pipeline/post_clip.py s10`: 1080x1350(4:5) 6장, 핵심 글자는 가운데 정사각 안, 정월 나오는 장(1·6)에 AI 표시. 날짜·음력·요일·방향별 날짜는 코드로 계산해 맞지 않으면 생성 중단. 출력 `clips_post/s10/*.jpg`, `clips_post/s10.zip`, 데이터 `content/post_clips.json`.
- 앱: 게시물 클립 구역(이미지 미리보기, zip 저장, 설명 복사, 글 주소 복사, 올렸어요), 모든 클립 카드에 블로그 스티커로 고를 글과 "그 글 발행 뒤에" 안내·날짜 충돌 경고(`content/clip_links.json` = links_plan에서 내보냄).
- 정리한 모순: 클립 설명을 10/3 낮에 상황판(구글 아티팩트)에만 고쳐 앱 원본과 달라졌었다. 원본(`content/naver_clip_kit.json`, `content/clips_sop.py`)에 같은 방식으로 반영(사이트 짧은 주소 줄은 방문 통계 때문에 유지 + 스티커 안내 한 줄 추가). 앱이 기준이다. 상황판 아티팩트의 클립 설명은 옛 것.
- 다음 후보 글: 삼재띠(n02)·궁합표(n03)·돈 들어오는 띠 TOP3(n05) 게시물 클립. 같은 방식으로 `BUILD`에 함수를 추가한다.


## 앱 '글 주소' 구역에 쓰임 표시 + 일간 클립 주소 복사 (10/3 대표: 클립에 연결할 블로그 글이 앱에 안 올라왔다)
- 문제: 클립이 스티커로 연결할 글은 제목 안내뿐이었고(일간 클립은 주소 복사도 없음), 앱 '글 주소' 구역에는 어떤 글이 클립·함께 볼 글에 쓰이는지 안 보였다.
- `naver/export_post_needs.py` -> `content/post_needs.json`(글마다 clips=스티커 연결 클립, links=함께 볼 글로 거는 글). 빌더가 `naver_all[].need`로 붙이고, 앱(v34)은 주소가 빈 글 중 쓰임 있는 글을 먼저 보여 주며 🎬·🔗로 표시, 일간 클립 카드에도 '연결할 글 주소 복사' 버튼.
- 갱신 순서: links_plan.py 수정 -> `python3 naver/export_post_needs.py`, 클립 연결은 content/clip_links.json 갱신 -> 푸시 -> 빌더 실행. 글 주소는 앱에서 대표가 넣으면 서버에 저장돼 즉시 버튼에 반영(저장소 data/naver_urls.json은 ③ 동기화 때 따라온다).
- 한계: 이 세션은 앱 서버(Apps Script)에 접속할 수 없어 대표가 앱에 넣은 글 주소를 읽지 못한다. 저장소에 있는 주소는 n01·s10뿐.


## 클립 줄바꿈 엔진 수정 (10/3 대표: "사회성이 없는 / 걸까요?"처럼 어색하게 끊김 - 줄바꿈 제발 잘 하자)
- 원인: `pipeline/clip_motion.py wrap()`이 줄이 넘치면 공백에서 기계적으로 끊어서 마지막 줄에 "걸까요?"만 남았다.
- 고침: ①살짝(20% 이내) 넘치는 줄은 글자를 줄여 한 줄로 유지(`eff_size`) ②그래도 넘치면 의미 단위로 균형 있게 나눔(`_split_line`: 최소 줄 수·짜투리 3글자 이하 줄 금지·서술어(걸까요?)가 줄 맨 앞에 혼자 오지 않게) ③hook·point 글줄 폭 820(레이아웃 중심 CX=470이라 왼쪽 여백 60px 확보, 오른쪽은 네이버 버튼 자리).
- 검사: `python3 pipeline/clip_text_audit.py` - 모든 클립 장면을 그려 보며 실제 줄을 출력, 짜투리 줄이 있으면 실패. 클립 글을 고칠 때마다 돌릴 것. 이 검사는 수동 줄바꿈(\n)이 어색한 경우는 못 잡으므로 새 장면은 눈으로도 확인.
- 장면 글 수정: n33-c1 "속으로 웃은 적 있나요?"(한 줄로), n33-c2 "약속 취소가 반가우면 / 사회성이 없는 걸까요?" 유지, 영상 7편 다시 렌더 + 음악(`clip_music.py`).
- 아직 안 한 것: 일간 클립 8편(릴스 엔진 `reel_v2`)과 블로그 대표 이미지·게시물 클립 글은 이 검사 대상이 아님(일간 클립 프레임은 눈으로만 확인함).


## 릴스 안전 영역·배경·글꼴 (10/3 대표: 카드 고르기 릴스가 피드에서 위가 잘리고, 검정 배경에 글꼴도 별로, "벤치마킹을 안 하냐")
- 원인: 인스타는 릴스(1080x1920)를 보는 곳에 따라 다르게 자른다 - 릴스 탭은 전체지만 위 약 250·아래 약 450·오른쪽 약 120이 앱 버튼·계정명·캡션에 가림, 피드는 가운데 4:5(y 285~1635), 프로필 격자는 3:4(y 240~1680), 표지 핵심은 가운데 1:1(y 420~1500)(2026 사이즈 가이드 여러 건, 공식 문서는 못 찾음). 옛 릴스 틀(`reel2.py`)은 SAFE_TOP=230만 적어 두고 배지를 y=70, AI 표시를 y=1890에 둬서 모두 피드에서 잘렸다. 카드 고르기 영상은 장면 2·3이 순수 검정 배경이었고, 장면 전환 때 글자가 겹쳤다.
- `pipeline/safezone.py`: 글자·배지·얼굴·AI 표시는 y 330~1470, x 50~960 안에만. 배경 그림은 전체를 채워도 된다.
- `pipeline/pick_reel.py oct3|oct10`: 클립 엔진(우주 배경·황도 고리)으로 다시 만든 카드 고르기 v2. 제목 명조(serif.otf), 안내 Pretendard, 카드는 보라 그라데이션+금 테두리+한자 원. 렌더 뒤 장면별 4시점을 배경만 있는 그림과 비교해 바뀐 부분이 안전 영역을 벗어나면 실패. 음악 포함. 출력 `2026-pick/v2/`. 표지는 `videoCoverMilliseconds=2400`(첫 장면이 다 나온 때).
- 아직 안 한 것: 같은 문제가 있는 다른 릴스 틀 - 새 틀(`reel2.py`, 세 지도·정월의 태어난 날: 배지 y=70, AI 표시 y=1890, 아래 검정) 12:00 릴스들, 일간 릴스(`reel_v2.py` ig: 위아래 검정 바). 새 틀로 바꿀 때 `safezone.inside()` 검사를 넣을 것.


## 12:00 릴스 표지 다시 만들기 + 자막 색 조합 (10/3 대표: 피드에서 위가 잘림, 배경 없는 검정, 자막 색 조합 추천 이미지)
- 실제 예약된 12:00 릴스는 편집기 방식(`2026-w40car-reel2/`, `reel_editor.py`)이다. 표지 배지가 피드 잘림선(y≈285)에 걸려 반쯤 잘리고 표지 위쪽은 순수 검정이었다.
- `pipeline/reel_cover.py <날짜>`: 표지 2.6초만 새로 만들어(우주 배경·정월·명조 제목·배지 y345·안전 영역 검사) 원본의 성격·연애·돈·CTA 장면에 0.3초 크로스페이드로 이어 붙인다. 출력 `2026-w40car-reel3/`(원본은 그대로). 10/4~10/11 8편.
- 자막 색: 대표가 준 '정보성 콘텐츠' 조합 `pipeline/palette.py`(조합1 #00272b·#e0ff4f·#ff6663, 조합2 #e4572e·#29335c·#f3a712). 기본은 조합2(남색 우주 배경 + 앰버 강조 + 주황 포인트). 조합1은 변화용(아직 안 씀). `palette.apply_to_engine(M)`로 엔진 강조색을 앰버로 바꾼다.
- 엔진 수정: 한자는 Pretendard에 없어 깨져 보이므로 명조로 그린다(`clip_motion.line_layers`).
- 남은 것: 표지 외 장면(성격·연애·돈 본문)은 원본 색(금·크림) 그대로이고 위아래가 흐린 우주 띠다 - 팔레트 적용 전. 20:00 일간 릴스(`car6-reel/ig`)와 TRIAL 띠 릴스(10/12~)는 아직 새 틀이 아님.


## 해상도·선명도 점검 + 네이버 카페 이미지 (10/3 대표: 우리가 만든 이미지가 해상도가 떨어지고 퀄리티가 없어 보인다)
- 진단(스크린샷 비교): 블로그 홈 카드의 썸네일이 우리 원본을 같은 크기로 줄인 것보다 눈에 띄게 흐리고 글자가 회색으로 뭉개진다 → 네이버가 작은 크기로 다시 만들고 재압축하는 것으로 추정(실제 몇 px인지는 확인 못 함). 원본(800x800, 63~93KB)은 선명했다. 그래서 작은 글씨(배지·로고·AI 표시·소제목)가 먼저 사라진다.
- 개선: 작은 글씨 키움(배지 34→46, AI 표시 22→30, 로고 32→44, 소제목 46→56), 포인트 선 굵게, 출력 1080x1080 JPEG q96 4:4:4(색 번짐 없음). 흐림 모의시험(170px로 줄였다 늘리고 JPEG q55)에서 전보다 후가 배지·로고까지 읽힌다. `naver/thumb_sq.py`.
- 진짜 해상도 한계: 정월 원본 이미지가 최대 1086x1448(얼굴은 약 520px). 얼굴을 원본보다 크게 쓰면 흐려진다. 프로필(`characters/profile/jeongwol_profile_1080.png`)과 옛 블로그 대문은 얼굴을 늘려 쓴 것이라 흐리다. 새 규칙: 정월 얼굴은 원본 크기 이하로만, 큰 화면은 도형·글자를 최종 크기로 직접 그린다. 더 큰 정월 원본이 필요하면 생성 때 더 큰 해상도로 만들 것.
- 카페 이미지: `pipeline/cafe_assets.py` → `cafe/`(대문 2760x780, 프로필 800x800, JPG q96 4:4:4 + PNG). 페이지 zaoseon.com/naver/cafe.html. 네이버 카페 이미지 규격은 공식·신뢰 자료를 못 찾아(검색 3회) 블로그 대문 비율(≈3.54:1)에 맞췄다 - 규격이 다르면 알려 주면 맞춘다. 컷아웃 가장자리 밝은 띠는 알파를 안쪽으로 깎아 제거(`clean`).
- 이미 교체한 블로그 대표 이미지는 다시 바꾸지 않아도 된다(차이는 작은 글씨 선명도). 새로 바꾸는 글부터 1080px판(작업판 zip)을 쓰면 된다.

### 10/3: 네이버 클립 날짜를 인스타 일간 날짜에 맞춤
- 기준: 인스타 아침 일간 캐러셀 날짜(정 10/2, 무 10/3, 기 10/4, 경 10/6, 신 10/7, 임 10/8, 계 10/9). 병 캐러셀은 10/1에 이미 나가서 클립은 빈 날인 10/5에 배치
- 클립 날짜(전부 20:00): 정 10/2(올림), 무 10/3, 기 10/4, 병 10/5, 경 10/6, 신 10/7, 임 10/8, 계 10/9
- 상황판 blog db의 clip 문서 7건 date/time 수정. 스티커 글이 클립보다 늦게 나가는 6건은 `stickerLater: true` + 올린 뒤 스티커 추가(체크하면 stickerTodo 자동 생성). 계만 스티커 글(10/5)이 먼저 나가서 바로 붙임
- 상황판 HTML도 같이 수정해 다시 게시

### 10/3 저녁: OSMU 정리 (대표 지시: 블로그를 따로 잡지 말고 같은 주제가 같은 날 나가게)
- 방향: 네이버 블로그(이미 예약됨) 날짜 고정, 인스타·스레드 밤 9시 테스트를 블로그 주제 날로 이동(Metricool, 쌍으로 IG+스레드)
- 이동: 서운함(터짐) 10/20→10/4 · 떠남 10/4→10/9 · 첫눈 10/14→10/10 · 좋아하는데 모름 10/18→10/11 · 설득 10/7→10/12 · 싸우고 먼저 연락(사과) 10/12→10/7 · 식음(불 많은 사주) 10/9→10/14 · 일단하자/직장 속도 10/10→10/15 · 배우는 10/11→10/20 · 돈 TOP3 띠 10/15→10/10 21:30
- 예고 문구("내일 밤 9시") 고친 글: 10/8, 10/13, 10/19 (옮겨진 글의 예고는 일반 문구로 교체)
- 남은 어긋남: 헤어진 연락(밤 10/3, 블로그 10/5) · 사주vs별(밤 10/5, 블로그 10/13) · 약속 취소(밤 10/16, 블로그 10/17) · 눈물(밤 10/2 발행됨, 블로그 10/4) · 리더(밤 10/1 발행됨, 블로그 10/16 21:00) · 블로그 배우는(10/6 21:00)·압박(10/5 21:00)·좋아해도 티 안 남 외 일부는 같은 날 밤 테스트 없음

## 띠 릴스 v2 (10/3 저녁, 대표 "빨리": 다른 콘텐츠 세션이 게시물 일정을 다시 정리하는 중이라 예약은 건드리지 않음)
- 점검에서 나온 문제: 띠 릴스 12편(10/13~10/25 12:00 TRIAL_REEL)은 제목줄(y≈150)과 하단 안내(y≈1720)가 피드 4:5 크롭 밖이라 잘리고, 위아래가 순수 검정이었다. 12:00 릴스 8편(`2026-w40car-reel3`)과 띠 릴스는 오디오 트랙이 **무음**(-91dB)이다(점검 때 트랙 유무만 보고 "음악 있음"이라고 잘못 말했음 - 실제 소리는 volumedetect로 봐야 한다). 카드 고르기·클립·일간 릴스·naver_music은 실제 음악이 있다(-19dB).
- 새 영상: `2026-w42/v2/reel_NN.mp4` (NN=03,05,07,09,11,13,17,19,21,23,25,27 = 쥐·소·호랑이·토끼·용·뱀·말·양·원숭이·닭·개·돼지). 캐러셀 5장을 y=285(피드 크롭)에 그대로 놓고 위아래는 우주 배경, 잘리던 글자는 제거, 안내 문구는 카드 하단띠(y≈1567)로 이동. 생성기 `pipeline/reels2.py`(원본 `reels.py`·`reel_NN.mp4`는 그대로). 12편 모두 위·아래 밖 글자 0, 길이 17.9초, 무음(기존과 같음).
- **예약 교체는 아직 안 했다.** 일정 정리 세션이 끝나면 각 TRIAL 예약의 media만 `https://raw.githubusercontent.com/zaoseon/sns-images/main/2026-w42/v2/reel_NN.mp4`로 바꾸면 된다(publicationDate·캡션은 그 세션 기준 값 그대로). 번호-날짜: 03=10/13, 05=10/14, 07=10/15, 09=10/16, 11=10/17, 13=10/18, 17=10/20, 19=10/21, 21=10/22, 23=10/23, 25=10/24, 27=10/25(2026-w42.json 기준, 일정이 바뀌면 이름(띠)으로 맞출 것).
- 남은 것: 12:00 릴스 본문 장면 팔레트, 썸네일 AI 표시 대비(2.6~2.9), 네이버 본문 이미지 작은 글씨(16~19px), 무음 릴스에 음악을 넣을지(IG는 앱·Metricool audioConfiguration으로 고를 수도 있음).

### 10/3 밤: 갑·을 일간 제작·예약 (대표: 계 다음에 이어서, 빈 날짜에 알아서)
- 날짜: 갑 10/17, 을 10/21 (연결 블로그가 먼저 나가는 날의 다음 날). 갑↔리더 글(n32, 10/16 21:00), 을↔배우는 글(n25, 10/20 12:00)
- 캐러셀 `2026-w42car-gapeul/1016_N.jpg`(갑)·`1020_N.jpg`(을), 변형 갑 C3/A1/T1(face v7_hanbok)·을 C1/A2/T2(face v11_mug). 조언 문구는 줄 수 때문에 짧게 고침. CTA 배지는 "내일 밤 9시" 대신 "다음 편"
- 릴스 `2026-w42car-gapeul-reel/ig/{gab,eul}.mp4`, 네이버 클립 `.../naver/{gab,eul}.mp4`(음악 포함). 렌더 스크립트 `pipeline/gapeul_reels.py`(fluidsynth·FluidR3_GM·mido 필요: apt/pip 설치함)
- Metricool 8건: 갑 10/17 18:00 캐러셀(IG+스레드)·20:00 릴스(IG)·20:30 스레드 릴스 / 을 10/21 같은 시각
- 상황판 blog db: clip-09-gab(10/17 20:00), clip-10-eul(10/21 20:00). 10/10 모음 캐러셀 문구에서 "2주 동안 올린" 삭제, 갑·을 편 날짜 안내 추가

### 10/3 밤: 스레드 일간 캐러셀을 7장으로 통일 (대표 지시)
- 스레드는 여러 장 넘기기 가능(Metricool 확인). 갑 10/17·을 10/21·기 10/4·경 10/6·신 10/7·임 10/8·계 10/9 스레드 글을 인스타와 같은 7장으로 교체, 본문에 "넘기면서 확인해 보세요" 줄 추가. 정·무는 이미 발행돼서 못 바꿈. 앞으로 일간 스레드도 7장으로 만든다

### 10/3 밤: 세 지도 새 릴스 3편 + 네이버 클립 4편 제작 (승인된 1·2단계 중 '새로 만들기')
- 릴스(IG, 세 지도 형식) `2026-w42reel-new/ig/{vs,first,talk}.mp4`: 10/5 사주 vs 별자리, 10/10 첫눈, 10/12 설득. 스크립트 `pipeline/new_tri_reels.py`. **Metricool 예약은 아직 안 걺(대표 확인 대기)**. 확인 페이지 https://claude.ai/artifact/4Gmkvf2UBrmstqwT1ryUnE
- 네이버 클립 `2026-w42reel-new/naver/{first,secret,talk,heat}.mp4`(음악 포함, 앱 안전 배치): 10/10 첫눈, 10/11 티 안 나는 사랑, 10/12 설득, 10/14 달아오름. 스크립트 `pipeline/new_tri_clips.py`. 상황판 blog db clip-11-first·clip-12-secret·clip-13-talk·clip-14-heat 등록(각 20:00, 연결 블로그 n22·n26·n27·n30는 같은 날 12:00에 먼저 발행되므로 스티커 바로 가능)
- 확인 뒤 할 일: ①10/5 12:00·10/10 12:00 기존 릴스(돈 #2, 달아오름 #3)를 10/6 18:00·10/14 18:00으로 옮기고(스레드 12:30→18:30) 그 자리에 새 릴스 예약, 10/12 12:00 새 릴스 예약 ②약속 취소 클립(n33)은 날짜 그대로(10/18~) — 10/17은 갑 클립


## 앱 새 영상 구역 (10/3 대표: "깃허브로 보여주면 어떡하냐, 관리앱(운영앱)에서 보이게 하는 거 몰라?")
- 원칙: 새로 만든 영상·이미지는 **깃허브 주소로 안내하지 않고 운영앱(zaoseon.com/admin)에서 바로 보고 저장하게** 한다. 클립·게시물 클립은 이미 앱에 올리는 방식이 있었는데 띠 릴스·카페 이미지·표지 교체본을 깃허브 주소로 알려 대표가 지적함.
- 방법: `content/reel_swaps.json`(제목·날짜·상태 wait/done/skip/new·영상 또는 이미지) -> `tools/build_admin_data.py`가 `swaps`로 data.json에 넣음 -> 앱(v51) 콘텐츠 탭 '새 영상' 구역(영상 보기 버튼=받아서 video/mp4로 재생, 영상·이미지 저장). 새 자료를 만들면 이 목록에 항목을 추가하고 푸시한다. 예약에 반영한 뒤에는 status를 done으로 바꾼다.
- 영상 재생: 저장소가 mp4를 octet-stream으로 내려 줘서 `<video src>` 직접 연결은 아이폰 사파리에서 막힐 수 있어 `swapPlay()`가 fetch->Blob(video/mp4)로 재생한다. 내 테스트 브라우저(H.264 없음)에서는 재생 자체는 못 보고 받기·교체까지만 확인.
- 이번에 올린 24개: 띠 릴스 12(교체 대기), 12:00 릴스 표지 8(예약 반영됨), 카드 고르기 10/10(반영됨)·10/3(그대로 둠), 카페 대문·프로필(새로 만듦).
### 10/3 밤: 관리 앱 반영 정리 + 띠 릴스 12건 새 영상 교체
- **잘못 이해했던 것(정정)**: "운영앱"은 상황판이 아니라 관리 앱(zaoseon.com/admin/). 상황판 db(clip-09~14 등)에 쓴 것은 앱에 안 보인다. 앞으로 클립·글 일정은 `content/naver_clip_kit.json`(일간), `content/clips_sop.py`+`clips_sop/`(글 연결), `content/clip_links.json`, `naver/pages.json`, `naver/links_plan.py`에 쓴다(상황판 갱신 금지)
- 갑·을: kit에 추가(rec 갑 10/17·을 10/21). 세 지도 클립 4편: clips_sop.py에 n22-c1·n26-c1·n27-c1·n30-c1(영상은 `clips_sop/<id>_12s.mp4`, 앱 날짜 계산은 글 발행 다음 날이라 같은 날과 다름 → ③에 요청)
- clip_links: 스티커 글이 클립보다 늦는 일간 클립(무·기·경·임·신·병)은 `after`를 비워 앱이 시각을 미루지 않게 함, afterText로 글 발행일만 안내
- 연결표(links_plan.py) 갱신: n11→10/5 21:00, n24→10/13 21:00, n25→10/20 12:00, n33→10/16 12:00, n17→10/3 21:00(발행 예정), 클립 업로드 날짜를 인스타 릴스와 같은 날로, EMBED 갱신, REL n32→n27. 대표가 이미 예약한 글의 함께 볼 글 수정 필요: n17→n15, n18→n11, n21→n20
- 원고 n26~n33: 「이 글의 순서」와 1번 사이에 "한눈에 보기" 이미지(`naver/img/naver_zNN_i.jpg`, 스크립트 `naver/add_intro_image.py`). 이미 예약된 글(n03~n25)에는 못 넣음
- 띠 릴스 12건: `content/reel_swaps.json`의 새 영상(`2026-w42/v2/reel_NN.mp4`)을 Metricool 인스타 TRIAL_REEL 예약 12건에 교체(10/13~25, 같은 uuid), status done

### 10/3 밤: 띠 릴스 12편에 음악이 없었다 (대표 지적: "릴스에 왜 음악이 없어?")
- 원인: `2026-w42/v2/reel_NN.mp4`는 처음부터 무음(소리 -91dB)이었고, ①이 인스타 예약을 이 영상으로 바꾸면서 무음인 것을 알리지 않았다(영상 목록 점검 항목에 "무음"이 적혀 있었는데 놓침)
- 고침: `pipeline/zodiac_music.py`로 경쾌한 음악 4종을 돌려 입혀 `2026-w42/v3/reel_NN.mp4` 생성(화면은 그대로, 소리만), 인스타 예약 12건(10/13~25)을 v3로 다시 교체, `reel_swaps.json`도 v3로
- 재발 방지: 영상을 예약에 넣기 전에 `ffmpeg -af volumedetect`로 소리 크기를 잰다(-30dB 아래면 음악 없음으로 보고 멈춘다). 무음이 의도된 영상이면 대표에게 먼저 말한다

### 10/3 밤: 12:00 릴스 표지 교체본 8편도 무음이었다 (같은 지적의 두 번째 원인)
- `2026-w40car-reel3/2026-10-NN.mp4`(9.5초, 표지 안전 영역 교체본)가 무음(-91dB)이었고, 인스타 예약 8건(10/4·6·7·8·9·11 12:00, 옮긴 돈 릴스 10/6 18:00·달아오름 릴스 10/14 18:00)에 들어가 있었다. `pipeline/cover_reels_music.py`로 음악을 입혀 `2026-w40car-reel3/music/`에 두고 8건을 다시 교체했다
- 스레드 릴스(12:30 등)와 새로 만든 릴스·클립은 처음부터 소리가 있어 그대로
- 규칙: 영상을 예약에 넣기 전 `ffmpeg -af volumedetect`로 평균 소리가 -30dB보다 큰지 확인한다
- 남은 어긋남: 세 지도 #4 릴스(일단 하자 vs 한 번 더)는 아직 10/11 12:00에 있다. 블로그 글은 10/15 12:00이라 같은 날로 옮기려면 10/15 18:00으로 이동 필요(대표 확인 대기)

### 10/3 밤: "샘플로 준 폰트와 사이즈가 왜 반영 안 됐냐" (대표 지적) - 12:00 릴스 8건을 샘플 기준 영상으로 되돌림
- 원인: 다른 세션이 만든 "표지 교체본"(우주 배경·명조 제목·가운데 정렬·작은 글자, `2026-w40car-reel3/`)과 띠 릴스 v2(`2026-w42/v2~v3`)는 대표 샘플(정·무·병 캐러셀: Noto Sans CJK KR 굵은 고딕, 표지 제목 113·본문 100·배지 55, 왼쪽 정렬, 얼굴 오른쪽 크게)과 글꼴·크기가 다르다. ①이 reel_swaps.json 목록을 "디자인 업그레이드"로 받아들여 샘플과 대조하지 않고 인스타 예약에 넣었다
- 조치: 10/4·6·7·8·9 12:00(일간)과 10/11 12:00(세 지도 #4), 10/6 18:00(#2)·10/14 18:00(#3)을 샘플 기준 원본 `2026-w40car6-reel/ig/2026-10-NN.mp4`(소리 있음)로 되돌렸다. reel_swaps.json의 cover-* 8건은 status skip
- 아직 남음: 띠 릴스 12건(10/13~25)은 샘플 서체가 아닌 v3(명조·우주 배경, 음악 입힘)가 들어 있다. 샘플 서체로 새로 만들지 대표 결정 대기
- 규칙: 새 영상·이미지를 예약에 넣기 전에 `samples/carousel_2026-10-01/정-1.png`와 나란히 놓고 글꼴·크기·정렬을 대조한다. 다른 세션 산출물도 예외 없음


### 10/3 밤: 요일 순환 일정 개편 + CTA 간격 (대표: "일간·띠 계속 이어 올리지 말고 요일을 정해 다채롭게", "배지·예고 제목·안내문 간격에 여유를, 그렇다고 너무 벌리지는 말고", "네이버 블로그는 시간만 바꾸면 되니 얽매이지 마")
- **요일 규칙**: 월 주간 기운(08:00 캐러셀) · 화 일간 · 수 세 지도(12:00 릴스) · 목 띠 · 금 일간 · 토 카드 고르기·정보(10열 가지 모음 등) · 일 질문·이벤트·세 지도 한 편. 같은 날 08:00과 12:00에 같은 주제를 올리지 않는다는 원칙은 일간·띠에서 08:00 캐러셀+12:00 릴스 쌍으로 한 번만 올리는 것으로 정리
- **적용 완료(Metricool, 인스타+스레드 20건)**: 일간 순서 유지(기→경→신→임→계→갑→을)한 채 화·금으로: 기 10/6(화), 경 10/9(금), 신 10/13(화), 임 10/16(금), 계 10/20(화) — 각 08:00 캐러셀(IG·스레드)·12:00 릴스(IG)·12:30 스레드 릴스
- **아직 안 옮김(다음 순서)**: ①갑 10/17→10/23(금), 을 10/21→10/27(화) (에셋은 `2026-w42car-sched/1016_N`·`1020_N` 이미 새 간격으로 렌더됨, 릴스·클립은 갑·을 릴스 재렌더 필요) ②띠 12편(지금 10/13~10/25 매일 08:00·12:00)을 목·토로: 쥐 10/8, 소 10/10, 호랑이 10/15, 토끼 10/17, 용 10/22, 뱀 10/24, 말 10/29, 양 10/31, 원숭이 11/5, 닭 11/7, 개 11/12, 돼지 11/14. 띠 캡션의 "나머지 띠도 매일 아침 하나씩"을 "목·토마다 하나씩"으로 고칠 것. **10/13·10/16·10/20 08:00에 일간과 띠 캐러셀이 겹쳐 있으니 10/13 전에 띠를 옮긴다** ③세 지도 릴스 수요일 배치: #2 10/7, #4 10/14, #3 10/21, 새 릴스 vs 10/5(월 그대로), first 10/11(일), talk 10/12(월 그대로). 열 가지 모음 캐러셀 10/10 08:00 → 10/11(일) 08:00(소띠가 10/10 08:00)
- **CTA 간격**: `pipeline/assets/carousel_editor_2026-10-03_v5.html`(배지↔제목 30→46px, 제목↔안내문 24→42px). 배지 문구는 "내일 밤 9시"가 아니라 "다음 편". 예고 제목은 일간 순서대로(기→경→신→임→계→갑→을→세 지도 테스트). 렌더 스크립트 `pipeline/sched_render.py`(캐러셀 7세트 `2026-w42car-sched/`, IG 릴스 8편 `2026-w42reel-sched/ig/`), 네이버 클립 `pipeline/sched_clips.py`(`2026-w42clip-sched/naver/`, 앱 클립 목록 url 교체). 앞으로 새 캐러셀·릴스·클립은 EDITOR_HTML을 v5로 지정해 렌더
- 네이버 블로그는 일정에 맞춰 대표가 시간만 바꾼다(일정 확정 후 제목 표로 안내)
- (10/3 밤 이어서) 갑 10/23(금)·을 10/27(화) 인스타·스레드 8건도 옮김(새 간격 에셋). 갑·을 클립은 `2026-w42reel-sched/gapeul/naver/`로 kit url 교체. 일간 28건 이동 끝. 남은 일: 띠 12편 목·토 이동(10/13 전에), 세 지도 수요일 배치, 열 가지 모음 10/11

### 10/3 밤 (끝): 요일 순환 일정 개편 완료 (Metricool 인스타·스레드 전부 반영)
- **최종 요일표**: 월 주간 기운(08:00) + 세 지도 릴스(12:00) / 화 일간(08:00 캐러셀·12:00 릴스) / 수 세 지도 릴스 / 목 띠 / 금 일간 / 토 띠(+카드 고르기 18:00) / 일 열 가지 모음·세 지도 릴스·이벤트. 밤 21:00 테스트는 매일 그대로(블로그 주제와 맞춘 것)
- 일간: 기 10/6, 경 10/9, 신 10/13, 임 10/16, 계 10/20, 갑 10/23, 을 10/27 / 띠: 쥐 10/8, 소 10/10, 호랑이 10/15, 용 10/17, 원숭이 10/22, 개 10/24(그 자리), 토끼 10/29, 뱀 10/31, 말 11/5, 양 11/7, 닭 11/12, 돼지 11/14(마지막, "12띠를 모두 올렸어요") / 세 지도 릴스: vs 10/5, #2 10/7, 첫눈 10/11, 설득 10/12, #4 10/14, #3 10/21 / 열 가지 모음 10/11
- 띠 릴스 캡션의 "매일 아침 하나씩" → "목요일·토요일마다 하나씩"으로 12건 모두 수정(캐러셀·스레드 글에는 그 문구가 없었음)
- 네이버 클립 추천일은 앱이 Metricool 인스타 릴스 날짜를 읽어 자동 계산. kit rec는 보조값(무 10/3, 기 10/6, 경 10/9, 신 10/13, 임 10/16, 계 10/20, 갑 10/23, 을 10/27)
- 블로그는 기존 날짜 그대로 두어도 된다(클립 스티커는 글 발행 뒤에 추가). 일간 날에 맞춰 옮기고 싶으면 대표가 시간만 바꾸면 됨
- 다음에 할 일: 세 지도 새 클립 4편(첫눈·티 안 나는 사랑·설득·달아오름)의 앱 올릴 날(지금 글 발행 다음 날 계산)을 같은 날로 맞추려면 ③ 요청(ops/to-dev.md에 이미 적음). 2주 뒤(10/23 이후) 비는 칸 채우기: 월·수·토·일 콘텐츠를 새로 만들 것


### 10/3 밤 (①): to-content.md [필독·종합] 반영 1차
- 읽은 것: `ops/to-content.md` 맨 아래 [필독]·[필독·종합], `docs/콘텐츠_원칙.md`, `docs/업로드시간_참고.md`, `docs/수정기록.md`(D-01~D-29), `ops/benchmark_log.md`, 10/4~10/10 Metricool 예약 글 전부
- 한 것: (1) 운명학 표시 방식 확정: `content/post_systems.json`(t+n+x 키, systems 배열, 빈 배열=소개·판매 글). 10/4~10/10 41행 채움 (2) 기획 기록 `ops/content_plan_log.md`(site 저장소): 현황 숫자, 조사->적용 표, 새 글 4건 계획(주역 10/4 19:45·자미두수 10/7 08:00·하락이수 10/11 19:45·당사주 10/17 18:30), 글별 기록 표 (3) ③에게 `ops/to-dev.md`로 요청: 표 먼저 읽기, 균형 6줄에 당사주 추가
- 직접 센 값: 10/4~10/10 인스타 20건 중 사주만 10건(50%). 자미두수·당사주·하락이수·주역·육효 0건. 밤 21:00 글 7개 중 6개가 "세 가지 지도" 틀. 앱의 89%는 전체 245건 단어 추정이라 범위가 달라 바로 비교하지 않는다
- 아직 안 한 것: 새 글 4건 제작·예약, 10/11~10/17 예약 읽고 21:00 반복 교체, 10/18 이후 두 주 재설계, 21시 -> 17~19시 이동 시험(문구 "매일 밤 9시" 78건 정리 포함), [열림] 성과 스냅샷, 초안 검토 2건(10월 이사 손 없는 날·오늘의 운세 읽는 법), 클립 `date` 채우기(0/10), n28 함께 볼 글 확인
- 확인 못 한 것: Metricool 유료 플랜의 월 한도 숫자(도구로는 플랜을 못 읽는다). 예약을 많이 만들기 전에 대표 화면에서 한도를 확인해야 한다
- 규칙: 새 글을 예약에 넣을 때마다 `post_systems.json`에 한 행과 `content_plan_log.md` 5번 표에 한 줄을 같이 쓴다

### 10/3 밤 (①): 사주 밖 운명학 캐러셀 4세트 제작·예약 (대표: "1번부터 진행, 샘플 폰트·크기·배치 적용")
- 주역 10/4(일) 19:45·자미두수 10/7(수) 08:00·하락이수 10/11(일) 19:45·당사주 10/17(토) 18:30. 인스타 캐러셀 7장(`2026-w41topic/MMDD_N.jpg`)과 스레드(같은 7장) 8건을 Metricool에 예약. 이미지는 커밋 고정 주소(cefb47d)로 걸었다
- 렌더: `pipeline/topic_carousels.py`(편집기 v5 + 같은 LAYOUT_JS, `--check`는 줄 폭만 검사), 문구·배정 `content/topic_sets_w41.py`. 샘플 값(표지 113·본문 100·54.5·핸들 38, 변형 C1~C3·A1/A2·T1/T2, 6·7번 중 한 곳에만 얼굴) 그대로. 오행 차트 자리는 본문 카드로 바꿈
- 고친 것: T2 마지막 장에서 글자가 왼쪽 밖으로 잘림 -> 질문 줄당 약 8자, 예고 제목 8자 안팎이 한도(무 샘플 기준). 새 T2 글은 이 길이로 쓴다
- 규칙: 새 글을 예약에 넣을 때 `content/post_systems.json`, `ops/content_plan_log.md` 5번 표, `content/reel_swaps.json`(앱 확인용)을 같이 갱신한다. 인스타 isAiGenerated는 얼굴이 나오는 이미지라 true. createScheduledPost에는 twitterData를 넣으면 오류가 난다(providers에 없는 네트워크)
- 남은 것: 10/11~10/17 예약 읽고 21:00 세 가지 지도 반복 교체, 10/18 이후 두 주 재설계, 21시->17~19시 시험(문구 "매일 밤 9시" 78건), 성과 스냅샷, 초안 검토 2건, 클립 date, n28 함께 볼 글

### 10/3 밤 (①): 21:00 "세 가지 지도" 반복 교체 3건 + 표지 AI 고지 테두리 (대표 "계속", 2번)
- 읽은 것: 10/11~10/17 예약 전체. 21:00 인스타·스레드는 10/11~10/16 6일 모두 "세 가지 지도로 보면 이래요" 틀, 10/17만 무료 한 줄 사주. 같은 날 12:00 릴스와 블로그도 같은 틀이라 틀이 하루 세 번 반복됐다
- 바꾼 것: 10/12 선택형 질문(불·물·흙 번호 고르기), 10/14 두 가지 읽기(식은 걸까 쉬는 걸까), 10/16 오해 풀기(혼자가 편하면 사람이 싫은 걸까). 인스타 3장(표지 C1/C2/C3 + 본문 2, 샘플 글꼴·크기)·스레드는 글만. 생성 `content/night_sets_w41.py`, `TOPIC_SETS=night_sets_w41 TOPIC_OUT=2026-w41night python3 pipeline/topic_carousels.py`(7장을 그려 앞 3장만 쓴다), 이미지 `2026-w41night/`
- 남긴 것: 10/11·10/13·10/15 밤은 세 가지 지도 그대로(대표 형식 유지, 3일 1회 비율). 10/4~10/10 밤 21:00 6개도 같은 틀이다(아직 안 바꿈)
- 고친 것: 밝은 옷 표지에서 AI 고지(회색 22px)가 거의 안 읽혔다(밝기 114~197). 표지 고지에 어두운 테두리와 밝은 글자색을 넣었다(`topic_carousels.py` CONVERT_JS). 이 변경은 이전 표지(10/7·10/11·10/17)에도 적용해 Metricool 6건을 새 이미지로 바꿨다. 10/4 표지는 어두운 옷이라 그대로 둔다. **앞으로 표지는 AI 고지 읽힘을 이 방식으로 확인한다**(정·병·무 샘플은 어두운 옷이라 문제 없었음)
- 확인 못 한 것: 불·물·흙이 센 사람의 행동 문구(1번·2번·3번 매핑)는 이미 예약된 글의 설명 범위에서 가져온 것이고 엔진으로 검증한 값이 아니다. 새 계정이라 반응 데이터가 없어 틀 교체가 낫다는 근거도 아직 없다(2주 뒤 같은 요일 비교)
- 남은 것: 10/4~10/10 밤 6개 틀 교체 여부, 10/18 이후 두 주 재설계, 21시->17~19시 시험(문구 "매일 밤 9시" 78건), 성과 스냅샷, 초안 검토 2건, 클립 date, n28 함께 볼 글

### 10/4 새벽 (①): 3번 - 10/18~10/31 두 주 재설계 + 블로그 원고·클립 연결·스티커 점검 (대표 "계속, 블로그 예약 일정·원고·클립·스티커도 검토 반영")
- 계획 문서: zaoseon-site `ops/content_plan_log.md` 7번(현황, 고친 것, 14일 표, 판단 필요). 블로그 12:00 글 n34~n46 가제·운명학·SNS 21:00 틀을 짝지어 둠
- 점검에서 찾은 문제: `naver/links_plan.py`의 클립 올릴 날이 앱의 새 일정과 달라(계 10/9->10/20, 신 10/7->10/13, 임 10/8->10/16, 갑 10/17->10/23, 을 10/21->10/27 등) 검사는 통과해도 n26·n29·n31·n33이 발행 전에 없는 클립을 \"넣으라\"고 안내했다. 고침: CLIP 날짜 11건, EMBED 4건, LATER 5건, `clip_links.json` 문구. `naver/apply_links_26_33.py`로 n26~n33 원고 8개 다시 생성(site 저장소 `public/naver/`, 실행 전 `ln -s <site> /home/claude/zaoseon-site` 필요)
- 규칙(추가): 일정이 바뀌면 `links_plan.CLIP`의 올릴 날부터 앱 일정과 맞춘 뒤 apply 스크립트를 돌린다. check()는 CLIP 날짜가 틀리면 못 잡는다(날짜를 입력값으로 믿는다)
- 하지 않은 것: 대표가 이미 예약한 글(n02~n25) 날짜 이동 없음(SNS와 이미 1:1), 10/4~10/10 SNS 밤 6개 틀 교체(블로그와 1:1이라 보류)
- 다음: n34~n41 원고 제작(10/12 월요일 예약분), 해당 글 연결 클립 SOP(`content/clips_sop.py`) 추가, 10/19 이후 SNS 낮 슬롯(월 주간 기운·화/금 일간·수 릴스·목/토 띠) 확인, 성과 스냅샷, n28 함께 볼 글 확인

### 10/4 새벽 (①): 블로그 n34~n37 제작 (대표 "계속", 7번 계획의 첫 묶음)
- 산출: `naver/build_naver_34_37.py`(내용), `naver/build_naver_34_41_defs.py`(정의 + 세 지도가 아닌 글용 `free()`), `naver/rebuild_34_37.py`(실행: 정사각 대표 이미지 + 컴팩트 본문 이미지). 이미지 `naver/img/naver_z34~37_*.jpg`, `thumb_sq.py` SER_HOOK 34~37 + n35·n36 kick 개별, `series.json` 34~37. 원고 페이지 site `public/naver/n34~n37.html`
- 연결표: `links_plan.py` TITLE·REL·EMBED에 n34~n37 추가(n34->n15·임 클립, n35->n29, n36->n31·정 클립, n37->n25·신 클립). 적용은 `apply_links_26_33.py`(범위를 n26~n37로 넓힘). 실행 전 `ln -sfn <site> /home/claude/zaoseon-site`
- 오류 수정: `cross()`가 "공통점를"을 만들었다. 원고 n26~n37은 "~에 대해"로 고쳐 다시 생성, 정의부(16_22·34_41_defs)도 고침. **이미 예약된 n16~n25는 같은 오류가 있다(대표 판단 필요)**
- 다음: n38~n41 원고(10/23~10/26), 글 연결 클립 SOP 영상(n34~n41) + `clips_sop.py`·`clip_links.json` + ③에 `_redirects` 요청, 두 번째 묶음 n42~n46(10/26~10/31)

### 10/4 새벽 (①): 이미지·원고 전수 점검 (대표 "해상도, 레이아웃, 폰트, 폰트 크기, 줄 간격, 줄바꿈 다 확인해. 예약 글은 내가 확인")
- 점검표: `pipeline/QA_CHECKLIST.md`(앞으로 예약 전에 매번 확인)
- 찾아서 고친 것
  1. 블로그 본문 이미지(표·해 볼 것)가 640x280이라 폰에서 흐렸다 -> 1280x600(2배), 큰 글 27·작은 글 20(640 기준)으로 키우고 높이 280->300(두 줄 간격 확보), 4:4:4 저장. CTA 배너도 960x300을 줄여 쓰던 것을 1280x400으로 직접 다시 그림(`naver/compact.py`)
  2. n26~n33 대표 이미지가 800x800이었다 -> 1080x1080으로 다시 생성
  3. 대표 이미지 부제가 "사주 · 별자리 / · 숫자로"처럼 `·`로 시작해 끊겼다(n37 등 `char_top` 배치) -> `thumb_sq.split_sub`(· 묶음 유지, 균형 분할), 공통 부제 "숫자를 겹쳐 읽었어요"로 바꿈. 강조 밑줄이 "끝" 받침에 붙어서 22px 아래로
  4. 캐러셀 표지 줄바꿈: "나는 어느 / 쪽이었나요?" -> "내 선택은 / 몇 번일까요?", "사람이 싫은 게 / 아니에요" -> "싫은 게 아니라 / 충전 중이에요"
  5. 캐러셀 JPEG가 4:2:0(quality 93)이라 색 글자 가장자리가 번진다 -> `subsampling=0, quality=97`로 전부 다시 그림, Metricool 11건 새 주소(96be619)로 교체
  6. n35 원고에 82·72·85자짜리 한 줄이 있었다 -> 문장 분리(66자 이하)
- 되돌린 것: `rebuild_26_33.py`가 빌더 안의 옛 날짜로 n33을 10/17로 되돌렸다 -> 빌더·published.json·pages.json 모두 10/16 12:00으로 복구, `git diff`로 일정 변화 없음 확인
- 확인한 것(변화 없음): 캐러셀 표지 글꼴 크기 113/108/94·부제 66/43은 정(C1)·무(C3)·기(C2) 기준 세트와 같다. 사이트 블로그 원고 문장 줄 나눔은 페이지가 문장마다 줄을 바꾼다
- 확인 못 한 것: Naver·Instagram 화면에서 실제로 보이는 모양(폰에서 직접 못 봄), 대표가 이미 예약한 n16~n25 이미지 해상도(확인하지 않았고 건드리지 않음)

### 10/4 (①): 예약 글 n16~n25 고치기 목록 (대표 "폰에서는 잘 안되네, 해상도 안 좋은 건 사실. 어디에 뭘 바꿔야 할지 정리해 줘")
- 대표가 이미 예약·발행한 n16~n25 10편은 내가 못 고친다. 고칠 곳 = 본문 첫 문단의 "공통점를"(1곳) + 본문 이미지 2장(표·해 볼 것, 960x480 -> 1280x600) + 맨 아래 CTA 배너(960x300 -> 1280x400). 대표 이미지(sq_nXX 1080)는 이미 충분
- 새 이미지: `naver/img_fix/naver_zNN_b.jpg`·`_c.jpg`(NN=16~25), 배너 `naver/img/naver_cta3_1초무료풀이.jpg`. 목록 페이지(아티팩트): https://claude.ai/artifact/DwE9AYAPnqzSAoihyiMqY4 (폰에서 이미지 길게 눌러 저장)
- 만드는 방법: `build_naver_16_22.py`·`23_25.py`를 N.table/N.rows 를 compact 2배판으로 바꾸고 경로를 `/img_fix/`로 돌려 실행(MP.add 무력화, MP.PUB 임시 파일). **주의: `build_naver_23_25.py`에 n11 등 날짜를 10/13으로 바꾸는 옛 블록이 있어 그대로 돌리면 pages.json이 망가진다(이번에 git checkout으로 복구).** 앞으로 이 빌더를 직접 돌리지 않는다
- 못 한 것: n02~n15(띠별 운세·소개 글)의 이미지는 점검·교체하지 않았다. 대표 폰 화면에서 실제로 무엇이 안 되는지(저장·복사·보기) 아직 모른다
- (10/4 대표) 지금 PC가 없고 폰에서는 예약 글 수정이 잘 안 된다고 함. 결정: n16~n25는 폰에서 문구 1곳("공통점를")만 시도하고, 배너·이미지 교체는 PC가 생길 때. 새 글 n26 이후는 처음부터 새 이미지. 앞으로 대표에게 "글 수정"이 필요한 안내는 PC 필요 여부를 먼저 말한다

### 10/4 (①): 블로그 n38~n41 제작 (대표 "진행해", 7번 계획 첫 묶음 마무리)
- 산출: `naver/build_naver_38_41.py`, `naver/rebuild_38_41.py`, 이미지 `naver/img/naver_z38~41_*.jpg`(대표 1080, 본문 1280x600), 원고 페이지 site `public/naver/n38~n41.html`. 연결표(links_plan) TITLE·REL·EMBED 추가: n38->n12·경 클립, n39->n19·계 클립, n40->n28·기 클립, n41->n32·무·신 클립. `check()` 위반 0건, 일정 변경 없음(`git diff` 확인), 줄 길이 66자 이하
- 글: n38(10/23 금, 상강 18:37·개의 달·전갈자리 시작 = 황경 210도) 사주·별자리 / n39(10/24 토) 육효·사주 / n40(10/25 일) 당사주·사주 / n41(10/26 월) 사주·별자리·수비학
- 고친 것: n39 대표 이미지가 "기다리다 / 지치는"으로 의미 단위가 끊겨서 "연락이 안 와서 / 지치는 이유"로 바꿈
- 못 한 것: n34~n41 글 연결 클립(영상) 8편 + `content/clips_sop.py`·`clip_links.json` + `_redirects`(③), n42~n46(10/26~10/31) 원고

### 10/4 (①): 글 연결 클립 8편 n34~n41 (대표 "선택 제시할 땐 권장안과 근거 붙이기" -> 클립을 먼저 하기로 하고 진행)
- 선택 근거: 클립 영상 제작이 가장 오래 걸리고(1편 50초 렌더, 음악 포함 ~1분) n34 클립이 10/18 저녁부터 필요하다. n42~n46 원고는 10/19 월요일 예약분이라 뒤로 미뤘다
- 산출: 장면표 `content/clips_motion_w41.py`(clip_motion 의 hook/point/close/check_row/cta, 12초), 영상 `clips_sop/n34~41-c1_12s.mp4`(음악 포함 -19dB, 원본 `*_nomusic.mp4`), 썸네일 `*_thumb.png`. 유형: 질문형 n34·n38·n40 / 오해 교정형 n35·n37·n41 / 체크리스트형 n36·n39. 올릴 날: 글 발행일 20:00(n34 10/18 … n41 10/26)
- 등록: `content/clips_sop.py` CLIPS 8편 추가 + **기존 10편에 `date` 채움**(n22 10/10, n26 10/11, n27 10/12, n28 10/13·15·17, n30 10/14, n33 10/17·19·21 = links_plan 과 같은 값), `clip_links.json`, `links_plan.CLIP` 8줄, `reel_swaps.json`(앱 새 영상). `links_plan.check()` 위반 0건
- 규칙: 영상은 `pipeline/clip_motion.py`로 만들고(`python3 /tmp/render_one.py <id>` 형태, 1편씩 `timeout 280`), 음악은 `clip_music.PLAN`에 항목을 더해 `add_music`. **한 명령에 여러 편을 몰아 돌리면 300초 제한에 걸려 중간 파일이 깨진다**. `clip_sop.py`의 `__main__`은 placeholder scenes까지 렌더하므로 실행하지 않는다. fluidsynth·mido는 이 환경에 apt/pip로 설치해야 했다
- 겹치는 날: 10/23에 갑(甲) 일간 클립과 n38 클립이 같은 날 20:00이다(대표가 하루 2편 올려야 함)
- 못 한 것: 클립을 앱에서 실제로 열어 보는 확인(③ 갱신 뒤), n42~n46 원고

### 10/4 (①): 블로그 n42~n46 제작 (대표 "진행해", 7번 계획 두 번째 묶음)
- 산출: `naver/build_naver_42_46.py`, `naver/rebuild_42_46.py`, 이미지 `naver/img/naver_z42~46_*.jpg`(대표 1080, 본문 1280x600), 원고 페이지 site `public/naver/n42~n46.html`. 연결표 TITLE·REL·EMBED 추가: n42->n34·임, n43->n18·병, n44->n36·없음, n45->n35·기, n46->n41·무. `check()` 위반 0건, 일정 변경 없음, 줄 66자 이하
- 글: n42(10/27 화) 자미두수 복덕궁·별자리 / n43(10/28 수) 사주 오행·별자리 원소 / n44(10/29 목) 육효·하락이수 / n45(10/30 금) 사주 오행·별자리 원소 / n46(10/31 토) 자미두수 명궁·신궁·별자리(핼러윈)
- 바꾼 것(계획 대비): n43은 계획의 사주·별자리·수비학 세 지도 틀을 쓰지 않았다. n30(병화·양·사자·사수·5번)과 매핑이 거의 같아져서 불·물·흙 세 가지 소비의 모양으로 다시 짰고 수비학은 뺐다
- 확인 못 한 것: 복덕궁을 "마음의 여유와 정신적인 쪽을 보는 칸"으로 쓴 것은 자미두수 통설이고 engine/ziwei.py에는 칸 이름만 있다(의미 설명 없음). 사실 검증이 필요하면 감수 자료를 찾아야 한다
- 못 한 것: n42~n46 글 연결 클립 5편, n34~n41 월요일 10/12 예약 확인

### 10/4 (①): 글 연결 클립 5편 n42~n46 (대표 "그래")
- 산출: 장면표 `content/clips_motion_w42.py`, 영상 `clips_sop/n42~46-c1_12s.mp4`(음악 포함 약 -19dB), 썸네일. 유형: 오해 교정형 n42·n45 / 질문형 n43·n46 / 체크리스트형 n44. 올릴 날: 글 발행일 20:00(10/27~10/31). `clips_sop.py` 23편 전부 date 있음, `clip_links.json`·`links_plan.CLIP`·`reel_swaps.json` 등록, `check()` 위반 0건
- 고친 것: n45 장면의 배터리 위젯이 "69%"를 보여 줘서(근거 없는 숫자) 체크 줄로 바꿈. n43 장면 3의 제목이 칩과 같은 말을 되풀이해 "세 가지예요"로 줄임. n43 썸네일이 "쓴 / 이유에서"로 끊겨 "후회의 모양은 / 세 가지예요"로 바꿈. 기존 n40 클립도 배터리 위젯에 퍼센트가 나온다(이전 승인 스타일이라 그대로, 필요하면 같은 방식으로 바꿀 것)
- 주의: 같은 클립을 다시 렌더한 뒤 음악을 입힐 때는 옛 `*_nomusic.mp4`를 먼저 지워야 한다(`add_music`이 옛 원본을 재사용한다). 음악 스크립트는 장면표 모듈(`clips_motion_w42`)을 먼저 import 해야 한다
- 겹치는 날: 10/27에 을(乙) 일간 클립과 n42 클립이 같은 날 20:00이다
- 못 한 것: 앱에서 실제로 열어 보는 확인, n34~n46 폰 재생 확인

### 10/4 아침: 데이터 시리즈 첫 편 (콘텐츠_원칙 반영: 여섯 운명학 고르게, 상황·감정 단위, 데이터 근거)
- 근거 `content/cross_data/`(무작위 3,000명, 사주-별자리 같은 방향 13.5% 등). 설계안 시리즈 6개: ①100명 중 N명 ②내 안에서 갈리는 날 ③여섯 지도 한 장 ④정월이 점쳐 본 한 장(육효) ⑤밤의 별 이야기(자미두수·점성술) ⑥수의 얼굴(수비학·당사주). 사주만 다루는 글 50% 이하, 2주 안에 운명학마다 1건 이상. "수린"은 설정서 초안 이름일 뿐 실제 캐릭터는 정월
- 대표 지시(10/4): AI 고지 문구에 집착하지 않는다(인스타·스레드 AI 레이블 이미 적용). 새 캡션에 AI 고지를 더 넣지 않는다
- 만든 것: `pipeline/data_reels.py` -> `2026-w42reel-data/ig/vs14.mp4`("100명 중 14명", 샘플 서체·v5 간격·음악). 인스타 10/4(일) 12:00 + 스레드 12:30 예약, 앱 새 영상 구역(reel_swaps.json `data-vs14`) 등록
- 주의: 이 숫자는 엔진의 의미축 환산 기준이라 캡션에 방법(무작위 3,000명, 엔진 환산)을 밝히고 학술 근거처럼 쓰지 않는다

### 10/4 (①): 세션 간 일정 교차 점검과 정정 (대표 "세션마다 기준이 달라 또 꼬였다, 정리 필요")
- 확인한 원본: Metricool 10/4~10/31 직접 읽음, `reel_swaps.json`, `naver_clip_kit.json` rec, `clips_sop.py` date, `data/schedule/schedule.md`·`problems.json`, `docs/수정기록.md` D-31~D-34, ③의 to-content 최신 요청
- 찾은 것: (1) **Metricool은 10/18 이후가 비어 있지 않다.** 10/31까지 옛 계획(9/29~10/3 생성)이 있다. 내가 10/17까지만 읽고 7번 계획의 SNS 열을 \"새 계획\"처럼 썼다 -> `content_plan_log.md` 13번에서 정정 (2) 블로그·SNS 같은 날 같은 주제 짝은 10/18·10/20 밤·10/23만 맞는다 (3) `reel_swaps.json`의 띠·갑·을 날짜가 옛 계획이라 앱 새 영상 탭이 틀렸다 -> Metricool 실제 예약으로 고침, 말·양·닭·돼지 띠 릴스 4편은 미예약이라 wait (4) ③의 일정 점검은 \"그 시각 아무 예약이나 있는지\"만 봐서 내용 어긋남을 못 잡는다, 14일 창 때문에 을 10/27 릴스를 못 본 오탐 추정 (5) 대표 이미지·함께 볼 글(daepyo, ③ 열림)과 내 n16~n25 고치기 목록이 같은 글을 두 곳에서 고치게 함
- 고친 것: reel_swaps 날짜, `links_plan.CLIP` 날짜를 원본에서 읽게(`_sync_dates`), `ops/README.md`에 일정 원본 표·규칙 3개, to-dev 옛 [열림] 취소, ③에게 [알림]
- 규칙(내 쪽): **계획을 세우거나 현재 상태를 말하기 전에 Metricool(날짜 범위 끝까지)과 원본 파일을 직접 읽는다.** 계획 문서는 의도이지 상태가 아니다
- 결정 대기(대표): (a) 블로그와 주제가 안 맞는 SNS 21:00(10/19·21·22·24·25)을 블로그 주제 카드로 교체하고 빈 10/26~10/31 21:00을 채울지(11건, `night_sets` 방식으로 3장 카드+스레드) (b) 말·양·닭·돼지 띠 릴스를 11월 목·토에 예약할지 (c) 예약 글 수정 목록 통합

## n26~n33 원고 다시 쓰기 (10/3 대표 승인: AI 운영 7가지 점검글을 보고 "이런 식으로 안 하고 있는 거지" -> 예약 전 원고부터 적용)
- 진단: 원고 39편의 문장 30%(2,383개 중 727개)가 다른 글과 똑같았다. n26~n33은 462개 중 190개(41%)가 같았다(인사·읽는 법 8문장·글 순서·개수 설명·질문 하나·마무리가 `cross()` 틀에서 그대로 나옴). 글끼리 닮은 구조가 검색·독자 모두에게 약하다는 점검.
- 고침: `naver/rewrite_26_33.py` - 글마다 다른 사실(사주 글자·별자리·숫자·같은 말/다른 말·해 볼 것·질문)은 기존 데이터 그대로 쓰고, 틀 문장은 글마다 새로 쓴 문장으로 교체(인사·결론 안내·소제목 6개·세 지도 읽는 법·개수 설명·"선택의 영역"·"다른 말도"·무료 풀이 안내·마무리). 이전 글을 보지 않고 쓴 문장만 남겼고, 면책 문장 "이 글은 재미로, 그리고 나를 돌아보는 계기로 읽어 주세요."만 8편에 같게 둔다(의도). 결과: 412문장 중 다른 글과 같은 문장 10개(2%).
- 점검 도구(읽기 전용): `naver/dupcheck.py`(문장 겹침), `naver/qa_posts.py`(금지어, 공백 포함 1500자, 이미지 수·파일, 연결 문구 1개와 연결 글, 첫머리 결론, 글 안 반복, 제목·태그·시각·대표 이미지 불변, 목차=소제목, links_plan 규칙). 일부러 망가뜨린 글로 검사기가 문제를 잡는 것을 확인했다. 글을 고칠 때마다 `qa_posts.py`를 처음부터 다시 돌릴 것(원칙 7).
- 이번에 점검으로 잡은 진짜 문제: 연결 문구(👇)가 본문에 두 번 들어감(저장 함수가 자동으로 붙이는데 본문에도 붙였음) -> 제거. n33 "충전 방식이 다를 뿐이에요."가 한 글에 두 번 -> 고침. n28 소개 문장이 첫 장면과 같은 말 반복 -> 고침.
- 사실 대조: 새로 쓴 숫자·규칙 31건을 계산으로 확인(별자리 날짜 범위를 사이트 표와, 수비학 합산식, 화개 띠 묶음이 삼합 4칸 간격과, 상생·상극 순서, 별자리 4원소). 불일치 0.
- 남은 것: 예약 완료된 n02~n25(문장 겹침 높음)는 건드리지 않았다(대표가 고른 글만). 글 전문은 대표가 직접 읽어야 한다(원칙 4) - 앱 원고 페이지에서 전문을 볼 수 있다.


## n16~n25 원고 다시 쓰기 (10/3 대표 "할 거면 다 해" - 예약 완료 글 중 겹침이 가장 큰 10편)
- 대상 판단: 예약한 n02~n25 중 문장 겹침이 큰 글은 n16~n25(42~48%)뿐이었다. n08~n10은 9~19%(2027 정미년·띠 설명 같은 사실 문장), n11~n15는 4~7%라 그대로 둔다. n02~n07은 pages.json에 본문이 없어(이전 방식으로 만든 글) 이 환경에서 점검·재작성 불가 - 겹침 여부를 모른다.
- 방법: `naver/rewrite_16_25.py` - rewrite_26_33.py와 같은 방식(글마다 다른 사실은 그대로, 틀 문장은 글마다 새 문장). 시각·제목·태그·대표 이미지·예약 완료 표시는 그대로 두고(`done`·`dt` 문자열 복원), 함께 볼 글은 links_plan.REL_FIX의 계획한 새 연결로 바꿔 본문 교체 한 번에 연결 문구까지 바뀐다. 옛 틀의 조사 오류 "공통점를"도 사라짐.
- 결과: 문장 겹침 528개 중 15개(2%)(면책 문장·별자리 소제목 한 줄·연결 문구). 점검: `naver/qa_posts.py [옛 pages.json] n16 n17 ...`(글 번호를 받고, 예약한 글은 REL_FIX 기준, 예약 완료 표시 유지까지 확인) 전부 통과, 사실 대조 31건(별자리 날짜 범위·수비학 합산식·역마/도화 표를 삼합 규칙으로) 불일치 0, 글 3편 전문 읽음.
- 대표가 할 일: 이 10편은 네이버에 이미 예약돼 있어 **본문을 한 번씩 교체**해야 한다(일괄 복붙은 불가능 - 네이버에 일괄 수정이 없음). 방법: 앱의 `zaoseon.com/naver/daepyo.html` 작업판 카드의 "새 본문 열기 · 복사" -> 원고 페이지에서 "본문 전체 복사" -> 네이버 수정 화면에서 **맨 위 대표 사진은 두고 그 아래 본문을 지우고** 붙여 넣기 -> 연결 문구 아래에 글 주소를 붙여 링크 카드 -> 예약 시각 그대로 저장. 네이버 편집기에서 붙여 넣은 이미지가 어떻게 올라가는지는 이 환경에서 확인하지 못했다.
- `publish_swap_page.py` 수정: 다른 세션이 n34~n46을 추가해도 안 깨지게(썸네일 파일이 있고 n26 미만인 글만 카드로).

### 10/4 (①): 블로그와 짝 맞춘 밤 21:00 카드 10건 + 미예약 띠 릴스 4편 예약 (대표 "진행해", 교차 점검 뒤 결정 (a)(b))
- 밤 21:00: 10/19 선택형(월요일 첫 마음) · 10/21 한 장면(게으른가 구간인가) · 10/22 오해 풀기(비교) · 10/25 되짚기 체크(가족 역할) 4개는 기존 \"세 가지 지도\" 글을 교체. 10/26 선택형(첫마디) · 10/27 한 장면(예민/감각) · 10/28 선택형(결제) · 10/29 되짚기(결정) · 10/30 한 장면(방전) · 10/31 질문(가면)은 빈 밤에 신규. 인스타 3장(표지+본문 2)+스레드 글. 문구·배정 `content/night_sets_w42.py`, 이미지 `2026-w42night/`(커밋 9ac7a28), 렌더 `TOPIC_SETS=night_sets_w42 TOPIC_OUT=2026-w42night [TOPIC_ONLY=날짜,날짜] python3 pipeline/topic_carousels.py`(`TOPIC_ONLY` 추가: 한 번에 3세트씩 돌려야 300초 제한을 넘지 않는다)
- 그대로 둔 밤: 10/20(n25와 같은 주제 세 지도), 10/23(상강, n38과 같은 주제), 10/24(무료 한 줄 사주 8번째, ②에 알린 이벤트)
- 띠 릴스 4편: 말 11/5·양 11/7·닭 11/12·돼지 11/14(목·토). 각 날짜에 08:00 인스타 캐러셀(`2026-w42/17·19·23·27_1~5.jpg`) + 08:00 스레드(`18·20·24·28.jpg`) + 12:00 TRIAL_REEL(`2026-w42/v3/reel_17·19·23·27.mp4`). 문구는 `content/build_2026-w42.py`의 `T` 목록과 같은 템플릿. 10/25 12:30 스레드의 \"띠 12개가 끝났어요\"는 사실과 달라 \"여섯 번째 띠까지\"로 고침
- 기록: `reel_swaps.json`(띠 4편 done+날짜, 밤 카드 10건 추가), `post_systems.json`(+10행×2채널+띠 12행)
- 못 한 것: 말·양·닭·돼지 띠 캐러셀·릴스는 이번에 열어 보지 않았다(전에 만든 파일을 그대로 씀). 10/20·10/24 밤의 \"매일 밤 9시\" 문구 78건 정리(별건)
- 대표 지시(10/4): 인스타·스레드는 플랫폼 AI 레이블이 이미 있으니 새 캡션·계획·설명에서 AI 고지를 더 넣거나 얘기하지 않는다

### 10/4 (①): 21시 -> 18:30 이동 시험 시작 (대표 "숫자 큰 의미 없다, 옮기고 결과 보는 게 맞다")
- 방식: **짝수 날짜 21:00 인스타·스레드를 18:30으로**, 홀수 날짜는 21:00 유지(2주 비교, 같은 요일·같은 틀끼리 비교). 옮긴 날: 10/4·6·8·10·12·14·16·20·22·26·28·30 (12일, 24건). 제외: 10/18(21:00 글 없음), 10/24(무료 한 줄 사주 이벤트, ②에 알린 시각), 10/10 21:30 \"돈 TOP3\" 2건
- 문구: \"매일 밤 9시\" -> \"매일 저녁\", \"내일 밤 9시\" -> \"내일 저녁\", \"금요일 밤\" -> \"금요일 저녁\". **아직 안 고친 것: 홀수 날짜 21:00 글과 다른 시각 글에 남은 \"매일 밤 9시\"(78건 중 이번에 고친 건 일부)**
- 비교 방법(2주 뒤 10/18 이후): 같은 요일·같은 틀의 18:30 글과 21:00 글을 도달·저장·댓글로 본다. 도달 데이터가 쌓이는지 Metricool 분석으로 확인
- 교훈: 지금은 데이터가 없으니 숫자를 기다리지 말고 옮겨 놓고 결과로 판단한다(대표 의견)

### 10/4 (①): 남은 "밤 9시" 문구 정리 (대표 "그냥 매일 저녁이라고 시간 빼고 고정")
- 규칙 고정: 새 글·이미지·영상에는 시각을 쓰지 않는다("매일 저녁", "내일 저녁"). `STRATEGY.md` "게시 시각 문구 규칙", 스크립트·원본 JSON 54곳 정리
- Metricool 고친 글: 낮 12시 릴스 10/5·6·7·9·11·12·13·14·16·20·21·23·27(13건), 21:00 인스타·스레드 10/7·9·11·13(8건). 짝수 날짜 18:30 이동 때 10/4·8·10·20 글도 함께 고침. 10/15·10/5·10/6·10/12·10/14·10/16 21:00 글은 문구가 없어 그대로
- 확인한 것: 일간 카드 마지막 장 이미지와 릴스 끝 화면(세 지도·일간·띠)은 모두 "다음 편"이라서 시각이 박힌 곳이 없다
- 못 본 것: 10/10 낮 릴스, 10/17 21:00(무료 한 줄 사주), 10/18 이후 낮 12:30 스레드 일부, 11월 이후 글에 문구가 남았는지(이번에 날짜 창을 이 범위까지만 읽음). 새 글은 위 규칙 때문에 생기지 않는다

### 10/4 (①): 네이버 원고 이미지 보강 (대표 "네이버 원고에 이미지가 부족해 보이지 않아?")
- 확인: n26~n46 원고는 본문 이미지가 3장(표·해 볼 것·배너)+대표 이미지 1장뿐이었다. **10/3 대표 요청 "이 글의 순서 다음, 1번 앞에 한눈에 보기 카드"가 n26~n33에 들어 있었는데, 내가 10/4 00:03 이후 `rebuild_26_33.py`로 원고를 다시 만들면서 빠뜨렸다**(원고 본문을 새로 만드는 빌더에는 카드 단계가 없었다). n34~n46은 처음부터 없었다
- 고침: `naver/add_intro_image.py`를 n26~n46으로 넓히고(두 지도 글도 처리, 1280x640, 요약 3줄·지도 줄이 로고와 겹치지 않게 글자 크기를 줄이고 쉼표 단위로 끊음), `apply_links_26_33.py`가 항상 먼저 `add_intro_image.main()`을 돌리게 했다. **원고를 다시 만드는 빌더(rebuild_*·build_*)를 돌린 뒤에는 반드시 apply_links를 돌려야 카드가 들어간다**
- 지금 원고당 이미지: 한눈에 보기 카드 + 세 지도로 본 표 + 해 볼 것 + 배너 = 본문 4장, 대표 1장. 이미 예약된 n08~n25는 손대지 않았다(대표가 PC가 없어 수정 불가)

### 10/4: 클립은 새 카드를 디자인하지 않는다 - 블로그 원고 이미지 + 캡션 (대표 지적 2건)
- 오늘(10/4 20:00) 올릴 게시물 클립 s10-p는 이미지 6장이 아니라 **그 이미지로 만든 영상**이어야 한다. 위 페이지 번호("1 / 6")와 "옆으로 넘겨서" 안내는 영상용에서 뺀다 → `NOPAGE=1 python3 pipeline/post_clip.py s10`(clips_post/s10_nopage/), `pipeline/images_to_clip.py`(이미지 → 1080x1920 영상, 음악 포함, 위 330px·아래 340px 비움) → `clips_post/s10_nopage/s10_clip.mp4`. post_clips.json s10-p에 video, reel_swaps.json `clip-s10-video`(앱 새 영상 구역)
- 글 연결 클립(n22·n26·n27·n30)은 "새로 만든 세 지도 카드 영상"이 아니라 **블로그 원고에 쓴 이미지(대표 이미지·한눈에 보기·세 지도로 보면·이번에 해 볼 것)에 캡션을 얹은 영상**이다 → `pipeline/blog_clips.py`. 기존 `2026-w42reel-new/naver/{first,secret,talk,heat}.mp4`는 쓰지 않는다. 앞으로 글 연결 클립은 이 방식으로만 만든다(원고에 있는 말만 줄여 캡션으로)


### 10/4: 블로그 링크 카드에서 대표 이미지가 잘림 (대표 지적)
- 원인: 함께 볼 글 링크 카드는 가로 약 1.67:1 틀이라 정사각(1080x1080) 대표 이미지를 위에서부터 60%만 보여 준다(스크린샷 실측: 카드 965x578). 큰 글자("6가지")가 아래에 있어 잘렸다
- 조치: `naver/make_wide_covers.py` - 정사각 대표 이미지를 1200x720 가운데 720x720에 그대로 놓고 양옆은 가장자리 색으로 채운 가로 판 `naver/img/wide/`(sq_* 34장, 아직 안 올린 글의 cover 38장은 pages.json cover를 wide로 교체). 앱 새 영상 구역 `blog-wide-covers`로 제공. 이미 올린 글은 대표가 네이버에서 대표 이미지를 바꿔야 한다. 앞으로 새 대표 이미지는 처음부터 이 가로 판 규격(가운데 정사각 안에 글자, 양옆 여백)으로 만든다

### 10/4: 블로그 원고 이미지 보강 (대표 지시: 게시물 클립에 쓰는 것과 별개로 원고에 이미지를 하나 더)
- `naver/add_extra_images.py`: n47~n63(정보 글)에 「이 글의 순서」 다음 1번 앞 한눈에 보기 카드(n26~n46은 add_intro_image.py가 이미 넣음), n26~n46(공통점 글)에 「3. 나는 몇 개나 겹칠까」(글마다 소제목이 다름) 앞 점수 카드 `naver_zNN_s.jpg`(원고의 🔹 줄을 그대로, 3~4줄). 원고 이미지가 n26~n46은 5장, n47~n63은 4장이 됐다. 원고 페이지는 `make_page.render_all()`로 다시 만들어 zaoseon-site public/naver에 반영(표지는 wide 판)
- 예약 끝난 글(n01·n03·n04·n10~n25·s10, 20편)의 대표 이미지는 네이버에서 대표가 바꿔야 한다(앱 새 영상 구역 `blog-wide-covers`). 링크 카드에 나오는 글만 바꾸면 되고, 블로그 홈은 정사각 가운데 자르기라 원래 이미지로도 문제없다

- 10/4 데이터 시리즈 2편 `2026-w42reel-data/ig/pair.mp4`("가장 닮은 운명학은?", 사주+하락이수 24% / 수비학+자미두수 13% / 우연 17%): 인스타 10/7(수) 08:00 + 스레드 08:30 예약, 앱 새 영상 `data-pair`. 근거는 content/cross_data/README.md. 다음 후보: 별자리별 사주 일치율(염소·황소 vs 천칭·물고기), 자미두수·육효·수비학 편

- 10/4 데이터 시리즈 3~5편: `data_reels.py`의 star(사주와 잘 맞는 별자리, 수 10/14 08:00)·ziwei(명궁 비어 있다면, 수 10/21 08:00)·dang(당사주 중심별, 수 10/28 08:00). 인스타 08:00 + 스레드 08:30 예약, 앱 새 영상 data-star·data-ziwei·data-dang. 자미두수·당사주는 무료 풀이에 없어 캡션에 "감정서에서 읽어 드려요"로 안내. 수요일 08:00은 데이터 시리즈 칸(10/7 pair, 10/14 star, 10/21 ziwei, 10/28 dang). 다음 후보: 하락이수 본괘(곤괘 6.2%), 육효, 수비학(분포가 고르게 나와 약함)

- 10/4 오후: 데이터 릴스 7번째 harak(하락이수, 수 11/11 08:00)와 일요일 투표 카드(vote_vs, 일 10/18 08:00, 스레드 08:30) 예약. 앱 새 영상 data-harak·vote-vs 등록. 투표 후속 결과 릴스를 만들어야 함(인계 문서 6번). 인계 문서 `docs/콘텐츠_제작_인계_2026-10-04.md` 갱신

- 10/4 저녁: 데이터 릴스 8·9번째 `alone`(사주만 혼자 다른 사람 37명, 일 10/25 12:00)·`four`(여섯이 다 같은 날, 일 11/1 12:00) 예약(인스타 12:00 + 스레드 12:30). 일요일 12:00은 데이터 릴스 칸으로 쓰고, 11/8 12:00은 투표 결과 릴스 자리로 비워 둠. 앱 새 영상 data-alone·data-four

- 10/4 저녁: 일요일 투표 카드를 **퀴즈 카드로 교체**(`2026-w42vote/quiz_four.jpg`, 정답 약 5명은 11/1 four 릴스). 이유: 댓글을 읽을 수 없고 반응이 적을 수 있어 결과 공개 약속을 못 지킴. 인스타 10/18 08:00·스레드 08:30 예약 2건의 이미지·캡션 교체, 앱 새 영상 quiz-four(vote-vs 삭제). 투표 결과 후속 불필요

- 10/4 저녁(문구): 퀴즈 카드·캡션에서 "정답은 11/1 데이터 릴스에서"를 **"정답은 11월 1일 릴스로 알려 드릴게요"**로 바꿈(대표 지시: 날짜는 슬래시가 아니라 "11월 1일"로, "데이터 릴스" 같은 내부 용어는 고객 글에 쓰지 않는다). 카드 이미지 재렌더(`quiz_four.jpg`), 인스타·스레드 예약 2건 교체. 공개 주소가 5분 캐시라 같은 파일을 고칠 때는 `?v=숫자`를 붙이고 공개 파일이 로컬과 같은지(`cmp`) 확인한 뒤 Metricool에 넣는다

- 10/4 저녁: **내부 용어 걷어내기**(대표 지시). 데이터 릴스 9편 화면 글자(kicker "자오선 데이터"→"숫자로 보는 운명학", "자오선 엔진 · 무작위 3,000명 시험"→"무작위 3,000명을 계산했어요", 육효 "동전을 2만 번 던져 봤어요", 마지막 "여섯 운명학 시험"→"여섯 운명학 이야기") 재렌더(`data_reels.py`), Metricool 예약 8편(인스타+스레드 16건)의 영상·캡션 교체(캡션: "자오선 엔진으로 무작위 3,000명을 돌려"→"…생년월일을 자오선으로 계산해", "의미축으로 환산한 값"→"자오선의 계산 방식으로 낸 결과예요", 하락이수 "(5의 기궁 방식 등)" 삭제), 열 가지 모음 슬래시 날짜→"10월 23일과 27일", 퀴즈 캡션 정리, 11/1 릴스 캡션에 "10월 18일 퀴즈의 정답은 4번, 약 5명이에요" 추가. 블로그 원고·캐러셀·클립 목록 파일은 내부 용어 없음(점검함). 발행 끝난 10/4 12:00 릴스만 남음(인계 문서 6번)

- 10/4 저녁: 같은 시각 겹침 정리(대표 승인): 가장 닮은 운명학 인스타 10/7 08:30, 열 가지 모음 인스타·스레드 10/11 08:30, 사주 혼자 다름 스레드 10/25 13:00(다른 세션 글은 그대로). 앞으로 08:00/12:00/12:30에 예약하기 전에 getScheduledPosts로 그 시각을 먼저 읽어 겹치면 30분 뒤로 잡는다

- 10/4 밤: 카드 고르기 릴스 2편(`pick_reel.py oct17|oct24`, 기존 안전 영역 틀·음악 포함, 소리 -19.7/-19.6dB). 인스타 토 10/17 18:00·10/24 18:00, 스레드 10/17 19:00(다른 세션 당사주 글이 18:30)·10/24 18:30. 풀이는 캡션에 공개(東 사주·西 별자리·數 수비학 각 한 가지 행동, 단정 표현 없음). 앱 새 영상 pick-1017·pick-1024. 남은 토요일 18:00: 10/31·11/7·11/14. 예약 전에 getScheduledPosts로 그 시각에 다른 세션 글이 있는지 읽었다

- 10/4 밤: 대표 질문("지금 현재 정리된 일정은 확인해서 반영한 거야?")에 대한 점검. 새 글을 만들 때마다 그 시각 창만 읽었고 **전체 일정을 다시 읽어 인계 문서와 맞추지는 않았다**. 앱 sns_plan(20:44)과 Metricool 직접 읽기로 확인: 11/14 돼지띠 중복 두 벌+쥐띠 이동, 스레드 12:30 같은 분 중복 10일, 10/31 12:00 인스타 겹침, 밤 테스트 시각 변경. 인계 문서 4번 표는 옛 스냅샷이라고 표시. **새 글을 만들거나 옮기기 전에 앱 sns_plan(또는 getScheduledPosts)으로 전체를 먼저 읽는다**

- 10/4 밤: ③의 OSMU 정리안(승인)·[작업 요청] 확인. ①이 한 것: 11/14 돼지띠 중복 정리(새 판 10/17로 이동, 옛 판 초안), 쥐띠 마지막 문구, 저녁 짝 글 2편(n34 10/18 21:00, n39 10/24 19:00). 남은 것: 네이버 띠 글 6편 원고. 인계 문서 8번에 정리

- 10/4 밤 늦게: ③의 요청 중 네이버 띠 글 6편 원고 완료: n64 호랑이(10/15)·n65 개(10/24)·n66 용(10/29)·n67 뱀(10/31)·n68 닭(11/12)·n69 쥐(11/14), 모두 21:00 planned. `naver/build_naver_64_69.py`(말띠 n59 틀·art() 사용). 지지 관계는 계산으로 검산(힘 쓸 달=합, 아낄 달=충·원진·해와 일치). 삼재 FAQ: 2027년 삼재는 亥卯未띠(돼지·토끼·양)뿐이라 이 6띠는 아님(호랑이·개 2016~2018→2028~, 용·쥐 2022~2024→2034~, 뱀·닭 2019~2021→2031~). `add_extra_images.py` 범위를 47~69로 넓힘. 사이트 `public/naver/n64~n69.html` 반영. 새 글의 함께 볼 글(related)은 앞선 띠 글(n08·n65·n66·n59·n68)로 걸었다(links_plan에는 아직 넣지 않음)

- 10/4 밤: 운영 방식 정리. `docs/콘텐츠_운영_규칙.md`(한 장: 기준은 앱 일정+Metricool, 역할, 주간 리듬, 요일 순환·균형, 제작 규칙, 점검, 못 하는 것)와 `pipeline/precheck.py`(video·text·schedule·slot·all)를 만들었다. precheck 첫 실행 결과: 영상 소리 문제 없음, 같은 분 겹침 14곳(스레드 12:30 다수, 10/16·10/30 18:30, 10/30 인스타 18:30, 10/31 인스타 12:00)과 하루 인스타 5~6개인 날 4곳(10/7·10/11·10/17·10/24). 일정 이동은 ③이 하므로 목록만 알림

- 10/4 밤: 대표 요청("사람이 안 봐도 검토 가능, 일정 확인·변경을 관리하는 프로세스/세션, 빨리 자동화"). `docs/일정_자동화_설계.md`(점검 자동 30분·안전 수정 3종 자동·승인 대기열·③이 일정 관리자 겸임)와 precheck `captions`(예약된 전체 글 본문 점검, 약속 문장의 슬래시 날짜만 잡도록 좁힘; 별자리 범위·주간 머리말은 제외)를 만들었다. 현재 예약 전체 글은 captions 통과. ③에 작업 요청(ops/to-dev.md). 대표 승인 대기

- 10/4 밤: **대표 승인(둘 다)**: ③을 일정 관리자로, 안전 수정 3종(같은 분 겹침 나중 글 30분 뒤로·완전 중복 초안·하루 인스타 4개 초과 알림만) 자동. 운영 규칙·자동화 설계 문서에 반영. ①은 첫 정리 목록 `docs/일정_겹침_정리안_2026-10-04.md`(14건)를 만들어 ③에게 넘김. 일정 이동은 ③만 한다(① 직접 이동 금지)

- 10/4 밤(점검): 대표 질문 "다른 세션이 정리해놓은 최종 정리안도 봤어?" - ③의 OSMU 정리안은 읽고 ①의 몫(돼지띠·저녁 짝 2·띠 글 6)을 끝냈다. **`먹히는_콘텐츠_분석`·`업로드시간_참고`는 이 시점까지 읽지 않았고** 읽어 보니 ①의 데이터 릴스 9편(교차 수치를 제목·첫 줄로 씀)이 "교차는 본문에, 제목·첫 줄은 자가진단" 결론과 부딪히고, 10/18 21:00 짝 글은 약한 시간대였다. 대표 판단 대기: 데이터 릴스 제목·첫 줄을 자가진단형으로 고칠지, 10/18 짝 글을 19:45로 옮길지(③이 옮김)

- 10/4 밤 늦게: 데이터 릴스 8편(pair·star·ziwei·alone·dang·four·liuyao·harak) 표지 제목·캡션 첫 줄을 자가진단형으로 교체(대표 승인). `data_reels.py` 표지 문구 8곳, 영상 재렌더(소리 -18.7~-20.2dB 통과, 얼굴 겹침 확인 후 둘째 줄을 짧게 고침), Metricool 인스타·스레드 16건을 uuid로 제자리 수정(고치기 전에 각 시각 창을 읽어 한 쌍뿐임 확인, 새 글 안 만듦), 퀴즈 정답 문구는 four에 유지(보기를 가나다라로 바꿔 퀴즈 번호와 안 헷갈리게 함). 다음 규칙: 교차·데이터 소재도 제목·첫 줄은 자가진단(번호 선택)으로 연다

## 10/7 낮: 네이버 70편 추가 - 생일 숫자로 보는 연애 스타일 (대표 "네이버 원고 템플릿에 적용")
- 글: n70 `생일 숫자로 보는 연애 스타일, 내 숫자 한 줄 풀이`, 11월 1일 12:00(그때까지 비어 있던 칸에만 넣음, 기존 예약은 하나도 안 옮김), 카테고리 운명학 입문, 연결 글 n07
- 숫자는 생명수(생년월일 전체를 더해 한 자리) = 무료 풀이·감정서·n53과 같은 방식. 처음 만든 안은 태어난 날(일)만 더하는 방식이라 n53·무료 풀이와 숫자가 달라 고침. 예시 계산(1995-3-19 -> 37 -> 10 -> 1, 1988-12-29 -> 40 -> 4)은 코드(`lifepath`)로 검산
- 생성: `SITE=<zaoseon-site> python3 naver/build_naver_70.py` (art() 틀, 이미지 `img/naver_z70_a·b·c·i`, 가로 대표 `img/wide/`, 작은 판 `img/m640/`). `add_extra_images.py` 범위를 47~70으로 넓힘, `links_plan.py` REL·EMBED에 n70 추가
- 점검: `qa_posts.py n70` 통과(2171자, 6개 소제목, 연결 글 1개), `dupcheck.py n70` 문장 겹침 11%(인사말·결론 안내 같은 공통 문장)
- 사이트 `public/naver/n70.html` 추가, 앞 글 n67의 '다음 원고' 링크가 n70을 거쳐 가도록 다시 그림. n39·n51 페이지는 연결 글 주소 자동 반영으로 바뀌어 이번 올림에서는 뺌(앱 동기화가 하면 됨)
- 남음: ①이 같은 날(11/1) 인스타·스레드·릴스·클립 주제를 이 글에 맞출지는 일정 관리자(③)와 정해야 함. 스마트블록 주제 확인은 못 함(태그는 플레이북 세트 B 기준). 릴스 구성안은 확인용 아티팩트 단계(아직 영상 아님)
- 10/7 낮(추가): n70 본문 이미지를 중간중간 배치 - 한눈에 보기(순서 뒤) · 1·5·7번 표(1번 소제목) · 숫자 세 개마다 요약 카드 3장(naver_z70_n1~n3, 1·2·3 / 4·5·6 / 7·8·9 뒤) · 이번에 해 볼 것(해 볼 것 소제목). 대표 이미지는 본문에서 빼고 따로 내려받음
- 10/7 낮(날짜 변경): n70을 11월 1일 12:00 → **11월 4일 12:00**(그때도 빈 칸)으로 옮김. 이유: 11/4 19:00 인스타 릴스가 연애 스타일 주제("연애할 때 먼저 식는 쪽…")라 같은 날 OSMU가 맞고, 11/1은 인스타·스레드가 교차분석 퀴즈 릴스라 주제가 달랐음. 기존 예약은 옮기지 않음(n70만 이동). 같은 날 스레드(11/3 20:30 비교 글)는 주제가 달라 ③과 정할 것

## 10/7 밤: 11월 콘텐츠 캘린더 정리본 (대표 "한 달 캘린더를 통합 검토해 빈 칸 없이 정리한 뒤 세부 기획·제작·예약")
- 파일: docs/콘텐츠_캘린더_2026-11.md, content/calendar_2026-11.json, 생성 content/calendar/. 화면 https://claude.ai/artifact/5kgx8ZSS8pjcVg4762kbCG
- 상태: 빈 칸 0, 잠금 40, 새로 만들 278. 기존 예약은 하나도 옮기거나 지우지 않음. 일정 이동이 필요하면 ③이 맡는다
- 다음(세부 기획 단계, 아직 시작 안 함): 1주차(11/1~7) 54칸부터. 먼저 앱 불일치 2건·11/4 낮 릴스·11/1 낮 글. 클립은 주 4편(월·수·금·일)으로 둠(대표가 폰 앱에서 직접 올리는 일이라)
- 10/7 밤(점검 보강): 2027 일간 오행 운세 글 5편이 11/24~28 닷새 연속이던 것을 11/24(불)·11/28(나무) 두 편으로 줄이고 나머지 흙·쇠·물은 12월로 이월(일간·띠 기계적 연속 금지). 연애·관계 주제 16 → 21/90(별자리 원소 글에 연애운 각도, 썸·화해 주제 추가)

## 10/7 밤: 1주차 시작 - 앱 불일치 2건 처리 (대표 "진행해")
- 수성 역행 2027 영상(new-sky-2027): 메트리쿨 예약 완료 - 인스타 릴스 11/6 12:00(id 390291324, 표지 시안 포함, 격자 표시 끔, AI 표시 켬) + 스레드 11/6 13:00(id 390291381). 캡션에서 AI 고지 문장은 뺌(10/4 지시). 계획 파일 상태 done
- 돼지띠 릴스(zodiac-27): 예약하지 않음. v3 영상이 명조 제목·검은 바탕·작고 얇은 글씨라 R05·R06·R12와 다름(말·양·닭·쥐띠 v3 4건은 이미 예약돼 있음 - 샘플 서체 재제작 여부는 대표 결정 대기 항목). 틀로 새로 만들어 11/13 20:00에 올리기로 하고 계획 파일을 wait로 둠
- 남은 1주차 우선 항목: 11/4 낮 릴스(숫자 연애, 생명수 방식), 11/1 낮 글(여섯 운명학 3,000명 데이터)

## 10/7 밤: 1주차 - 11/1 낮 글 n71 추가 (여섯 운명학이 같은 말을 하는 확률, 무작위 3,000명 계산 결과)
- 숫자는 content/cross_data/README.md 값만 사용(2·3·4·5·6개 모임 비율, 4개 이상 5.3%, 사주만 혼자 다른 36.5%, 뿔뿔이 62.5%, 별자리별 일치율). "엔진"은 쓰지 않고 "자오선의 계산 방식"으로 쓰고 학술 근거가 아니라고 본문·FAQ에 밝힘
- 같은 날 11/1 12:00 인스타 릴스·12:30 스레드(여섯 중 몇 개 퀴즈)의 정답 글. 연결 글 n46, QA 통과(1,883자), dupcheck 5%
- 발견: 캘린더 JSON의 연결 글 자동 배정(related)은 주제 어울림이 약함(n71에 n41이 배정됐던 것). 제작 때 글마다 사람이 고름, JSON의 related는 참고용으로만
- 진행 기록은 content/calendar/production_log.json, 화면에 "예약 완료"·"원고 준비됨"으로 표시

## 10/7 밤: 유입검색어 분석 반영 + 띠 릴스 재제작 승인 (대표 "권장안대로 승인", 캡처 17장)
- docs/유입검색어_분석_2026-09-29_10-06.md, content/inflow_2026-10/data.py. 캘린더 주제 9곳을 근거 줄과 함께 교체(화면 날짜 카드에 "근거" 표시), 띠 글 8편에 행운 한 줄, n71 제목에 세 운명학 이름
- 승인: 말·양·닭·쥐띠 v3 릴스 4편 + 돼지띠를 새 틀로 다시 만들어 같은 칸에 덮어쓰기(reel_swaps 메모에 기록). 아직 만들지 않음 - 다음 순서
- 대표 판단 대기: 양띠 글(n04, 11/7 네이버 예약됨) 앞당기기

## 10/7 밤: 운영 정본 v1 + 분석 문서 보관 (대표 "올려 준 문서는 정본이 아니어도 저장하고, 비교분석해서 정본을 만들어라")
- 보관: zaoseon-site docs/참고문서/ (통합 운영 매뉴얼·블로그 원고 템플릿·릴스 플레이북 PDF 원본과 글자 추출본, 표현가이드·세계관 프로젝트판). 파일은 고치지 않는다
- 정본: zaoseon-site docs/정본/자오선_운영_정본_v1.md, 대조 대장 docs/정본/규칙_대조_2026-10-07.md·.json(81개: 이미 같음 17·채택 3·수정 채택 32·기각 23·보류 6). 대표 화면 https://claude.ai/artifact/K5ozSfcoDBsDmhGdt1mKVo
- 우선순위: 법·규제 > 대표 확정(R01~R23·콘텐츠 원칙·운영 규칙) > 우리 실측 > 외부 권고(채택분만)
- 발견: 통합 매뉴얼의 하락이수·당사주 설명 오류, 블로그 예시 원고 계산 누락, 릴스 플레이북 계정 구간 오류, 세계관의 1인칭 인간 서사와 AI 고지 충돌
- 고침: n71 제목·표지에 쓴 '교차분석'을 뺌(제작 가이드 1-2: 제목·첫 줄에 쓰지 않음) -> 제목 '사주·점성술·자미두수가 같은 말을 하는 확률, 3,000명 결과'

## 10/7 밤: 권장안 7건 확정 + 피드·그리드 배치 규칙 (대표 "권장안대로", "피드나 그리드 배치도 고려해 캐릭터·배경색 구성까지")
- 확정: 복채 이벤트 하지 않음, 정월 1인칭 인간 서사 쓰지 않음, 모음형 글 하지 않음, 블로그 태그 '자오선'만 고정, 스레드 간격 그대로+지표 판단, R20 임시->확정(pipeline/rules.py·docs/확정규칙 수정), 양띠 글 11/7 그대로. 정본 §7 반영
- 새 규칙(정본 §3 '피드·그리드 배치'): 표지는 이웃 칸과 같이 본다. 인스타 그리드(3열 3:4, 릴스 숨김)는 세트 색(코랄·버건디/블루·네이비/민트·딥그린/금·딥퍼플)이 이웃과 달라야 하고 정월 얼굴 표지는 4칸에 1번 이하·얼굴 칸 이웃 금지, 블로그 목록은 오행 팔레트 이웃과 다르게·어두운 판 4~5개에 1개, 릴스는 장면 형태·마무리 5종 돌려 쓰기
- 칸 배정: content/calendar/grid_2026-11.json (plan_grid.py가 만듦). 새 블로그 52편·캐러셀 54장·릴스 50편에 표지 설계를 배정, 이웃 겹침 0. 화면 https://claude.ai/artifact/5iQoVyGrTybCRLR2KnZaSZ
- 발견: 이미 정해진 블로그 글 3곳이 이웃 팔레트 겹침(10/26 밤~10/27 밤 나무 3연속, 10/29 밤~10/30 낮 흙 연속, 10/30 밤~10/31 낮 어두운 나무 판 연속). 모두 예약 전(planned). 권장 수정 n42 물·n45 쇠·n46 밝은 물 - 대표 승인 대기
- 한계: 기존 예약 인스타 캐러셀 표지는 눈으로 확인 필요(메트리쿨 미디어를 받아 미리보기에 끼울 것), 블로그 기존 글의 오행 팔레트는 표지 색으로 짐작한 값

## 10/7 밤: 표지 겹침 보정(대표 "바꿀 수 있는 것 수정 적용")
- 실제 표지 이미지를 발행 순서로 겹쳐 보고 찾은 4곳을 고침(모두 네이버 예약 전): n46 어두운 판 -> 밝은 판(앞 글 n62가 어두운 판), n45 크림 -> 코랄(앞 글 n66과 같은 크림), n41·n43 얼굴을 v13_horn_glasses로(각각 n56·n58과 같은 얼굴). n40은 이미지가 이미 코랄이라 그대로
- 방식: naver/thumb_sq.py 끝에 보정 한 줄(T·DARK 덮어쓰기), 표지(naver_zNN_a.jpg)와 가로판(img/wide/)만 다시 그림, 사이트 public/naver/img/wide에도 복사. 글 안 '한눈에 보기' 카드의 얼굴은 이전 그대로
- 주의: thumb_sq.T·DARK(코드 기준)와 디스크에 있는 표지 이미지가 맞지 않는 글이 있다(예: n42는 T에서 밝은 판인데 이미지는 어두운 판). 겹침 점검은 코드가 아니라 이미지를 보고 한다. 앞서 색으로 짐작한 '3곳' 중 일부는 틀렸음

## 10/7 밤: 1주차 블로그 글 3편 + 띠 릴스 구성 그림 (대표 "바꿀 수 있는 것 수정 적용하고 말한 대로 진행")
- 새 글(모두 qa_posts·dupcheck 통과, 네이버 예약 전): n72 띠 궁합 제대로 보는 법(11/2 12:00, 연결 글 n06) · n73 날삼재 뜻(11/3 12:00, n54) · n74 2027년 수성 역행 날짜(11/6 12:00, n62; 같은 날 12:00 릴스·13:00 스레드와 짝). 생성 naver/build_naver_72_74.py
- 사실 검산: 띠 사이(삼합·육합·충·해·원진)와 삼재 해(해묘미 2025~27, 인오술 2028~30, 사유축 2031~33, 신자진 2034~36)는 코드 assert로 확인, 수성 역행·일식·사주 월 경계는 reel_swaps new-sky-2027(계산·천문 달력·NASA 대조)과 같은 값
- 띠 릴스 5편(말·양·닭·쥐·돼지) 새 틀 구성 그림을 앱에 올림(대표 승인 대기): https://claude.ai/artifact/CSAxkf1JuXZNMQJssNi5MS . 달력 장면 격자·노선도·막대·키네틱·점 격자, 돈·일·사람 체크·카드 뒤집기·좌우 비교·나무·큰 숫자, 마무리 5종, 정월은 말띠·돼지띠 마무리만
- 남은 1주차: 11/3 밤 만세력 보는 법, 11/4 밤 감정서 소개(가격·샘플·구성은 사이트 코드 확인 후), 11/5 낮 연애운 신호, 11/6 밤 사주 시간 환산표(출생 시각 기준 문서 확인), 11/7 낮 도화살, 인스타·스레드·릴스, 클립

## 10/7 밤: 띠 릴스 5편 제작 완료, 앱 '대기' 등록, 3장 밤 카드 지적 반영
- 제작: content/clips_motion_zodiac.py (기존 엔진 clip_motion 사용), 2026-motion/zodiac/{말·양·닭·돼지·쥐}띠.mp4(22초, 소리 있음)와 _cover.jpg. 음악은 말 맑은 팝·양 통통 마림바·닭 경쾌 신스팝·돼지 별빛 오르골·쥐 맑은 팝(music_log.json). 정월은 말띠·돼지띠 마무리에만(AI 표시 좌하단). qa_all 글·캡션 검사 통과(qa_all.py에 새 스크립트 추가), 장면별 세로 위치(475~1375, 가운데 910±35) 측정
- 계획 파일: reel_swaps.json zodiac-03·17·19·23·27을 status 'wait'로 두고 video/cover를 새 영상 주소로, old에 이전 v3 영상. 'wait'는 schedule_check가 보지 않아 불일치 목록이 생기지 않는다. 메트리쿨에는 옛 영상이 예약돼 있으므로 대표 확인 뒤 같은 칸 덮어쓰기(updateScheduledPost) -> 그 직후 status 'done'. 돼지띠(zodiac-27)만 메트리쿨 예약이 없고 올릴 날 11/13 20:00
- 남은 옛 v3 띠 릴스(앞으로 올라갈 것): 원숭이띠 10/22, 개띠 10/24, 용띠 10/29, 뱀띠 10/31 - 같은 옛 방식. 대표 승인 범위(말·양·닭·쥐·돼지) 밖이라 만들지 않았고 포함 여부 제안 필요
- 대표 지적(10/7): 캐러셀은 최소 7장이고 3장 밤 카드가 조언·마무리 없이 끊긴다. 정본 §4·§7-2에 반영, 3장 예외는 대표 결정 대기(권장: 예외 없음, 7장 밤 카드는 주 4회)

## 10/7 밤: 대표 '권장안대로'(2차) - 3장 밤 카드 예외 없음, 남은 옛 띠 릴스 4편 새 틀 제작
- 확정: 밤 캐러셀도 7장·주 4회(화·목·금·토, 정월 얼굴 표지 이웃 겹침 0이 되는 요일 조합을 35가지 중에서 골라 검산), 3장 밤 카드 만들지 않음. 캘린더 새로 만들 칸 258·잠금 46·빈 칸 0·점검 통과. 정본 §4·§7-2 반영
- 대표 문구 지시(10/7): SNS 제목·캡션에 '○○코어' 같은 트렌디한 표현을 섞기 - 정본 §7-2에 적음, qa_all에 '트렌디 표현 사용 규칙' 검사가 이미 들어와 있고 통과
- 띠 릴스 두 번째 묶음 제작: 원숭이띠(10/22)·개띠(10/24)·용띠(10/29)·뱀띠(10/31). 달력 장면 원형 시계·칩 두 열·세로 타임라인·물결선, 돈 일 사람 큰 동그라미 3·말풍선·계단·색 막대 목록, 마무리 5종 중 ⑤②④①. 정월 없음. 22초·소리 있음, 장면 위치 475~1375·가운데 910 근처 측정 통과. reel_swaps zodiac-21·25·11·13을 status 'wait'로 두고 video/cover를 새 주소로, old에 이전 영상
- 주의: 10/22 원숭이띠와 10/24 개띠가 가장 가깝다. 대표가 앱에서 확인하기 전에 그 시각이 되면 옛 영상이 올라간다 -> 확인 요청을 먼저

## 10/7 밤: 박스 안 글 정중앙 수정 (대표 "개띠 영상은 또 말풍선 박스 안에 텍스트 배치 중앙 아님")
- 원인: 박스 안 글을 시작 위치(yy+50)로만 놓아 한 줄·두 줄일 때 가운데가 어긋남. R18(박스 안 글은 정중앙)을 내가 새 장면에서 또 어김
- 고침: clips_motion_zodiac.py에 text_in_box(글 높이를 재서 박스 가운데에), group_in_box(제목+본문 덩어리를 가운데에)를 두고 개띠 말풍선·양띠 카드·닭띠 좌우 패널·용띠 계단·말띠 체크 목록에 적용. 개·양·닭·용·말띠 5편 다시 만들어 reel_swaps 주소 ?v=2
- 앞으로: 새 장면에서 박스(말풍선·카드·패널·알약·동그라미) 안에 글을 넣을 때는 반드시 text_in_box/group_in_box 사용. 도형 안 한자·월 글자는 anchor 'mm'으로 이미 중앙
- 돼지·쥐·원숭이·뱀띠는 박스 안 글이 없거나 anchor mm이라 그대로

## 10/7 밤: 원숭이띠 릴스 재구성 (대표 지적: 구성이 별로)
- 대표 요청 구성을 장면 8개로: 1 표지(키워드 '책임과 인정'·1980·1992·2004·2016년생·문장) / 2 왜 그럴까 / 3 힘 쓸 달·아낄 달(동그라미 안에 월이 다 있고 '힘 쓸 달' 글자와 해당 월이 금색으로, '아낄 달' 글자와 해당 월이 붉은 테두리·붉은 글자로 바뀌며 살짝 커짐, 2월 잘림 수정) / 4 돈 / 5 일 / 6 사람(한 장면씩) / 7 행운의 숫자(한 줄 해석: 5와 10은 흙의 숫자, 흙이 쇠를 받쳐 줌) / 8 마무리(올해 가장 무겁게 맡은 책임은 무엇인가요? -> 팔로우 -> 프로필 링크). 24.8초(25초 이내). content/clips_motion_zodiac.py build_monkey
- 행운의 숫자 해석 근거: 하도 숫자 1·6 물, 2·7 불, 3·8 나무, 4·9 쇠, 5·10 흙이고, 띠의 오행을 낳아 주는(상생) 오행의 숫자를 쓴다(쥐 4·9 쇠생수, 호랑이 1·6 수생목, 용·양·개 2·7 화생토, 뱀·말 3·8 목생화, 원숭이·닭 5·10 토생금, 돼지 4·9 금생수가 T와 모두 맞음)
- 남은 8편(말·양·닭·개·용·뱀·돼지·쥐)도 같은 문제(돈 일 사람이 한 화면, 행운의 숫자 장면 없음, 마무리 이해 어려움). 대표 확인 뒤 같은 구성으로 다시 만들 것(권장)

## 10/8: 대표 검토 의견(용띠 줄바꿈·차트-글 간격·박스 안 글 삐져나옴)을 규칙으로 확정 (R27~R32)
- 원인: R08(줄바꿈)·R09(차트 간격)·R18(박스 안 글 가운데)·R21(간격)이 이미 있었는데, 새 띠 릴스 장면을 공통 모듈 밖에서 직접 그려 어김(개띠 말풍선·용띠 계단·원숭이띠 동그라미 잘림). 규칙 층을 우회한 것이 문제
- 규칙: pipeline/rules.py R27 줄바꿈(뜻 단위·마지막 줄 3글자 이하 금지·줄 길이 60%) / R28 박스 안 글(정중앙+안쪽 여백 36·28px, 삐져나오면 멈춤, 44px 미만 금지, 좁은 칸 금지) / R29 간격·잘림(그림↔글 60px, 글 덩어리 40px, 도형 12px, 묶음 470~1350·가운데 910±15를 높이 합으로 계산) / R30 한 장면 한 정보 / R31 강조 전환 연출 / R32 대표 검토 의견은 같은 날 규칙·가이드·검사로 올리고 이미 만든 것 전체 재검사
- 도구: content/clips_motion_zodiac.py의 kbreak(뜻 단위 줄바꿈), box_text(넘치면 Lint 예외로 만들기 중단), stack_top(위·아래 끝·가운데 검산), zodiac_lint(장면별 끝 상태 측정). qa_all.py 글 검사에 '영상 장면 배치(R27~R29)' 항목 추가
- 새 틀(장면 8개): 용띠·원숭이띠를 이 틀로 다시 만들어 통과. 개·뱀·말·양·닭·돼지·쥐띠도 같은 CFG를 넣고 lint 통과(영상은 아직 이전 구성이라 다시 만들어야 함)
- 문서: docs/확정규칙(10/8 추가 절), docs/제작_가이드_확정판(10/8 추가 절), 정본 §3
- 남은 qa_all 걸림 2건(night-1018, pisces5-proposal 캡션)은 ③ 영역 항목
- 10/8: 개띠(10/24)·뱀띠(10/31)도 새 틀로 다시 만들어 ?v=4(대기). 말·양·닭·돼지·쥐띠는 CFG와 lint 통과까지 했고 영상은 아직 이전 구성 -> 다음에 렌더(날짜 순서 말 11/5, 양 11/7, 닭 11/12, 돼지 11/13, 쥐 11/14)

## 10/8: 띠 릴스 장면 10개로 재구성 (대표 "표지랑 두번째 장면에 하나로 때려박은 걸 일부러 숫자로 구분해 나눠줬다")
- 원인: 대표가 번호로 나눈 1 키워드 / 2 출생연도 / 3 문장 / 4 왜 그럴까를 내가 표지 한 장면과 두 번째 장면에 묶어 만듦. 번호로 나눈 항목은 각각 한 장면이다(R30에 적음)
- 새 틀(scenes_of): 키워드 2.6초 / 출생연도 2.4 / 문장 2.8 / 왜 그럴까 4.3 / 힘 쓸 달·아낄 달 5.0 / 돈 3.2 / 일 3.2 / 사람 3.2 / 행운의 숫자 3.6 / 마무리 3.8~4.1 = 약 34초. 길이는 R13(문장 2초·낱말 1초 이상)대로 마지막 글이 나온 뒤 2초 이상 남게 계산
- 길이 결정 대기: 영상 길이 15~25초(확정판 §7) vs 대표 지정 장면 10개. 권장 띠 릴스 35초까지 허용(정본 §7-3)
- 렌더 요령: 한 번에 300초 제한이라 띠 하나씩 포그라운드로(약 3.5분). 백그라운드(nohup)는 명령이 끝나면 죽어서 48바이트 껍데기만 남는다(파일이 이상하게 작으면 다시 렌더)
- 완료(10장면): 원숭이·개·용·뱀띠. 남음: 말·양·닭·돼지·쥐띠

## 10/8: 띠 릴스 9편 기획서 (대표 "다른 띠들도 마찬가지로 기획 좀 해라, 가이드 문서도 제대로 보고 반영")
- 기획서 화면 https://claude.ai/artifact/6hNVccX9fXrQThwhNsurYf : 띠마다 장면 10개 화면 문구·캡션 초안·트렌디 여부·연결 글. 영상 제작은 대표 확인 뒤(말·양·닭띠 이전 렌더는 문장 장면·트렌디 부제가 달라져 다시 만든다)
- 가이드 반영: 표현가이드(그 사람만의 문장=띠 관계, 행동 처방, 강점·주의 표시, 단정 완화: 쥐띠 '분명해요'→'기회가 보이는 해예요', 월 단위 행동은 캡션), 릴스 플레이북(키워드 장면=첫 프레임, 캡션 첫 125자 '2027년 ○○띠 운세'), R24·R25 트렌디(용띠 무지출 챌린지, 양띠 갓생: 작은 부제+캡션 첫 줄, 이웃 연속 아님, 갓생 근거 브라보 마이 라이프 2026-02-23, 점검 11/8; 나머지 7편은 평이한 말), 정월 세계관(대안 함께, 1인칭 서사 없음)
- 문장 장면(3): 원숭이띠 지정 형식 '~는 건 ~라는 뜻'을 9편에 적용. 데이터: content/clips_motion_zodiac.py CFG·PLAN·OVER·SUB, 캡션 content/calendar/zodiac_plan_captions.json, 트렌디 content/trendy_lines.json(zodiac-* 9칸 추가, trendy_audit 통과 10/44)
- 결정 대기: 영상 길이 약 34초(권장 35초까지), 달력 장면에 월별 행동 문구(권장 안 넣고 캡션에)

## 10/8: 표지에 트렌디 표현 배치 (대표 "트렌디 표현을 표지에 배치해서 후킹 될 수 있게 하자")
- 표지(1번 장면, 첫 프레임·썸네일) 맨 위에 주황 배지 '# 용어'를 올림(G_kw). R25: 큰 제목은 평이한 키워드 그대로, 트렌디는 작은 글(배지 68px), 배지 아래 한 줄 풀이(44px). 한 영상 하나
- 쓰는 영상 3편: 용띠(10/29) # 무지출 챌린지 / 양띠(11/7) # 갓생 / 닭띠(11/12) # 일잘러. 원숭이띠는 다음 날(10/23) 갑목 영상이 이미 트렌디 표현을 써서(이웃 연속 금지) 뺌. 9편 중 3편(33%), trendy_audit 통과(11/44)
- 일잘러 근거: 일상·직장에서 널리 쓰는 말(고구마팜 '일잘러 스킬셋' 분류 2026, 마케팅 용어 소개 글), 점검일 11/8. 새로 뜨는 밈은 유행이 짧거나 맥락이 안 맞아 쓰지 않음(2차 조사)
- 기획서 화면에 표지 미리보기 추가, 생성기 content/calendar/make_zodiac_plan.py(트렌디 목록·캡션 초안·화면 한 번에 생성)

## 10/8: 사운드 경쾌·발랄·상큼 (대표 "사운드들은 좀 경쾌한 톤으로 발랄하고 상큼한 느낌", R33)
- 원인: 10/5 '음악이 다 똑같다' 지적을 느린 곡(별빛 오르골 93·맑은 팝 105·피아노 로파이 등)을 섞어 풀어서, 새 띠 릴스가 느린 곡으로 만들어짐. music_plan.CAT 전 분류를 up(밝은 장조, 템포 114~124)만으로 바꿈
- 띠 릴스 9편 곡을 다시 고름(날짜 순): 원숭이 발랄 우쿨렐레 114 / 개 경쾌 신스팝 120 / 용 통통 마림바 118 / 뱀 상큼 팝 124 / 말 우쿨렐레 114 / 양 신스팝 120 / 닭 마림바 118 / 돼지 상큼 팝 124 / 쥐 우쿨렐레 114. 이웃과 곡·조 겹침 없음, 띠마다 씨앗(MUSIC_SEED)이 달라 리프 변주
- 앞서 만든 개·용·뱀·원숭이·말·양·닭띠 영상은 느린 곡이라 새 곡으로 다시 만들 때 교체(이미 저장소에 올라간 영상 포함). qa_all '음악 경쾌' 검사 추가
- 대표가 들을 수 있게 기획서 화면에 14초 미리듣기 9개 삽입

## 10/8: 배경 다양화 (대표 "배경도 좀 다양하게 여러가지 바꿔가면서 써주면 안될까?", R34)
- 원인: 모든 영상이 같은 남색 별빛 배경. 엔진 clip_motion.bg_static에 변주가 없었음
- 도구: clip_motion.BG_VARIANT / BG_VARIANTS(navy 기본·violet-moon·burgundy-sun·forest·teal). 기본값 navy라 기존 영상은 그대로. 채널 곱·더하기로 어둡게 색을 입히고(글자 대비 흰색 11~13:1, 금색 6.5~7.7:1), 달·해 소재는 화면 아래 UI 가림 구역에만 은은하게. 황도 차트(R22)는 그대로
- 띠 릴스 배정(날짜 순 5가지 돌려쓰기, 이웃은 다름): 원숭이 노을 버건디 / 개 달빛 보라 / 용 숲 딥그린 / 뱀 청록 바다 / 말 별빛 남색 / 양 노을 버건디 / 닭 달빛 보라 / 돼지 숲 딥그린 / 쥐 청록 바다. PLAN[n]['bg'], build_generic이 BG_VARIANT 설정
- qa_all '배경 다양' 검사 추가(이웃 배경 같으면 걸림). 기획서 표지 미리보기에 배경 반영
- 다른 영상(클립·카드 등)에 쓰려면 render 전에 clip_motion.BG_VARIANT를 정하면 됨(카드 배경은 template_engine이라 별도)

## 10/8: 표지에서 띠 이름을 가장 크게 (대표 "자기 띠에 더 관심이 갈텐데 띠가 잘 안보인다 크기가 작아서", R35)
- 표지(1번 장면) 크기: 띠 이름 176px 금색(가장 큼) > 키워드 92px > 한 줄 풀이 44px, '2027년'은 54px 작은 글, 트렌디 배지는 맨 위 68px 알약. 출생연도 장면 라벨도 84px
- 기획서 화면 표지 미리보기에 반영. 영상 제작 시작(권장안 확정 뒤): 곡 R33·배경 R34·표지 R35 적용

## 10/8: 띠 릴스 본제작 시작 (권장안대로 확정: 길이 35초 허용, 달력 월별 행동은 캡션에)
- 완료·올림: 원숭이(노을 버건디·우쿨렐레 114)·개(달빛 보라·신스팝 120)·용(숲 딥그린·마림바 118)·뱀(청록 바다·상큼 팝 124). reel_swaps zodiac-21·25·11·13 ?v=6 대기. 남음: 말·양·닭·돼지·쥐띠
- 사고: 문장 장면(3번)에 '
' 글자가 그대로 찍힘 - r''' 문자열로 코드를 쓰며 CFG hook의 줄바꿈이 역슬래시 두 개로 들어감. 개·용·뱀띠 영상과 기획서 화면에 나왔고 고침. 재발 방지: kbreak에서 글에 역슬래시가 있으면 Lint로 만들기를 멈춤
- 표지 띠 이름 176px(R35) 적용 확인

## 10/8: 띠 릴스 9편 본제작 완료(10장면·R33 곡·R34 배경·R35 표지)
- 올림·대기: 원숭이·개·용·뱀(앞서) + 말(별빛 남색·우쿨렐레 114)·양(노을 버건디·신스팝 120)·닭(달빛 보라·마림바 118)·돼지(숲 딥그린·상큼 팝 124)·쥐(청록 바다·우쿨렐레 114). reel_swaps zodiac-03·11·13·17·19·21·23·25·27 전부 status wait, video/cover ?v=6, old에 이전 v3 영상
- 확인 방법: 장면 프레임 10장씩 눈 확인, 소리 평균 -19~-20dB, 길이 34.1~34.4초, qa_all(글·음악·배경·장면 배치) 통과(캡션 2건은 ③ 항목)
- 다음: 대표가 앱에서 확인하면 메트리쿨 같은 칸에 덮어쓰기(updateScheduledPost, 캡션은 content/calendar/zodiac_plan_captions.json 초안 사용) 후 status done. 돼지띠(zodiac-27)만 메트리쿨 예약이 없어 11/13 20:00 새로 예약(인스타 릴스+스레드). 10/22 원숭이띠·10/24 개띠가 가장 급함
- 영상은 전부 2026-motion/zodiac/ (각 36~39MB). 렌더는 300초 제한이라 띠 하나씩 포그라운드

## 10/8: 본문 글자·원형 키움 (대표 "본문 텍스트 크기를 조금 더, 원형도 화면에 차는 느낌으로. 캐릭터 없을 땐 여백이 덜 느껴지게")
- 글자: 돈·일·사람 줄 62/50->74/62, 왜 그럴까 제목 92·줄 68/56, 행운의 숫자 74/64, 마무리 질문 72·프로필 50, 표지 한 줄 풀이 50, 출생연도 116
- 도형: 돈·일·사람 원 지름 280->최대 380(글 높이를 뺀 나머지 안에서), 행운 숫자 원 300->최대 380, 달력 시계 지름 580->656·월 원 100->116, 왜 그럴까 도형은 남는 높이만큼 키움(최대 430)·도형 기본 반지름 +15~25%
- 규칙 지킴: R21 위 470·아래 1350·가운데 910±15, 간격 60/40, 가로 x 50~900. zodiac_lint 통과(9편)
- 개띠 돈 문구 override(꼼꼼히 챙긴 계약이 돈을 지켜 줘요)를 영상 스크립트로 옮겨 기획서 화면과 영상이 같은 문구(이전 개띠 영상은 T 문구였음)
- 원숭이·개·용·뱀띠 다시 렌더 ?v=7, 남음 말·양·닭·돼지·쥐

## 10/9: 띠 릴스 5편 재제작 + 1주차 블로그 5편 (대표 "진행해")
- 환경: 작업 폴더가 비어 sns-images(sparse: pipeline content naver 2026-motion/zodiac characters fonts assets)·zaoseon-site(sparse: docs engine public data)를 다시 받음. 푸시는 세션에 저장소 추가(add_repo) 뒤에 됨. 사주 계산은 venv에 pyswisseph·ephem 설치(시스템 pip는 setuptools 충돌로 빌드 실패)
- 띠 릴스: 돼지·쥐띠를 글자·원형 키운 크기로 다시 렌더, 말·양·닭 포함 reel_swaps 전부 ?v=7(대기). 대표 확인 전이라 메트리쿨 덮어쓰기·돼지띠 11/13 20:00 예약은 아직 안 함(10/22 원숭이·10/24 개가 가장 급함)
- 블로그 n75 만세력 보는 법(11/3 21:00, 연결 n58) · n76 2027 신년 감정서 소개(11/4 21:00, n71) · n77 2027 연애운 신호(11/5 12:00, n70) · n78 사주 시간 환산표(11/6 21:00, n75) · n79 도화살 뜻(11/7 12:00, n77). 생성 naver/build_naver_75_79.py(assert로 예시 만세력 1995-05-15 15:52=乙亥 辛巳 丙午 丙申, 신시 시주 표, 정미년 십성, 도화 글자 검산)
- 사실 출처: 감정서 가격·구성·샘플·받는 날은 zaoseon-site public/report/index.html과 index.html FAQ(STANDARD 19,000/DELUXE 39,000/PREMIUM 59,000, A4 PDF 43~50쪽, 샘플 6쪽). 10월 얼리버드(14,900~)는 10/31까지라 글에는 넣지 않고 '신청 전 감정서 페이지 확인'을 적음. 시각 기준은 docs/문의대응_출생시각_기준.md(시계 시각 그대로, 밤 11시 이후 다음 날 일주)
- 검사: qa_posts 5편 통과, links_plan 위반 없음, dupcheck 중복 5~9%(공통 문구), natural_audit 0곳, 본문 이미지 경고 0, 표지·표·한눈에 카드 눈으로 확인. n76 글 제목은 격자의 '2027 신년 감정서에는 무엇이 들어 있나'에 '구성과 샘플 미리 보기'를 붙임(grid 제목 갱신 필요)
- 복사용 페이지: zaoseon-site public/naver/n75~n79.html + 대표 이미지(wide). n73→n75 다음 원고 연결. render_all은 data/naver_urls.json이 있어야 기존 글 링크가 안 사라짐(sparse에 data 포함할 것)
- 다음: 1주차 인스타 캐러셀(7장)·스레드·클립, 11/4 낮 숫자 연애 릴스

## 10/9: 1주차 캐러셀 표지 시안(제작 전 승인 대기)
- 정본 3 규칙대로 7장 전체 제작 전에 얼굴 없는 표지 6장 시안과 칸별 7장 문안을 만듦: 11/3 아침 날삼재(도형·차트)·11/3 밤 만세력(한자 曆)·11/5 밤 연애운(질문 글자)·11/6 아침 수성(큰 숫자 3번)·11/6 밤 시간 환산표(시계 도형)·11/7 밤 도화살(한자 桃). 세트 색은 grid_2026-11.json 배정(set 0=코랄·버건디, 1=블루·네이비, 2=민트·딥그린, 3=금·딥퍼플)
- 생성 content/calendar/cover_proposals_w1.py(표지 PIL, 문안 carousel_w1_text.json). 승인되면 같은 문안으로 7장을 만들고(편집기 렌더에 이 표지 종류를 추가해야 함) 스레드 7장·메트리쿨 예약. Pretendard에는 한자가 없어 괄호 한자는 표지 글에서 뺌
- 11/8·11/9 칸은 짝 블로그 글(2주차)이 아직 없어 이번에 만들지 않음

## 10/9 오후: 운영앱 일정 불일치 정리 + 네이버 대표 이미지 잘림 (대표 "일정 정리 진행해")
- 앱 불일치 2건은 **둘 다 점검 코드의 오탐**이었다. Metricool 실제 예약을 직접 읽어 확인: (1) 경(庚) 10/9 12:00 릴스는 올라가 있음(PUBLISHED). 점검이 앞으로 예약만 봐서 12시 뒤 16시 점검에서 "없음"이 됐다 (2) 10/24 인스타 5개 중 개띠 캐러셀(08:00)+개띠 릴스(12:00)는 한 세트인데, 세트 규칙이 TRIAL_REEL만 짝으로 셌다(10/8 이후 일반 REEL). 실제로는 4개.
- 고침: zaoseon-site `tools/schedule_check.py`(오늘 올라간 릴스 포함, 띠 글+REEL 한 세트) + 시험 3건 추가, 재실행 결과 불일치 0건. 커밋 52fc078.
- 네이버 대표 이미지: 2:1(960x480) 17편(n08~n19, n21~n25)이 목록 정사각 자르기에서 잘렸다. pages.json cover를 `wide/sq_nXX.jpg`(1200x720 가운데 정사각)로 교체, `qa_posts.py`에 규격 검사 추가. 이미 올린·예약한 글의 대표 이미지는 네이버에서 직접 교체해야 한다(브라우저 도구 연결 전).
- 일정은 하나도 옮기지 않았다. Metricool 예약 변경 없음.

## 10/9 저녁: 운영앱 요청·승인·제작 현황 (v108)
- 앱 '요청' 탭·'제작 현황' 탭, 모든 항목의 [💬 요청·수정·승인] 칸. 서버 새 배포 없이 메모 저장 기능에 글을 base64url 조각(`https://r/..`)으로 담는다(public/admin/rq.js, tools/rq_codec.py).
- 요청은 data.json 의 `requests`(약 30분마다 갱신)로 읽는다. 처리하면 `content/requests_state.json` 에 `{"<rid>": {"st":"작업중|완료|보류","msg":"한 줄"}}` 로 적는다. 앱이 이 상태를 보여 준다.
- 제작 현황은 달력(`calendar_YYYY-MM.json`)과 `production_log.json` 의 state("제작 중"/"원고 준비됨"/"예약 완료")로 계산한다. 작업하면 production_log 를 갱신할 것.
- type: new 새 요청, rev 수정 요청, ok 승인(swap/prop/ops 승인은 앱이 확인 표시도 같이 저장).

## 10/11: 릴스공장 스킬팩 캐러셀 분석 -> R52~R55 (대표 "전부 올리자")
- R52 문장 유형→장면 형태 표(`pipeline/scene_map.py`, 시험 `pipeline/test_scene_map.py`), R53 실제 화면 장면, R54 캐러셀 마지막 카드 2종, R55 만드는 방식 공개 캐러셀. 분석 문서: 프로젝트 `claude/릴스공장_스킬팩_캐러셀_분석_및_자오선_가이드_비교_2026-10-11.md`.
- 규칙·표·검사만 올렸다. 아직 안 만든 것: ① 실제 화면 장면 시범 1편(ilgan 녹화) ② 마지막 카드 2종 템플릿 ③ '만드는 방식 공개' 7장 시안. 모두 대표 승인 뒤 일반 장면으로.

## 10/11 운영앱 v112 (오늘/제작/성과/주문/더보기)
- 규칙 파일: zaoseon-site/public/admin/ops_rules.json (할 일 묶음·승인 경고 일수·요청 단계). 코드 수정 없이 이 파일만 고치면 된다.
- reel_swaps.json의 새 항목에는 `since`(만든 날짜 YYYY-MM-DD)를 꼭 넣는다. 승인함이 대기 일수를 보여주는 근거다.
- 요청 처리 후 content/requests_state.json에 st=완료 + msg를 쓰면 앱에 '반영 확인 대기'로 뜬다. 대표가 확인 버튼을 누르면 닫힌다.
- 요청 type `rule`(규칙으로 올리기)은 확인 후 pipeline/rules.py·가이드에 규칙으로 옮긴다(R32).

## 10/12 밤: 인스타 캐러셀 최소 7장(R58, 대표 20:56 "오늘 올라간 캐러셀도 왜 3장이냐… 표지·본문·CTA까지 최소 7장")
- 10/13~11/15 예약 인스타 캐러셀 중 7장 미만 18건을 7~8장으로 다시 그려 Metricool media만 바꿈(글·시각·설정 그대로). 3장 밤 카드 7건(10/14·18·19·21·25·26·28) → 7~8장, 5장 띠 카드 10건(호랑이·돼지·원숭이·개·용·뱀·말·양·닭·쥐) → 8장, 10/30 얼리버드 3장 → 8장. 옛 id→새 id는 `content/audit/carousel_replaced.json`.
- 글 `content/min7_sets_1012.py`(밤 1~3장은 기존 세트 그대로, 나머지는 짝 원고 n30·n34·n35·n36·n40·n41·n43, 띠는 build_2026-w42 T + 사이트 2027 띠 페이지, 얼리버드는 캡션·사이트 감정서 페이지). 렌더 `python3 2026-w43min7/build.py [MMDD,…]` → `2026-w43min7/cards/{MMDD}_{n}.jpg`(1080x1440, R46·R47 틀, 끝에서 두 번째 장 '이번 주에 해 볼 것 하나', 마지막 장 프로필 링크 1초 무료 풀이).
- 검사: `pipeline/carousel_rules.py`(렌더러 check_count, 폴더 check_dir, 예약 보관본 scan_archive). `qa_all.py`에 "인스타 캐러셀 7장 이상" 줄, `precheck.py carousel [폴더]`·`all`에 들어감. 새 캐러셀은 7장 미만이면 만들지도 올리지도 않는다.
- 남은 것: Metricool draft(초안) 상태 띠 캐러셀 4건(말 387754915·양 387755121·닭 387755377·돼지 11/14 387766170)은 발행되지 않는 초안이라 건드리지 않음. 1장짜리 단일 게시물 7건은 대상 아님(zaoseon-site ops/to-content.md 10/12 알림).

## 10/13 오전: 기준 확정·음악 R33 정리 (D-195)
- 엄격=새 영상, 완화=예약·발행본(대표 08:02). sub_rules.level_of / STRICT_IDS / content/audit/sub_base_1013.json. 새 영상 렌더하면 STRICT_IDS에 키 추가.
- 음악: pipeline/music_fix_1013.py(log/mux), music_log.json, qa_all R33 줄. 카드형 릴스 점검: pipeline/card_harvest.py --show.
- 미완: 게시물형 n27-c1·n30-c1 눈 점검, 초안 TRIAL_REEL 2건은 그대로.

## 10/13 오후 (D-196)
- R64 예외: 일간 릴스 고정 범례 "같은 색 =" 는 덩어리 수에서 뺌(코드·rules.py·가이드 모두 명시).
- R66 정리: "동전 3개는", 2027 하늘 "딱 3번", n28-c2/c3 알약 "3개". 남은 한글 숫자 소스(미예약 misc/카드고르기-oct31·nov7 "세 장")는 선택.
- ffmpeg acrossfade 버그: 같은 입력 라벨을 두 번 쓰면 소리가 4.2초만 남음. r11_tail.attach가 입력을 두 번 열도록 고침, r11_audiofix.py로 36편 복구. 예약 영상 약 57건이 짧은 소리였고 모두 교체함(커밋 55ba320 고정).
- 할로윈 음악은 추정(밝은 D장조 약 124~126 BPM)이며 확정 아님. 미교체.

## 10/13 낮 (D-198)
- 할로윈(=얼리버드 영상) 새 렌더 `pipeline/halloween_reel.py` → `2026-halloween/halloween.mp4`(18.8초, 경쾌 신스팝 D 126, music_log earlybird-halloween). Metricool 10/31 12:00 인스타 릴스 394556302(uuid 5059508727705455489)에 영상만 교체, 커밋 e2399a3 고정. 표 기준 R68.
- 카드 고르기 oct31·nov7 소스 '카드 3장'(영상 v3 다시 렌더, 미예약).

## 음악 라이브러리 (11/1 CT · 대표 17:18 "유행 음원과 비슷한 느낌으로 만들어 놓고 쓰자" → "진행해")
- 32곡 `assets/music_lib/*.mp3`(8장르×4, 약 32초, -14 LUFS) + 목록 `content/music_lib.json`. 유행 음원 결(장르·빠르기·리듬·악기)만 따르고 멜로디는 따라 하지 않는다. 근거 Buffer 10/14·SocialPilot 10/30 릴스 유행 목록.
- 음색 GeneralUser GS 2.0.3(상업 사용 가능). 저장소에 넣지 않음 — 다시 만들 때 `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/mrbumpy409/generaluser-gs /home/claude/mrbumpy409/generaluser-gs` 후 `python3 pipeline/music_lib_build.py`.
- **쓰기: 따로 할 일 없음.** `reel_music.compose`·`compose_up`이 11/5부터 자동으로 라이브러리 곡을 쓴다(`pipeline/music_lib.py`: 훅 시작부터 영상 길이만큼 자름, 최근 6편 쓴 곡 피함, 크리스마스 팝은 12월만). 11/2~4 릴스 첫 3초 실험은 옛 음악(변수 하나만). 옛 작곡기는 `ZS_MUSIC_LIB=0`.
- 대표가 zaoseon.com/naver/music.html 에서 [빼기] 한 곡(서버 naver:mlout-<곡>)은 zaoseon-site public/admin/data.json done 을 읽어 고르지 않는다 — 두 저장소를 /home/claude 아래 나란히 받아야 한다.
- 매달 1일: 유행 목록을 다시 보고 장르를 바꾼다(`G` 표).
- **11/1 17:39 대표 청취 결과:** 12곡 뺌 — 시네마틱 빌드업·가을 인디 어쿠스틱은 4곡 모두 빠짐(이 두 장르는 다음 갱신 때 만들지 않는다), 디스코 3·몽환 4·밝은 힙합 3·4. 남은 곡: 디스코·스피드업·밝은 힙합·뎀보우·몽환 16곡(+12월 크리스마스 4곡). `content/music_lib.json` status out 으로도 적어 둠.
- **11/1 17:50 2판(대표 17:42 "다들 비슷비슷, 기본적으로 경쾌하고 활기차게"):** `pipeline/music_lib_build2.py` — 장르 8개(디스코 펑크·케이팝 신스·스피드업·뎀보우·트로피컬 하우스·저지 클럽·펑키 팝·캔디 팝) × 3 = 24곡 `assets/music_lib/v2_*.mp3`. 곡마다 리드·화음·베이스·양념 악기·진행·훅 리듬·드럼 무늬가 다름(리드 24개 겹침 없음을 assert), 104~149 BPM, 첫 박부터 드럼·심벌, 패드 없음, 밝게·넓게, -13 LUFS. 1판은 status old(크리스마스 4곡만 12월용으로 유지). 대표 청취 카드 musiclib1101b.

## 11/1 19:45 ① 자동 (D-427)
- threads-fill-1113-1117(대표 11/1 15:11 승인) → Metricool 스레드 예약 412816558(11/13)·412816564(11/16)·412816569(11/17) 20:30. reel_swaps status done.
- 같은 띠 겹침 관문(K-160): zaoseon-site `tools/tti_dup_gate.py` — 띠 콘텐츠 만들기 전 `python3 ../zaoseon-site/tools/tti_dup_gate.py --check 소 instagram 2026-11-20`(걸리면 종료 1). 지금 겹침 0건. 띠 빌더에 before() 잇기는 다음.
- 다음 실행: plan_sns_1115_1128.json 대로 일간 3회차(11/18~27 8편) 카드·영상 + 목·토 2027 오행별(cover1030 틀).

## 11/2 11:45 ① 자동 — 일간 3회차 릴스 8편 (승인 대기 ilgan3-1118-1127)
- `2026-ilgan3/build.py`(cover1030 틀 첫 화면, 11초 장면 4개, 관문 before/after·K-138·after_video) · `captions.py`(capfix 틀, check 0) · 음악판 `music/`(ZS_MUSIC_LIB=1, 라이브러리 v2). 11/18~27 평일 17:00 후보.
- 승인되면: Metricool 17:00 빈 칸에 posts[] 그대로 예약(영상 music/ilgan3-*.mp4).
- 보류: 편성표의 목·토 2027 오행별 일간은 3회차와 같은 천간이 1~3일 안에 겹침(K-113) → 대표·CT 판단 대기. 편성표 '정정_1102' 참고.
- 이 컨테이너엔 fluidsynth·mido 가 없어서 apt fluidsynth fluid-soundfont-gm · pip mido 를 깔았다.

## 11/3 11:45 ① 자동 — 일간 3회차 모션 판 스토리보드(ilgan3m-sb-1103)
- ilgan3-1118-1127(정지 장면 4개)은 대표 반려(11/2 19:48 "심심하다") → 예약하지 않음. 대신 모션 판 스토리보드 승인 카드 `ilgan3m-sb-1103`(new).
- 빌더 `2026-ilgan3m/storyboard.py`: 3회차 문장 그대로, 편마다 장면 6개(표지 한자찍기 → 둘째 줄 → 기운그림 8가지 → 까닭 → 해 볼 것 → 끝), 18.5초. 장면 끝 화면을 motion_kit 로 실제로 찍어 시트로.
- motion_kit 선택 칸 추가(안 주면 전과 같음): 나타나기·낱말강조·줄바꾸기·가리개열기 `크기=`(제목 칸에서 한 줄 8자 넘는 글이 세 줄로 터지는 것 막기), 한자찍기 `위=`(0초 프레임에 훅과 안 겹치게).
- 알아 둘 것: 3회차 v_* 판(v_emerald·v_violet·v_choco)은 color_combos 에 모션 theme 이 없다 → 을 g_ivory · 정 p_purple · 무 y_olive. 낱말강조 '뒤' 글 앞 띄어쓰기가 화면에서 사라진다(낱말 끝에 붙여 씀으로 피함).
- 승인 뒤 할 일: 8편 영상(motion_kit 장면 페이지 → html_motion → 장면 끝= 넘김으로 이어 붙이기 → clip_v3_music) + 관문 → 영상 카드 → 승인 → Metricool 11/18~27 평일 17:00.
- 11/11 19:50 ① 자동: 메타 시험 광고 이미지 12장 `ads/2611_dapjang/stills/`(build.py — 첫 줄 6종 × meta_ad_feed 1:1·meta_ad_story 9:16, channel_specs 에 두 채널 더함, 정월 웹툰풍은 toon.py), 승인 카드 ad-dapjang-stills-1111(new). 릴스 실험 11/13·14·15 Metricool 영상 교체(대표 12:15 승인) → 424271212·424271584·424271610. push 403이라 zaoseon-site ops/pending_sns-images 패치 2개(c·d).

## 11/12 11:45 ① 자동 — 릴스 실험 11/16·11/17 두 편(승인 대기)
- `2026-reels-test/imgye/ad.html` → `reel_1116_imgye.mp4`: 형식 F(1·2 고르기)+정월, 임·계(물 기운). 문장은 11/16 예약 캡션·승인 스레드 그대로. 승인 카드 **reeltest-1116**(예약 416136346 영상만 교체, 캡션·시각 그대로). 승인되면 11/17 네이버 클립 v4-1117-imgye(n20)도 이 영상으로.
- `2026-reels-test/yeokma/ad.html` → `reel_1117_yeokma.mp4`: 형식 C(코드로 그린 평면 일러스트, 색 3개, 시차), 역마 띠 네 묶음 = 네이버 n21 = engine YEOKMA. 승인 카드 **reeltest-1117**(11/17 17:00 인스타 새 글, 캡션 capfix 0). 11/17 17:00 살아 있는 예약 없음(초안 416085623 만 있음, 안 건드림).
- 균형 관문 요령: 풍경(언덕)이 글 칸 안에 넓게 깔리면 '가운데'가 흔들린다 — 글 장면에서는 풍경을 빼거나 아래로 내린다. 도장 테두리를 기울이면 '붙음'에 걸린다.
- 이 컨테이너엔 mido 가 없어서 pip 로 깔았다(소리 붙이기).

## 11/14 19:45 ① 자동 — 릴스 실험 11/22 사주 시간표 퀴즈(승인 대기)
- `2026-reels-test/sigan/ad.html`(형식 F — 안전 영역 x60~900 안에 두 장 놓는 자체 `picks()`; FXK.pickCards 는 x 90~990 이라 가운데·간격 관문에 걸림, 시계판 `dial()` 24시간 판 열두 칸·자시는 밤 11시 시작) → `reel_1122_sigan.mp4`, 카드 reeltest-1122(new). 글은 zaoseon-site public/naver/n78.html 그대로.
- 승인 확인: reeltest-1121·threads-1121-dohwa·threads-1119-eul 아직 승인 없음(운영앱 완료 기록 checkList 직접 읽음).
- 이 클라우드: `pip install mido` 만 있으면 소리 붙이기가 돈다(음악은 assets/music_lib 라이브러리 곡이라 fluidsynth 없이 됨, 11/14 확인).

## 11/15 11:45 ① 자동 — 승인분 예약 3건 + 릴스 실험 11/23 일간 정(승인 대기)
- 운영앱 승인(11/14 20:08~09) 확인 → Metricool 예약: threads-1119-eul **428541361**(11/19 20:30) · reeltest-1121 **428541365**(11/21 17:00, 표지 1500ms) · threads-1121-dohwa **428541370**(11/21 20:30). 카드 done.
- reeltest-1122(11/22 17:00 시간표 퀴즈)는 아직 승인 없음 → 예약 안 함.
- 새 편 **reel_1123_jeong**(형식 C 그림, 판 v_violet, 글은 3회차 정 문장 그대로) → 카드 **reeltest-1123** new. 빌더 `2026-reels-test/jeong/ad.html`. 11/23 은 콘텐츠 계획상 스레드 칸 없음.
- 다음: 11/24~26 17:00 실험 편(3회차 무·기·경 칸, C 이틀 연속 금지 → B·E·A·D 중). 11/13 화개·11/14 불 48시간 숫자는 19:45 실행에서.

## 11/15 19:45 ① 자동 — 릴스 실험 11/24 일간 무(승인 대기) + 스레드 아침 일진 되살림(승인 대기)
- 승인 확인: reeltest-1122·1123 아직 new → 예약 안 함.
- 새 편 **reel_1124_mu**(형식 B 진짜 숫자: 60일 점 격자에서 무만 다섯째 칸 한 줄 = 60일 중 6일, 판 v_choco, 글은 3회차 무 문장 그대로) → 카드 **reeltest-1124** new. 빌더 `2026-reels-test/mu/ad.html`. 관문(안전·균형·K-211·K-213·기법)·content_audit 통과, 15초 60fps 48kHz.
- 콘텐츠 계획 6절 '스레드 08:00 아침 일진 + 기운 좋은 띠 3(11/16부터)' → 카드 **threads-am-1116-1122**(글만 7편, 원본 `content/threads_am/am_1116_1122.json`). thread_rules·natural_audit 0. 승인되면 다음 ① 실행이 Metricool 08:00 예약(지난 날짜 편 빼고).
- 화개(11/13) 48시간 숫자: 조회 118·3초 5.3% — 27시간 값과 같아 Metricool 갱신 안 됐을 수 있음(zaoseon-site data/릴스_공식.json).
- 다음: 11/25·11/26 17:00 실험 편(기·경 칸, B 이틀 연속 금지 → E·A·D 중), 11/14 불·11/15 삼합 48시간(11/16 실행), 승인분 예약. 이 실행 환경엔 mido 가 없어 `pip install mido` 필요했음(소리 붙이기).

## 11/16 11:45 ① 자동 — 승인분 예약 2건 + 릴스 실험 11/25 일간 기(승인 대기)
- 운영앱 승인 확인(public/admin/data.json done): reeltest-1122(11/15 17:24)·reeltest-1123(11/15 20:12) → Metricool 예약 **429524538**(11/22 17:00 시간표 퀴즈, 영상 v4) · **429524558**(11/23 17:00 정 그림, 영상 v2). 둘 다 인스타 릴스·피드 표시·표지 1500ms. 카드 done. 1122는 승인(17:24) 뒤 18:50 K-213 다시 렌더본(v4)이 카드 영상이라 그것으로 걸었음.
- reeltest-1124·threads-am-1116-1122 는 아직 승인 없음 → 예약 안 함.
- 새 편 **reel_1125_gi**(형식 E 단톡: 속마음 쾅·밭 고랑에 싹·할 일 알림 넷이 한 장으로 접힘·부탁과 답, 판 k_gold + 크림 면, 글은 3회차 기 문장 그대로) → 카드 **reeltest-1125** new. 빌더 `2026-reels-test/gi/ad.html`.
- 관문 요령: 말풍선 두 개만 떠 있는 순간에 위아래 여백이 사이 간격의 2.5배를 넘으면 '균형 리듬'에 걸린다 — 첫 장면은 한 개로 시작. 왼쪽 말풍선만 있으면 '가운데'가 왼쪽으로 쏠림 → 왼쪽 말풍선 x 를 130 까지 들임. 큰 그림 장면은 제목과 그림 사이·아래 여백이 비슷하게(c1 top 470, 고랑 935·1100·1265).
- **sparse 사본 주의:** `ads/` 를 sparse 목록에 안 넣으면 `ads/fx_log.json` 이 없어 기법 겹침 검사가 빈 기록과 비교하고(사실상 검사 안 됨), 렌더 끝에 기록하다 멈춘다. sparse 목록에 `ads` 를 꼭 넣는다. mido 는 `pip install mido` 필요.
- 다음: 11/26 17:00 실험 편(3회차 경 칸, E 이틀 연속 금지 → A·D·F 중), 11/14 불·11/15 삼합 48시간(오늘 19:45·내일 실행), 승인분 예약.
- 11/22 예약 작업: 보류분 20261122a(문체 v1.1 AI-04) fix_style_v11.py 로 최신 main 에 다시 적용(n95·98·93·94·103·99·101·104, n105·n107 은 이미 고쳐져 건너뜀)
