"""HTML 모션을 MP4 로 뽑는다 — 대표 10/16 오AI완 '클로드 모션그래픽 키트' 벤치마크.

가져온 것
  **모션을 HTML/CSS/JS 로 만든다.** 지금 우리 릴스는 PIL 로 그려서 글자가 떠오르는 정도밖에 못 한다.
  CSS 는 수십 개가 동시에 움직이고, 숫자가 올라가고, 선이 그려지는 것을 쉽게 한다 —
  K-073 2단('숫자·표가 쌓이는 과정')이 바로 그것이다.

**안 가져온 것 둘**
  ① 원문 프롬프트("showreel for a résumé. go all out")는 모션 디자이너 과시용이다.
     K-073 은 "움직임은 정보를 나르거나 스크롤을 멈출 때만 쓴다" 이다. 화려하기만 한 영상은 안 만든다.
  ② **화면 녹화로 뽑는 방법**(Cmd+Shift+5 · Xbox Game Bar). 사람이 15초를 손으로 녹화하고 잘라야 한다 —
     노가다이고, 길이·fps·규격이 매번 다르고, 화질도 떨어진다.
     우리는 Playwright 헤드리스 크로미움이 이미 있다. **프레임을 한 장씩 찍어 붙인다** —
     사람 손이 안 들어가고 길이·fps·크기가 정확하다.

HTML 쪽 약속 하나
  페이지가 `window.seek(t)` 를 내놔야 한다(t = 초). 렌더러가 프레임마다 이것을 불러 시각을 맞춘다.
  CSS 애니메이션을 시간에 맡기지 않고 우리가 시각을 지정하므로 **몇 번을 돌려도 같은 영상**이 나온다
  (화면 녹화는 그때그때 다르다).

사용: python3 pipeline/html_motion.py 파일.html 나갈이름 [--초=15] [--fps=30] [--소리=fun|love|data|없음] [--출력=경로.mp4] [--블러=4]
     python3 pipeline/html_motion.py 파일.html --확인=1.5,4,7.6,11.5      박자별 확인 컷 한 장(전체 렌더 전에 본다)
결과: 2026-motion/html/<나갈이름>.mp4 (소리 있음 — K-070)

11/10 보완(대표 "이 제작 기법도 콘텐츠 제작 파이프라인에 추가", 빌더 조쉬 모션 프롬프트 벤치마크)
  ① 소리를 붙인다. 전에는 소리 없는 mp4 만 나왔다(K-070 위반 위험). 음악은 music_plan(→reel_music) 그대로 쓰고
     — 음악 도구를 새로 만들지 않는다 — HTML 이 `window.SFX=[{t:초,k:'swoosh|tick|chime|press'}]` 를 내놓으면
     그 시각에 효과음을 얹는다. 소리는 48kHz(네이버 클립이 96kHz 를 거부, 11/5).
  ② 금지 검사: 시간이 seek(t) 밖에서 흐르는 것(CSS 애니메이션·transition·타이머·Math.random·Date.now)과
     빌더 조쉬 금지 목록 중 코드로 잴 수 있는 것(blur·glow 그림자)을 그리기 전에 막는다.
  ③ 확인 컷: 박자 시각 몇 개만 먼저 찍어 한 장으로 붙인다 — 360장 다 찍고 틀린 것을 알지 않게.
  ⑤ --블러=N: 한 프레임 안을 N장 찍어 평균(모션 블러). 빠른 움직임이 끊겨 보일 때만. 렌더 시간 N배.
  ④ render_html(html, 나갈경로, 초): motion_kinetic·motion_litho 등이 부르던 이름이 없어서 깨져 있었다. 되살렸다.
  만드는 법 정리: zaoseon-site:docs/제작_가이드라인_최종_2026-10-16.md 16절.
"""
import os, sys, json, re, shutil, asyncio, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import channel_specs as CS

CH = CS.CH["reel"]
OUT = os.path.join(ROOT, "2026-motion", "html")


async def _shoot(html, 초, fps, w, h, tmp, 한계, 구역, 블러=1, ch="reel", 고정없이=False, 표지채널=None):
    from playwright.async_api import async_playwright
    n = int(round(초 * fps))
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=["--force-color-profile=srgb", "--disable-lcd-text"])
        pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        await pg.add_init_script(_spec_js(ch) + ("window.__zsNoFrame=1;document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.bf{display:none!important}';document.head.appendChild(s)});" if 고정없이 else ""))
        await pg.goto("file://" + os.path.abspath(html))
        await pg.wait_for_function("typeof window.seek === 'function'", timeout=15000)
        # 글이 아래 고정 줄을 넘는지 **브라우저로 재서** 막는다.
        # 눈대중으로 여백을 맞추다 두 번 겹쳤다(10/16). 끝 시각에서 제일 아래 글의 바닥을 잰다.
        await pg.evaluate("t => window.seek(t)", 초 - 0.01)
        바닥 = await pg.evaluate("""() => {
          const els = [...document.querySelectorAll('.safe *')].filter(e => e.offsetHeight);
          return els.length ? Math.max(...els.map(e => e.getBoundingClientRect().bottom)) : 0; }""")
        if 바닥 > 한계:
            await b.close()
            raise SystemExit(f"[막음] 글이 아래 고정 줄을 넘어요 — 맨 아래 글 바닥 {바닥:.0f}px, "
                             f"넘으면 안 되는 선 {한계}px (하단 고정 줄 위 24px). "
                             f"{바닥 - 한계:.0f}px 줄이세요.")
        # 구역을 넘는지도 잰다. 아래 고정 줄만 보면 **구역끼리 겹치는 것**을 놓친다 —
        # 10/16 막대 세 줄이 '본문·그림' 구역을 166px 넘어 AI 고지 위로 올라갔는데 통과했다.
        if 구역:
            # 바깥 상자만 재면 안 된다 — 자식이 넘쳐도 부모 rect 는 그대로라서 놓친다(10/16).
            # 상자와 **그 안 모든 자손**의 바닥 중 제일 아래를 쓴다.
            잰것 = await pg.evaluate("""() => [...document.querySelectorAll('.mk[data-z]')]
              .map(e => {
                const all = [e, ...e.querySelectorAll('*')].filter(x => x.offsetHeight);
                return [e.dataset.z, all.length ? Math.max(...all.map(x => x.getBoundingClientRect().bottom)) : 0];
              }).filter(r => r[1] > 0)""")
            넘침 = [(z, b_, 구역[z]) for z, b_ in 잰것 if z in 구역 and b_ > 구역[z] + 1]
            if 넘침:
                await b.close()
                raise SystemExit("[막음] 구역을 넘었어요 — " + " / ".join(
                    f"'{z}' 바닥 {b_:.0f}px, 구역 끝 {끝}px ({b_ - 끝:.0f}px 넘침)"
                    for z, b_, 끝 in 넘침) + ". 글을 줄이거나 더 넓은 구역('마무리 카드')으로 옮기세요.")
        opts = []
        for i in range(n):
            if 고정없이:   # 프레임마다 페이지가 F.frame 에 넘긴 값(정월 장면이면 정월 AI 고지)을 적어 둔다
                await pg.evaluate("t => {window.__zsFrameOpt=null;window.seek(t)}", i / fps); opts.append(await pg.evaluate("window.__zsFrameOpt"))
            if 블러 <= 1:
                # 11/13 K-205: 클립은 첫 프레임이 표지 — 페이지가 window.coverT 를 내놓으면 0번 프레임은 그 시각 장면으로 그린다
                _ct = (await pg.evaluate("typeof window.coverT==='number'?window.coverT:null")) if (i == 0 and (표지채널 or ch) in ("naver_clip", "reel", "youtube_shorts")) else None   # 11/14: 인스타 릴스·쇼츠도 첫 프레임이 표지(가이드 "인스타 릴스도 같은 첫 프레임")
                await pg.evaluate("t => window.seek(t)", _ct if _ct is not None else i / fps)
                await pg.screenshot(path=os.path.join(tmp, f"f{i:05d}.png")); continue
            # 11/10 모션 블러(Prompt Motion 고친 쇼릴 프롬프트): 한 프레임 시간(셔터 절반) 안을 블러장 찍어 평균한다
            import numpy as np, io
            from PIL import Image
            acc = None
            # 11/14 K-205 구멍 막음: 기본 렌더는 블러 2장 경로라 coverT 가 0번 프레임에 안 먹었다(블러 1 경로에만 있었음). 표지 프레임은 블러 없이 그 장면 한 장.
            _ct = (await pg.evaluate("typeof window.coverT==='number'?window.coverT:null")) if (i == 0 and (표지채널 or ch) in ("naver_clip", "reel", "youtube_shorts")) else None   # 11/14: 인스타 릴스·쇼츠도 첫 프레임이 표지(가이드 "인스타 릴스도 같은 첫 프레임")
            if _ct is not None:
                await pg.evaluate("t => window.seek(t)", _ct); await pg.screenshot(path=os.path.join(tmp, f"f{i:05d}.png")); continue
            # K-294 빠른 순간만 모션 블러: 페이지에 window.FAST(FX.fast 로 적은 구간)가 있으면 그 구간 프레임만 셔터 한 프레임 4장 평균, 나머지는 선명하게 1장
            sel = await pg.evaluate("t=>{window.seek(t);return Array.isArray(window.FAST)?(window.FAST.some(r=>t>=r[0]-0.02&&t<=r[1]+0.02)?2:1):0}", i / fps)
            if sel == 1:
                await pg.screenshot(path=os.path.join(tmp, f"f{i:05d}.png")); continue
            nb, sh = (max(4, 블러), 1.0) if sel == 2 else (블러, 0.5)
            for k in range(nb):
                await pg.evaluate("t => window.seek(t)", (i + sh * k / nb) / fps)
                a = np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert("RGB"), dtype=np.float32)
                acc = a if acc is None else acc + a
            Image.fromarray((acc / nb).round().astype("uint8")).save(os.path.join(tmp, f"f{i:05d}.png"))
        await b.close()
    if 고정없이: json.dump(opts, open(os.path.join(tmp, "frame_opts.json"), "w", encoding="utf-8"), ensure_ascii=False)
    return n


BEAT = None   # K-294: tools/beat_grid.py 로 잰 {bpm, offset} — main 의 --음악=<파일> 이 채운다. 페이지는 F.BEAT.T(k)


# ===================== R01B B CORRECTION 01 — one renderer-owned script-reel identity (B-F01~08) =====================
# 대본 릴스(새로 만들거나 고친 출력)인지는 이 한 곳(대본_신원)에서만 정하고 모든 관문이 같은 값을 쓴다.
#  · 근거: 브라우저 SCRIPT(지웠다 다시 null 로 만든 것도 init 덫 __zsScriptSeen 으로 잡음) · HTML 소스의 SCRIPT 선언
#    (window.SCRIPT / window["SCRIPT"] / SCRIPT= 어느 철자든) · 렌더러 뿌리 specs/scripts/<HTML 이름>.json — 하나라도 있으면 대본 릴스.
#  · 대본 id 는 글자·숫자·_·- 만(경로 탈출 막음). 근거는 있는데 id 를 못 정하면 막음.
#  · 대본 릴스에 대한 예외는 '신뢰 외부 승인 연결'이 있어야 하는데 이 통합에는 없다 → 페이지가 낸 증빙(CORE_FX_SKIP _sha),
#    경로 이름만 맞춘 옛 승인(기존_승인_예외), 자기 선언(ZS_LOOK='legacy' · __zsJWOK), 환경 변수(ZS_SAFE_OK·ZS_FX_OK)는
#    대본 릴스 필수 검사를 줄이지 못한다(의존성: R01C 신뢰 승인 연결). 대본이 아닌 릴스·광고 경로는 예전 그대로.
_SCRIPT_DECL_RE = re.compile(r"""(?:\bwindow\s*(?:\.\s*SCRIPT\b|\[\s*['"`]SCRIPT['"`]\s*\])|(?<![\w$.])SCRIPT\b)\s*=(?!=)""")
_SCRIPT_LIT_RE = re.compile(r"""(?:\bwindow\s*(?:\.\s*SCRIPT|\[\s*['"`]SCRIPT['"`]\s*\])|(?<![\w$.])SCRIPT)\s*=\s*['"`]([^'"`]+)['"`]""")
_SID_RE = re.compile(r"^[0-9A-Za-z\uac00-\ud7a3_-]{1,80}$")
_SCRIPT_TRAP_JS = ("(function(){try{let v;Object.defineProperty(window,'SCRIPT',{configurable:true,enumerable:true,"
                   "get(){return v},set(x){v=x;if(x){window.__zsScriptSeen=String(x);(window.__zsScriptAll=window.__zsScriptAll||[]).push(String(x))}}})}catch(e){}})();")
# B-C02-F03: 지금 값·덫이 본 값 전부를 돌려준다(값이 둘 이상이면 충돌로 막음)
_SCRIPT_RT_JS = ("() => { const o=[]; const add=x=>{ if(x!==undefined&&x!==null&&x!==false&&x!=='') o.push(String(x)) };"
                 " try{add(window.SCRIPT)}catch(e){} add(window.__zsScriptSeen);"
                 " if(Array.isArray(window.__zsScriptAll)) window.__zsScriptAll.forEach(add); return [...new Set(o)] }")
_FX_RT_JS = "() => (Array.isArray(window.FX) ? window.FX.map(x => String(x)) : null)"


def _루트():
    """렌더러 뿌리(motion/ 의 부모) — specs/ 를 찾는 유일한 기준(HTML 위치로 짐작하지 않음, B-F01)."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _JS주석빼기(src):
    """대표 승인(B CORRECTION_02 정책 ①): 주석 속 SCRIPT= 로 대본 릴스로 잘못 보지 않게, 식별용 소스 검사 전에 주석만 뺀다.
    HTML 주석(<!-- -->)은 어디서나, //·/* */ 는 <script> 안에서만 뺀다(따옴표·백틱 문자열 안의 // 는 그대로 — 'http://…' 등).
    '·" 문자열은 줄바꿈에서 끝난 것으로 본다(덜 빼는 쪽 — 진짜 선언을 숨기지 않게). 실제로 실행된 대입은 브라우저 덫이 따로 잡는다."""
    src = re.sub(r"<!--.*?-->", " ", src, flags=re.S)

    def _js(t):
        out, i, n, q = [], 0, len(t), None
        while i < n:
            c = t[i]
            if q:
                out.append(c)
                if c == "\\" and i + 1 < n:
                    out.append(t[i + 1]); i += 2; continue
                if c == q or (c == "\n" and q != "`"):
                    q = None
                i += 1; continue
            if c in "'\"`":
                q = c; out.append(c); i += 1; continue
            if t.startswith("//", i):
                j = t.find("\n", i); i = n if j < 0 else j; continue
            if t.startswith("/*", i):
                j = t.find("*/", i + 2); i = n if j < 0 else j + 2; out.append(" "); continue
            out.append(c); i += 1
        return "".join(out)
    return re.sub(r"(<script\b[^>]*>)(.*?)(</script\s*>)", lambda m: m.group(1) + _js(m.group(2)) + m.group(3), src, flags=re.S | re.I)


def 대본_신원(html=None, pg=None, 이전=None):
    """B-F01·B-C02-F01/F03: 대본 릴스 여부·대본 id 를 정한다. 돌려줌 {script, sid, sid_raw, why, 후보, 충돌}.
    이전(같은 작업에서 먼저 정한 신원)을 받으면 그 근거·후보를 그대로 이어받는다 — 한 번 대본 릴스로 정해진 작업은 뒤 관문에서 비대본으로 바뀌지 않는다.
    후보(브라우저 지금 값·덫이 본 값 · 소스 선언 · 렌더러 뿌리 대본 표 이름 · 그 표의 id)가 서로 다르면 충돌 — sid 없음(막음)."""
    why, 후보 = [], []
    if 이전:
        why += [w for w in 이전.get("why", []) if w not in why]
        후보 += [tuple(x) for x in 이전.get("후보", [])]
    if pg is not None:
        rt = pg.evaluate(_SCRIPT_RT_JS)
        rt = [rt] if isinstance(rt, str) else list(rt or [])
        for x in rt:
            if x:
                후보.append((str(x), "runtime"))
        if rt and "runtime" not in why:
            why.append("runtime")
    if html:
        try:
            src = _JS주석빼기(open(html, encoding="utf-8").read())
        except Exception as e:
            src = ""; why.append(f"source-unreadable:{type(e).__name__}")   # 못 읽으면 대본이 아니라고 넘기지 않음
        if _SCRIPT_DECL_RE.search(src):
            if "source" not in why:
                why.append("source")
            후보 += [(m.group(1), "source") for m in _SCRIPT_LIT_RE.finditer(src)]
        stem = os.path.splitext(os.path.basename(html))[0]
        for c in dict.fromkeys([stem, re.sub(r"(_b\d+)?_v\d+$|_b\d+$", "", stem)]):
            if c and _SID_RE.match(c) and os.path.exists(os.path.join(_루트(), "specs", "scripts", c + ".json")):
                if "specs-json:" + c not in why:
                    why.append("specs-json:" + c)
                후보.append((c, "specs-json")); break
    후보 = list(dict.fromkeys(후보))
    ids = list(dict.fromkeys(x for x, _ in 후보))
    for x in [i for i in ids if _SID_RE.match(i)]:   # 대본 표 안의 id 가 파일 이름과 다르면 그것도 후보(충돌)
        try:
            _jid = json.load(open(os.path.join(_루트(), "specs", "scripts", x + ".json"), encoding="utf-8")).get("id")
        except Exception:
            _jid = None
        if isinstance(_jid, str) and _jid and _jid != x:
            후보.append((_jid, "specs-json-id:" + x)); ids.append(_jid)
    ids = list(dict.fromkeys(ids))
    충돌 = len(ids) > 1
    sid = ids[0] if len(ids) == 1 else None
    ok = bool(sid) and bool(_SID_RE.match(str(sid)))
    return {"script": bool(why), "sid": str(sid) if ok else None, "sid_raw": (ids if 충돌 else sid), "why": why,
            "후보": 후보, "충돌": 충돌}


def _신원_막음(신원, 관문):
    """대본 릴스인데 쓸 수 있는 대본 id 가 없을 때의 막음 문장(관문 이름만 다름)."""
    if 신원.get("충돌"):
        return (f"[대본] 대본 id 가 서로 달라요 — " + " · ".join(f"{p}={x!r}" for x, p in 신원["후보"])
                + f" — {관문}을 어느 대본으로 잴지 정할 수 없어 막음(B-C02-F03, 신뢰 연결은 R01C)")
    return (f"[대본] 대본 릴스 근거({'·'.join(신원['why'])})가 있는데 확인 가능한 대본 id 가 없어요(브라우저 SCRIPT 없음·지움·잘못된 id {신원['sid_raw']!r})"
            f" — window.SCRIPT='<대본 id>' 를 밝히세요. {관문}을 건너뛸 수 없어요(B-F01, 우회 차단)")


def _UI정책_문제(U):
    """B-C02 ④: rules_master reel.ui_look 이 비어 있지 않아도 대본 릴스가 쓰는 필수 항목이 빠지면 막음 — 기본값으로 채우지 않는다."""
    if not isinstance(U, dict) or not U:
        return ["reel.ui_look 을 읽지 못함"]
    out = []
    E = U.get("효과음")
    if not isinstance(E, dict) or not isinstance(E.get("금지"), list) or not E["금지"] or not all(isinstance(x, str) and x for x in E["금지"]):
        out.append("효과음.금지 목록 없음")
    V = U.get("음량")
    if not isinstance(V, dict):
        out.append("음량 표 없음")
    else:
        for k in ("BGM_LUFS", "더킹_LUFS", "더킹_어택_s", "더킹_릴리스_s", "효과음_dB"):   # B-C03-F03: 효과음_dB 도 승인 값 — 빠지면 0dB 로 채우지 않고 막음
            if not isinstance(V.get(k), (int, float)) or isinstance(V.get(k), bool):
                out.append(f"음량.{k} 없음")
    return out


def _FX정책_문제(R):
    """B-C02 ④: specs/reel_core_fx.json 이 대본 릴스 K-310 에 쓰는 필수 항목(UI룩 화면·소리 각 칸의 이름·마크·값, 박자 이름)."""
    if not isinstance(R, dict):
        return ["표가 객체가 아님"]
    out = []
    U = R.get("UI룩")
    if not isinstance(U, dict):
        return ["UI룩 없음"]
    화면, 소리 = U.get("화면"), U.get("소리")
    if not isinstance(화면, list) or not 화면:
        out.append("UI룩.화면 비었음")
    else:
        for i, x in enumerate(화면):
            if not isinstance(x, dict) or not isinstance(x.get("이름"), str) or not x["이름"] or not isinstance(x.get("마크"), list) or not x["마크"] or not all(isinstance(m, str) and m for m in x["마크"]):
                out.append(f"UI룩.화면[{i}] 이름·마크 빠짐")
    if not isinstance(소리, list) or not 소리:
        out.append("UI룩.소리 비었음")
    else:
        for i, x in enumerate(소리):
            v = x.get("값") if isinstance(x, dict) else None
            if not isinstance(x, dict) or not isinstance(x.get("이름"), str) or not x["이름"] or not isinstance(v, str) or not (
                    v == "CUTS" or (":" in v and all(p for p in v.split(":", 1)[1].split("|")))):
                out.append(f"UI룩.소리[{i}] 이름·값 빠짐")
    B = R.get("박자")
    if not isinstance(B, dict) or not isinstance(B.get("이름"), str) or not B["이름"]:
        out.append("박자.이름 없음")
    return out


def _신원_브라우저(html, 초, ch="reel", 이전=None):
    """B-C02-F02: 소리 없는 최종 출력을 만들기 전에 브라우저 신원(덫 포함)을 미리 잰다. 타임라인을 0.5초마다 훑어 늦게 생기는 SCRIPT 도 본다."""
    from playwright.sync_api import sync_playwright
    C = CS.CH[ch]
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": C["w"], "height": C["h"]})
        try:
            pg.add_init_script(_SCRIPT_TRAP_JS + _spec_js(ch) + "window.__zsNoBG=1;")   # B-C03-F02: 관문과 같은 페이지 환경(ZS_SPEC 등)
            pg.goto("file://" + os.path.abspath(html)); pg.wait_for_function("typeof window.seek === 'function'", timeout=15000)
            t_ = 0.0
            while t_ < 초:
                pg.evaluate("t => window.seek(t)", t_); t_ += 0.5
            return 대본_신원(html, pg, 이전)
        finally:
            b.close()


def _js문자열(tok):
    """B-F05(b1): 페이지 배열 글자 한 칸을 JavaScript 문자열로 풀어 읽는다(\\uXXXX·\\u{…}·\\xXX·\\n 등)."""
    s = tok.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "'\"`":
        s = s[1:-1]
    def _u(m):
        h = m.group(1) or m.group(2) or m.group(3)
        if h: return chr(int(h, 16))
        return {"n": "\n", "t": "\t", "r": "\r", "b": "\b", "f": "\f", "v": "\v", "0": "\0"}.get(m.group(4), m.group(4))
    return re.sub(r"\\u\{([0-9a-fA-F]+)\}|\\u([0-9a-fA-F]{4})|\\x([0-9a-fA-F]{2})|\\(.)", _u, s)


def UI룩():
    """rules_master reel.ui_look(대표 2026-11-27 'UI 인터랙션 룩'). 사본 엔진은 옆 저장소 kcos-motion 의 마스터를 읽고, 못 찾으면 빈 값(엔진 기본값)."""
    for r in (os.path.join(os.path.dirname(HERE), "rules", "rules_master.json"), os.path.join(os.path.dirname(os.path.dirname(HERE)), "kcos-motion", "rules", "rules_master.json")):
        try:
            return json.load(open(r, encoding="utf-8"))["reel"]["ui_look"]
        except Exception:
            continue
    return {}


def _spec_js(ch="reel"):
    """channel_specs 값을 페이지에 넣는다(window.ZS_SPEC) + 캔버스 글자 위치 기록기.
    11/11 대표 "채널 별 콘텐츠 안전영역 … 기억하지?": 캔버스 릴스 4편이 안전 영역을 안 지켰다.
    DOM 검사(.safe/.mk)는 캔버스 글자를 못 잰다. 그래서 fillText 를 감싸 글자 상자를 직접 잰다."""
    C = CS.CH[ch]; z = {r[0]: list(r[1:5]) for r in C["zones"]}
    spec = dict(safe=list(C["safe"]), top=z["상단 고정"], bottom=z["하단 고정"])
    return (("window.ZS_BEAT=" + json.dumps({"bpm": BEAT["bpm"], "offset": BEAT["offset"]}) + ";" if BEAT else "") +   # K-294 박자 격자(--음악)
            "window.ZS_UI=" + json.dumps(UI룩(), ensure_ascii=False) + ";" +
            "window.ZS_BRAND=" + json.dumps(브랜드(), ensure_ascii=False) + ";window.ZS_SPEC=" + json.dumps(spec) + ";window.__zsTxt=[];window.__zsFrame=0;"
            "(function(){const P=CanvasRenderingContext2D.prototype;['fillText','strokeText'].forEach(k=>{const o=P[k];P[k]=function(s,x,y,...r){"
            "try{if(!(window.__zsFrame||window.__zsBG)&&this.canvas&&this.canvas.isConnected&&this.globalAlpha>0.15&&String(s).trim()){const m=this.measureText(s),T=this.getTransform(),"
            "w=m.width,al=this.textAlign,x0=al==='center'?x-w/2:(al==='right'||al==='end')?x-w:x,a=m.actualBoundingBoxAscent,d=m.actualBoundingBoxDescent,"
            "bx=[[x0,y-a],[x0+w,y-a],[x0,y+d],[x0+w,y+d]].map(([px,py])=>[T.a*px+T.c*py+T.e,T.b*px+T.d*py+T.f]),"
            "xs=bx.map(p=>p[0]),ys=bx.map(p=>p[1]),sc=Math.hypot(T.a,T.b);"
            "const cr=this.canvas.getBoundingClientRect(),kx=cr.width/this.canvas.width,ky=cr.height/this.canvas.height;"
            "const fm=/(\\d+(?:\\.\\d+)?)px\\s+(.+)$/.exec(this.font)||[0,0,''];"
            "if(sc>0.85)window.__zsTxt.push([String(s).slice(0,20),cr.left+kx*Math.min(...xs),cr.top+ky*Math.min(...ys),cr.left+kx*Math.max(...xs),cr.top+ky*Math.max(...ys),parseFloat(fm[1])*sc*kx,fm[2].replace(/['\"]/g,'').split(',')[0].trim(),window.__zsLoose?1:0])}}catch(e){}"
            "return o.call(this,s,x,y,...r)}})})();"
            # 11/12 16:51 대표 "또 붙어있네... 각각의 간격 좀": 둥근 상자(카드·뱃지·알약·칩)를 그릴 때 자리를 적어 관문이 상자끼리·상자와 글 사이 간격을 잰다
            "(function(){const P=CanvasRenderingContext2D.prototype,rr=P.roundRect;window.__zsBox=[];"
            "P.roundRect=function(x,y,w,h,...r){try{const T=this.getTransform(),sc=Math.hypot(T.a,T.b),cr=this.canvas.getBoundingClientRect(),kx=cr.width/this.canvas.width,"
            "q=[[x,y],[x+w,y],[x,y+h],[x+w,y+h]].map(([px,py])=>[T.a*px+T.c*py+T.e,T.b*px+T.d*py+T.f]),xs=q.map(v=>v[0]),ys=q.map(v=>v[1]);"
            "this.__zsRR=[cr.left+kx*Math.min(...xs),cr.top+kx*Math.min(...ys),cr.left+kx*Math.max(...xs),cr.top+kx*Math.max(...ys),sc]}catch(e){}return rr.call(this,x,y,w,h,...r)};"
            "['fill','stroke'].forEach(k=>{const o=P[k];P[k]=function(...a){try{const b=this.__zsRR;if(b&&!(window.__zsFrame||window.__zsBG)&&this.canvas&&this.canvas.isConnected&&!window.__zsLoose&&this.globalAlpha>0.5&&b[4]>0.9)window.__zsBox.push(b.slice(0,4))}catch(e){}return o.apply(this,a)}});"
            "const bp=P.beginPath;P.beginPath=function(){this.__zsRR=null;return bp.call(this)}})();"
            # 11/23 대표 노션 검수 ③-② '카드와 카드 사이 원형 요소들 간격 조절하기 - 현재 일간 카드와 붙어있음'(K-266): 작은 동그라미(진행 점·표시 점)도 적어 두고, 관문이 한 줄로 늘어선 점들을 한 상자로 묶어 box_gap 을 잰다
            "(function(){const P=CanvasRenderingContext2D.prototype,ar=P.arc;window.__zsDot=[];"
            "P.arc=function(x,y,r,...a){try{const T=this.getTransform(),sc=Math.hypot(T.a,T.b),cr=this.canvas.getBoundingClientRect(),kx=cr.width/this.canvas.width,cx=T.a*x+T.c*y+T.e,cy=T.b*x+T.d*y+T.f,R=r*sc;"
            "(this.__zsAR=this.__zsAR||[]).push([cr.left+kx*(cx-R),cr.top+kx*(cy-R),cr.left+kx*(cx+R),cr.top+kx*(cy+R),R*kx])}catch(e){}return ar.call(this,x,y,r,...a)};"
            "const fl=P.fill;P.fill=function(...a){try{const L=this.__zsAR;if(L&&!(window.__zsFrame||window.__zsBG)&&this.canvas&&this.canvas.isConnected&&!window.__zsLoose&&this.globalAlpha>0.5)L.forEach(b=>{if(b[4]>=4&&b[4]<=24)window.__zsDot.push(b.slice(0,4))})}catch(e){}return fl.apply(this,a)};"
            "const bp=P.beginPath;P.beginPath=function(){this.__zsAR=null;return bp.call(this)}})();"
            # 11/12 18:56 대표 '화면 안의 내용이 확대된다거나': drawImage 를 감싸 그림마다 확대 배율을 적는다(K-198 광고모션_검사)
            "(function(){const P=CanvasRenderingContext2D.prototype,di=P.drawImage;window.__zsImg=[];P.drawImage=function(im,...r){try{if(!(window.__zsFrame||window.__zsBG)&&this.canvas&&this.canvas.isConnected&&im&&im.src&&this.globalAlpha>0.3){"
            "const T=this.getTransform(),sc=Math.hypot(T.a,T.b),sw=r.length>=8?r[2]:(im.naturalWidth||im.width),dw=r.length>=8?r[6]:r.length>=4?r[2]:(im.naturalWidth||im.width);"
            "window.__zsImg.push([String(im.src).split('/').pop(),sc*dw/Math.max(1,sw)]);"
            # 11/15 17:51 대표(K-213) '이미지와 이미지·이미지와 글 사이 간격': 그림도 상자로 적어 box_gap(상자끼리·상자↔글)을 받게 한다
            "if(!window.__zsLoose){const dx=r.length>=8?r[4]:r[0],dy=r.length>=8?r[5]:r[1],ddw=r.length>=8?r[6]:r.length>=4?r[2]:(im.naturalWidth||im.width),ddh=r.length>=8?r[7]:r.length>=4?r[3]:(im.naturalHeight||im.height),"
            "q=[[dx,dy],[dx+ddw,dy],[dx,dy+ddh],[dx+ddw,dy+ddh]].map(([px,py])=>[T.a*px+T.c*py+T.e,T.b*px+T.d*py+T.f]),xs=q.map(v=>v[0]),ys=q.map(v=>v[1]),"
            "cr=this.canvas.getBoundingClientRect(),kx=cr.width/this.canvas.width;window.__zsBox.push([cr.left+kx*Math.min(...xs),cr.top+kx*Math.min(...ys),cr.left+kx*Math.max(...xs),cr.top+kx*Math.max(...ys)])}}}catch(e){}return di.call(this,im,...r)}})();"
            # 글 조각마다 변환 배율·기울기를 적는다(움직이며 들어오는 글 세기)
            "(function(){const P=CanvasRenderingContext2D.prototype,ft=P.fillText;window.__zsKin=[];P.fillText=function(s,x,y,...r){try{if(!(window.__zsFrame||window.__zsBG)&&this.canvas&&this.canvas.isConnected&&this.globalAlpha>0.15){const T=this.getTransform();"
            "window.__zsKin.push([String(s),Math.hypot(T.a,T.b),Math.atan2(T.b,T.a),window.__zsLoose?1:0,this.__zsInBox?1:0])}}catch(e){}return ft.call(this,s,x,y,...r)}})();"

            # DOM 글자도 잰다(캔버스+DOM 섞어 쓴 페이지가 있다). 고정 요소(.bf)는 뺀다.
            "window.__zsDom=()=>{const R=[],W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=W.nextNode()){"
            "const e=n.parentElement;if(!e||!n.textContent.trim()||e.closest('.bf,script,style'))continue;"
            "if(e.checkVisibility&&!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;"
            "let o=1;for(let x=e;x&&x.nodeType===1;x=x.parentElement)o*=parseFloat(getComputedStyle(x).opacity);if(o<0.15)continue;"
            "const rg=document.createRange();rg.selectNodeContents(n);const r=rg.getBoundingClientRect();if(!r.width)continue;"
            "if(e.offsetWidth&&e.getBoundingClientRect().width/e.offsetWidth<0.85)continue;"
            "const cs=getComputedStyle(e),k=e.offsetWidth?e.getBoundingClientRect().width/e.offsetWidth:1;"
            "const fz=parseFloat(cs.fontSize)*k,cy_=(r.top+r.bottom)/2,hh=Math.min((r.bottom-r.top)/2,fz*.55);"
            "R.push([n.textContent.trim().slice(0,20),r.left,cy_-hh,r.right,cy_+hh,fz,cs.fontFamily.replace(/['\"]/g,'').split(',')[0].trim()])}return R};")


def 안전영역_검사(pg, 초, ch="reel", 간격=0.1):
    """캔버스 글자가 '글 칸'(안전 영역 안, 위·아래 고정 줄 사이)을 0.3초 넘게 벗어나면 막는다.
    들어오고 나가는 순간(잠깐 밖에 있는 것)은 봐준다. 크기가 85% 미만으로 커지는 중인 글도 뺀다."""
    C = CS.CH[ch]; z = {r[0]: r[1:5] for r in C["zones"]}
    x0, x1 = C["safe"][0], C["safe"][2]; y0 = z["상단 고정"][3] + 10; y1 = z["하단 고정"][1] - 10
    밖 = {}; 작음 = {}; 얼굴겹침 = {}; 손글씨 = {}
    import fonts_kit as FK
    이름 = {"BZ": "hand_bazzi", "DK": "hand_brush", "HC": "hand_cute", "HP": "hand_pen", "DG": "hand_round"}
    손글씨_최소 = {f: FK.HAND_MIN[k] for f, k in 이름.items()}
    일반_최소 = CS.BALANCE["min_text"]   # 11/11 대표 '본문·배지 글자 크게' — channel_specs.BALANCE
    n = int(초 / 간격)
    for i in range(n + 1):
        t = min(i * 간격, 초 - 0.01)
        pg.evaluate("t => {window.__zsTxt=[];window.__zsChar=[];window.seek(t)}", t)
        rows = pg.evaluate("() => window.__zsTxt.concat(window.__zsDom())")
        얼굴 = pg.evaluate("() => window.__zsChar||[]"); 손글씨됨 = pg.evaluate("() => !!window.__zsHandOK")
        for s, a, b, c, d, px, fam, *_ in rows:
            # 11/12 16:18 대표 '내 첫 글자는 프로필 링크 뱃지랑 정월 얼굴이랑 겹치잖아': 글자가 캐릭터 얼굴 자리에 들어가면 막는다
            for fx0, fy0, fx1, fy1 in 얼굴:
                if min(c, fx1) - max(a, fx0) > 4 and min(d, fy1) - max(b, fy0) > 4: 얼굴겹침.setdefault(s, []).append(round(t, 2))
            # 11/12 16:18 대표 '폰트도 다른거랑 안맞고': 영상 글자는 PL·PR 만. 손글씨 글꼴은 장면이 window.__zsHandOK=1 로 까닭을 밝힐 때만
            if fam in 이름 and not 손글씨됨: 손글씨.setdefault(s, []).append(round(t, 2))
            # 11/17 21:09 대표 "띠를 한자가 아닌 한글로 써야 딱 알아보지"(K-232): 브랜드가 hanja_text=false 면 화면 글에 한자를 쓰지 않는다
            if 브랜드().get("hanja_text") is False and re.search(r"[\u4e00-\u9fff]", str(s)): 손글씨.setdefault("__한자__" + str(s), []).append(round(t, 2))
            넘 = max(x0 - a, c - x1, y0 - b, d - y1)
            if 넘 > 2: 밖.setdefault(s, []).append((round(t, 2), round(넘)))
            # 11/11 대표 13:09 "가독성 잘 생각해줘": 글자가 너무 작으면 막는다(손글씨는 더 크게)
            최소 = 손글씨_최소.get(fam, 일반_최소)
            if px and px < 최소 - 0.5: 작음.setdefault(s, []).append((round(t, 2), round(px), 최소, fam))
    문제 = []
    for s, v in 밖.items():
        ts = [t for t, _ in v]; run = best = 1
        for k in range(1, len(ts)):
            run = run + 1 if ts[k] - ts[k - 1] <= 간격 + 1e-6 else 1; best = max(best, run)
        if best * 간격 >= 0.3: 문제.append(f"'{s}' {v[0][0]}초부터 {max(n_ for _, n_ in v)}px 밖")
    # 11/12 17:03 대표 "광고인데 마지막이 '내 2027년은' 이게 끝이야?": 끝 장면 글이 조사로 끝나 말이 끊기면 막는다(단추 글 → 은 뺌)
    pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", 초 - 0.05)
    끝 = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7]]
    끝.sort(key=lambda r: r[2])
    for k, r in enumerate(끝):
        tx = str(r[0]).strip()
        다음 = 끝[k + 1] if k + 1 < len(끝) else None
        이어짐 = 다음 and abs((다음[5] or 0) - (r[5] or 0)) < 8 and 다음[2] - r[4] < (r[5] or 60) * .8
        if len(tx) >= 3 and "→" not in tx and tx[-1] in "은는이가을를의와과도에" and not 이어짐:
            문제.append(f"끝 장면 '{tx}' — 말이 끊겨요. 무엇을 받는지까지 끝맺은 문장으로(대표 11/12)")
    for s, v in 얼굴겹침.items():
        if len(v) >= 3: 문제.append(f"'{s}' {v[0]}초부터 캐릭터 얼굴과 겹침 — 글·뱃지를 얼굴 밖(위·옆)으로 옮기거나 캐릭터를 줄이세요(대표 11/12)")
    for s, v in 손글씨.items():
        if s.startswith("__한자__"):
            if len(v) >= 3: 문제.append(f"'{s[6:]}' 한자 — 띠·글자는 한글로 써요(K-232)")
            continue
        if len(v) >= 3: 문제.append(f"'{s}' 손글씨 글꼴 — 다른 콘텐츠와 안 맞아요. PL(제목)·PR(본문)로 쓰세요(대표 11/12)"); break
    for s, v in 작음.items():
        if len(v) >= 3: 문제.append(f"'{s}' 글자 {v[0][1]}px — {v[0][3] or '글꼴'}는 {v[0][2]}px 이상(가독성)")
    return 문제, (x0, y0, x1, y1)


def 표지_검사(pg, ch="reel"):
    """11/13 18:48 대표(K-205): 클립은 첫 화면이 표지다. 표지 시각 프레임에 제목·그림이 이미 나와 있어야 한다 —
    모션이 시작하기 전 빈 화면이 표지로 쓰이면 안 된다. 표지 시각은 channel_specs.BALANCE['cover_t'][채널]."""
    import numpy as np, io
    from PIL import Image
    B = CS.BALANCE; t = (B.get("cover_t") or {}).get(ch)
    if t is None: return []
    C = CS.CH[ch]; z = {r[0]: r[1:5] for r in C["zones"]}
    top = z["상단 고정"][3]; bot = z["하단 고정"][1]; sx0, sx1 = C["safe"][0], C["safe"][2]
    _ct = pg.evaluate("typeof window.coverT==='number'?window.coverT:null")   # 페이지가 표지 장면 시각을 정해 두면 0번 프레임은 그 장면
    if _ct is not None: t = _ct
    pg.evaluate("t => {window.__zsTxt=[];window.__zsBox=[];window.seek(t)}", t)
    a = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)
    A = a[top + 10:bot - 10, sx0:sx1]
    edge = np.concatenate([A[:, :24].reshape(-1, 3), A[:, -24:].reshape(-1, 3)]); bg = np.median(edge, 0)
    m = np.abs(A - bg).max(2) > 48; fill = float(m.mean()); rows = np.where(m.sum(1) > 14)[0]
    h = (rows[-1] - rows[0]) / A.shape[0] if len(rows) else 0.0
    if fill < B["cover_fill"] or h < B["cover_h"]:
        return [f"[표지] {ch} 표지 프레임({t}초)가 비었어요 — 내용 채움 {fill * 100:.1f}%(5% 이상)·내용 높이 {h * 100:.0f}%(22% 이상). 클립은 첫 화면이 표지라서 0초에 제목·핵심 그림이 이미 보여야 해요(모션은 그 뒤에 시작)"]
    return []


def CTA_검사(pg, 초, ch="reel"):
    """11/17 15:27 대표(K-221): 'CTA로 해 달라는 걸 마지막에 조그맣게 넣어놨다 — 표지·본문·CTA 기본 규칙도 무시하냐'.
    영상은 표지(제목) → 본문 → CTA 장면으로 나눈다. 페이지가 window.CTAT=[시작초, '문장'] 으로 CTA 장면을 밝히면,
    그 문장이 시작 뒤 0.8초와 끝 직전에 cta_min_px 이상 큰 글로 보이고, 시작부터 끝까지 cta_min_sec 이상 이어지는지 잰다.
    밝히지 않은 옛 영상은 건드리지 않는다(새 영상은 밝혀야 한다 — 규칙 문서 2절)."""
    B = CS.BALANCE; v = pg.evaluate("window.CTAT||null")
    if not v: return []
    t0, tx = float(v[0]), str(v[1]); need_px = B.get("cta_min_px", 84); need_sec = B.get("cta_min_sec", 2.0); bad = []
    if 초 - t0 < need_sec - 1e-6: bad.append(f"[CTA] CTA 장면이 {초 - t0:.1f}초뿐이에요 — {need_sec:.1f}초 이상 보여야 해요(K-221)")
    for t in (t0 + 0.8, 초 - 0.05):
        pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", t)
        _tx = tx.replace(" ", ""); rows = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7] and len(str(r[0]).replace(" ", "")) >= 2 and _tx.startswith(str(r[0]).replace(" ", "")[:4])]   # 큰 말이 두 줄로 나뉘어도 첫 줄로 잰다
        px = max([r[5] for r in rows], default=0)
        if px < need_px - 0.5: bad.append(f"[CTA] '{tx}' {t:.1f}초에 {px:.0f}px — CTA 는 {need_px}px 이상 큰 글로, 마지막에 조그맣게 넣지 않아요(K-221)"); break
    # 11/17 18:14 대표(K-226): '표지 문구를 본문 상단에 계속 써놓고, CTA 문구는 화면에 우겨넣고, CTA 화면은 허전하게 — 대본을 어떻게 쓰길래'.
    # ① 표지 문구(window.COVT 조각)가 본문 프레임에 다시 나오면 막는다 ② CTA 말(cta_words)은 CTA 장면 전에 나오면 막는다
    # ③ CTA 장면은 글 줄 3개 이상(큰 말 + 이유 + 단추)이고 위아래로 cta_min_span 이상 차 있어야 한다(허전한 CTA 막음).
    covt = pg.evaluate("window.COVT||[]"); cove = float(pg.evaluate("window.COVE||0")); words = B.get("cta_words", [])
    tt = cove + 0.4
    while tt < t0 - 0.3:
        pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", tt)
        rows = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7]]; 글 = " ".join(str(r[0]) for r in rows)
        for c in covt:
            if c and c in 글: bad.append(f"[표지 반복] {tt:.1f}초 본문에 표지 문구 '{c}' 가 또 나와요 — 표지 문구를 본문 상단에 고정해 두지 않아요(K-226)"); break
        else:
            for w in words:
                if w in 글: bad.append(f"[CTA 말 앞당김] {tt:.1f}초 본문에 CTA 말 '{w}' — CTA 말은 CTA 장면에서만, 본문에 우겨넣지 않아요(K-226)"); break
            else: tt += 0.5; continue
        break
    pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", t0 + 1.0)
    rows = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7] and r[5] >= 56]
    if len({str(r[0]) for r in rows}) < B.get("cta_min_lines", 3): bad.append(f"[CTA 허전] CTA 장면 글 줄이 {len({str(r[0]) for r in rows})}개 — 큰 말 + 이유 한 줄 + 단추, 셋 이상(K-226)")
    elif rows and max(r[4] for r in rows) - min(r[2] for r in rows) < B.get("cta_min_span", 420): bad.append(f"[CTA 허전] CTA 장면 글이 세로 {max(r[4] for r in rows) - min(r[2] for r in rows):.0f}px 만 차지 — {B.get('cta_min_span', 420)}px 이상(K-226)")
    return bad


def 대본_검사(pg, 초, ch="reel", html=None, 신원=None):
    """11/17 18:23 대표(K-227): '블로그 원고처럼 릴스 대본 작성 규칙 안만드냐'. window.SCRIPT='대본 id' 를 밝히면
    specs/scripts/<id>.json 을 읽어 ① 대본 카드 검사(tools/script_audit) ② 장면마다 화면글·풀이가 그 시간대에 화면에 나오는지
    ③ CTA 큰말·이유·단추가 CTA 장면에 나오는지 잰다. 대본이 draft 면 막는다(대표 확인 뒤 approved). 밝히지 않은 옛 영상은 건드리지 않는다."""
    신원 = 신원 or 대본_신원(html, pg)   # B-F01: 관문마다 따로 짐작하지 않는다
    if not 신원["script"]: return []
    sid = 신원["sid"]
    if not sid:
        return [_신원_막음(신원, "대본 검사")]
    import sys as _s   # B-F05: 'import re' 지역 가림(UnboundLocalError) 제거 — 모듈의 re·json 을 쓴다
    root = _루트(); f = os.path.join(root, "specs", "scripts", f"{sid}.json")
    if not os.path.exists(f): return [f"[대본] specs/scripts/{sid}.json 이 없어요(K-227)"]
    _s.path.insert(0, os.path.join(root, "tools"))
    import script_audit as SA
    S = json.load(open(f, encoding="utf-8")); bad = [f"[대본] {x}" for x in SA.audit(S)]
    if S.get("status") != "approved" and os.environ.get("ZS_SCRIPT_DRAFT_OK") != "1": bad.append("[대본] 대본이 아직 draft 예요 — 대표 확인 뒤 status 를 approved 로(K-227)")
    def 글(t):
        pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", t)
        return " ".join(str(r[0]) for r in pg.evaluate("() => window.__zsTxt") if not r[7]).replace(" ", "")
    def 나옴(조각들, a, b):
        t = a; 보임 = ""
        while t <= b: 보임 += 글(min(t, 초 - 0.01)); t += 0.25
        return [x for x in 조각들 if x.replace(" ", "") not in 보임]
    for g in S["장면"]:
        a, b = g["초"]; 빠짐 = 나옴(g["화면글"] + (g["풀이"] if isinstance(g.get("풀이"), list) else [g["풀이"]] if g.get("풀이") else []), a - 0.3, b + 0.3)
        if 빠짐: bad.append(f"[대본≠화면] 장면 '{g['id']}' {a}~{b}초에 대본 글이 화면에 안 나와요: {빠짐[0][:20]}…(K-227)")
    # 11/17 19:08 대표 "띠 글자와 생년은 멀고 생년과 풀이는 붙음"(K-230): 공개 장면은 화면글(띠·생년)이 한 묶음, 풀이가 다른 묶음.
    # 묶음 안 간격 ≤ 작은 글자 × group_in_max, 묶음 사이 간격 ≥ 묶음 안 간격 × group_ratio 이고 ≥ box_gap. 장면 끝 0.3초 전에 잰다.
    B = CS.BALANCE
    for g in S["장면"]:
        if not g.get("공개") or not g.get("풀이"): continue
        a, b = g["초"]; pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", min(b - 0.3, 초 - 0.01))
        rows = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7]]
        풀 = "".join(g["풀이"] if isinstance(g["풀이"], list) else [g["풀이"]]).replace(" ", "")
        A_ = []
        for x_ in g["화면글"]:   # 같은 글이 그림(칩) 안에도 있으면 가장 큰 글을 화면글로 본다
            c_ = [r for r in rows if str(r[0]).strip() == x_[:20]]
            if c_: A_.append(max(c_, key=lambda r: r[5] or 0))
        A_.sort(key=lambda r: r[2])
        P_ = sorted([r for r in rows if r not in A_ and str(r[0]).replace(" ", "") and str(r[0]).replace(" ", "") in 풀], key=lambda r: r[2])
        if P_:   # 풀이 글이 그림 안 글(달력 '1월' 등)과 섞이지 않게: 세로로 이어진 덩어리 중 글자가 가장 많은 것
            덩 = [[P_[0]]]
            for r in P_[1:]:
                (덩[-1].append(r) if r[2] - max(x[4] for x in 덩[-1]) <= 1.2 * (r[5] or 60) else 덩.append([r]))
            P_ = max(덩, key=lambda d_: sum(len(str(x[0])) for x in d_))
        if not A_ or not P_: continue
        안 = max([A_[i + 1][2] - A_[i][4] for i in range(len(A_) - 1) if A_[i + 1][2] > A_[i][4] - 4] or [0])
        fs_ = min(r[5] for r in A_)
        위아래 = [P_[0][2] - max(r[4] for r in A_), min(r[2] for r in A_) - P_[-1][4]]
        사이 = max(위아래)
        if 안 > B["group_in_max"] * fs_ + 0.5: bad.append(f"[묶음 위계] 장면 '{g['id']}' 화면글 줄 사이 {안:.0f}px — 한 묶음은 작은 글자 {fs_:.0f}px × {B['group_in_max']} = {B['group_in_max'] * fs_:.0f}px 이하로 붙여요(K-230)")
        if 사이 < max(B["group_ratio"] * 안, B["box_gap"]) - 0.5: bad.append(f"[묶음 위계] 장면 '{g['id']}' 화면글↔풀이 {사이:.0f}px — 묶음 안 간격 {안:.0f}px × {B['group_ratio']} 이상, {B['box_gap']}px 이상 떨어뜨려요(K-230)")
    # K-235(대표 11/17 22:06 "100개 넘는 효과 목록이 있는데 저렇게만 적용하는게 최선이야?", "제발 규칙 적용 좀"): 적어 둔 기법(window.FX)이
    # 실제로 그려졌는지(FX.mark) 0.25초마다 모아 보고, 안 그린 이름이 있거나 그린 기법이 fx_min_used 개보다 적으면 막는다.
    pg.evaluate("() => {window.__zsFxUsed={}}"); t_ = 0.0
    while t_ < 초: pg.evaluate("t => window.seek(t)", t_); t_ += 0.25
    used = set(pg.evaluate("() => Object.keys(window.__zsFxUsed||{})")); decl = set(pg.evaluate("() => window.FX||[]"))
    if decl - used: bad.append(f"[기법] 적어 놓고 그리지 않은 기법: {'·'.join(sorted(decl - used))}(K-235)")
    if len(used) < CS.BALANCE.get("fx_min_used", 8): bad.append(f"[기법] 실제로 그린 기법 {len(used)}개({'·'.join(sorted(used))}) — {CS.BALANCE.get('fx_min_used', 8)}개 이상, 표지·장면 전환·관계·풀이·CTA 층마다(K-235)")
    # 11/17 22:28 대표 "저렇게 색배치하는게 맞냐??"(K-237, K-043 "강조색 하나 + 같은 계열 누른 톤 + 흰색, 면·선 무채색"): 고정 줄을 뺀 화면에서
    # 채도 있는 색의 색상 무리를 센다. 바탕이 색 판이면 바탕 무리 하나를 더 허용(K-060). 무리가 넘치면 막는다.
    import numpy as _np, io as _io, colorsys as _cs
    from PIL import Image as _Im
    _C = CS.CH[ch]; _z = {r[0]: r[1:5] for r in _C["zones"]}; _y0 = _z["상단 고정"][3] + 10; _y1 = _z["하단 고정"][1] - 10
    _bins = {}
    for _t in [g["초"][1] - 0.2 for g in S["장면"]] + [초 - 0.05]:
        pg.evaluate("t => window.seek(t)", min(_t, 초 - 0.01)); _a = _np.asarray(_Im.open(_io.BytesIO(pg.screenshot())).convert("RGB"))[_y0:_y1:4, ::4] / 255.0
        _mx = _a.max(2); _mn = _a.min(2); _sat = (_mx - _mn) / _np.maximum(_mx, 1e-6); _m = (_sat > .35) & (_mx > .3)
        if _m.sum() == 0: continue
        _px = _a[_m]; _h = _np.array([_cs.rgb_to_hsv(*p_)[0] * 360 for p_ in _px[:: max(1, len(_px) // 4000)]])
        for _b in (_h // 30).astype(int): _bins[_b] = _bins.get(_b, 0) + 1
    _tot = sum(_bins.values()) or 1; _fam = sorted(b for b, n in _bins.items() if n / _tot > .03)
    _grp = []
    for b in _fam:
        if _grp and (b - _grp[-1][-1] <= 1): _grp[-1].append(b)
        else: _grp.append([b])
    if len(_grp) > 1 and _grp[0][0] == 0 and _grp[-1][-1] == 11: _grp[0] = _grp.pop() + _grp[0]
    _bgc = _np.asarray(_Im.open(_io.BytesIO(pg.screenshot())).convert("RGB"))[_y0 + 5, 5] / 255.0
    _allow = 2 if (max(_bgc) - min(_bgc)) / max(max(_bgc), 1e-6) > .35 else 1
    # 대표 2026-11-28 '색규칙 예외로': 허용 포스터 팔레트 편(window.ZS_PALETTE, 브랜드 포스터_팔레트.색무리_예외.켬)은
    # 그 팔레트 세 색의 색상 무리(±30°)를 셈에서 빼고, 팔레트 밖 유채색 무리는 하나라도 있으면 막는다. 그 밖의 편은 K-043·K-237 그대로.
    _zp = pg.evaluate("window.ZS_PALETTE||null"); _PR = (브랜드().get("reel_rules") or {}).get("포스터_팔레트") or {}
    _BR = (브랜드().get("reel_rules") or {}).get("브랜딩_팔레트") or {}
    if _zp and ((_zp.get("세트") != "branding" and (_PR.get("색무리_예외") or {}).get("켬") and _zp.get("번호") in (_PR.get("허용") or []))
                or (_zp.get("세트") == "branding" and _BR.get("켬") and _BR.get("색무리_예외") and _zp.get("번호") in (_BR.get("후보") or []))):   # 대표 11/28 브랜딩 세트 시안
        _pb = set()
        for _hx in _zp.get("색") or []:
            _c = [int(_hx.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            if max(_c) > .15 and (max(_c) - min(_c)) / max(_c) > .2:   # 팔레트 색은 밝기 기준선(0.3) 아래여도 그 색상을 뺌(20번 남색 #24364B 밝기 0.294)
                _b0 = int(_cs.rgb_to_hsv(*_c)[0] * 360 // 30); _pb |= {(_b0 - 1) % 12, _b0, (_b0 + 1) % 12}
        _grp = [g_ for g_ in _grp if not set(g_) & _pb]; _allow = 0
    if len(_grp) > _allow: bad.append(f"[색] 강조 색상 무리 {len(_grp)}개({[[int(b) * 30 for b in g_] for g_ in _grp]}°) — 강조색 하나와 같은 계열 누른 톤만, 면·선은 무채색(K-043·K-237)")
    # 대장 미반영 기준을 영상 검사로(대표 11/17 22:06 "제발 규칙 적용 좀", 23:24 "진행해")
    _shot = lambda t_: _np.asarray(_Im.open(_io.BytesIO((pg.evaluate("t => window.seek(t)", t_), pg.screenshot())[1])).convert("RGB")).astype(int)
    # K-073 첫 1초 변화: 0초와 1초 화면이 충분히 달라야(글 칸 안 화소 8% 이상)
    _a0 = _shot(0.0)[_y0:_y1]; _chg = max((_np.abs(_a0 - _shot(min(tt_, 초 - 0.01))[_y0:_y1]).max(2) > 40).mean() for tt_ in (0.5, 1.0))
    if _chg < .02: bad.append("[첫 1초] 0초와 0.5·1초 화면이 거의 같아요 — 첫 1초에 변화(K-073)")
    # K-041 바탕 전체 그라데이션·빛 방울 금지: 장면마다 글 칸 양옆 가장자리 바탕이 한 색이어야
    for _t in [g["초"][1] - 0.2 for g in S["장면"]]:
        _e = _shot(_t)[_y0:_y1]; _ed = _np.concatenate([_e[:, :40].reshape(-1, 3), _e[:, -40:].reshape(-1, 3)])
        if _ed.std(0).max() > 10: bad.append(f"[바탕] {_t:.1f}초 바탕 가장자리 색이 고르지 않아요(표준편차 {_ed.std(0).max():.0f}) — 바탕 그라데이션·빛 방울 금지(K-041)"); break
    # K-061 표지: 정월·배지 없이 글자만(표지 장면에 상자·그림 없음)
    pg.evaluate("t => {window.__zsBox=[];window.__zsImg=[];window.seek(t)}", max(0.0, float(S["장면"][0]["초"][0]) - 0.15))
    if pg.evaluate("() => (window.__zsBox||[]).length + (window.__zsImg||[]).length"): bad.append("[표지] 표지 장면에 배지·상자·그림이 있어요 — 표지는 글자만 크게(K-061)")
    # K-042 장식 아이콘 금지: 페이지가 아이콘 파일을 쓰지 않아야
    if pg.evaluate(r"() => /icons\/|lucide|phosphor/i.test(document.documentElement.outerHTML)"): bad.append("[아이콘] 아이콘 파일을 써요 — 장식 아이콘 금지(K-042)")
    # 대표 2026-11-27 UI 인터랙션 룩: 카툰·예능 효과음 금지 · 스냅 펀치·마커는 마지막 장면만
    # B-F07: 대본 릴스는 승인된 UI 인터랙션 룩 정책을 쓴다 — 페이지의 legacy 자기 선언·경로만 맞춘 옛 승인은 새 출력 승인이 아니다
    #        (신뢰 외부 승인 연결 없음, R01C). 자기 선언 자체는 안전영역_막기 가 한 번 막음으로 보인다.
    _ui_look_ok_d = True
    if _ui_look_ok_d:
        _U = UI룩(); _Up = _UI정책_문제(_U)
        if _Up: bad.append(f"[정책 미확인] rules_master reel.ui_look 필수 항목({'·'.join(_Up)})이 없어 대본 릴스 UI 룩 검사를 할 수 없어요 — 약하게 넘기지 않고 막음(B-F08·B-C02)")
        _U = _U if isinstance(_U, dict) else {}
        _ban = set((_U.get("효과음") or {}).get("금지", []))
        _bad_k = sorted({str(c.get("k")) for c in pg.evaluate("() => window.SFX || []") if str(c.get("k")) in _ban})
        if _bad_k: bad.append(f"[UI 룩 효과음] 카툰·예능 효과음 {'·'.join(_bad_k)} — 클릭·스위치·타건·소프트 우쉬 같은 UI 효과음만(rules_master reel.ui_look)")
        _last = float(S["장면"][-1]["초"][0]) if S.get("장면") else 0.0; _tt = 0.0
        pg.evaluate("() => {window.__zsPunch={}}")
        while _tt < 초:
            pg.evaluate("t => window.seek(t)", _tt); _tt += 0.25
        _early = sorted(float(k) for k in pg.evaluate("() => Object.keys(window.__zsPunch||{})") if float(k) < _last - 1e-3)
        if _early: bad.append(f"[UI 룩 펀치] 스냅 펀치 {_early}초 — 마지막 장면({_last:.1f}초~)의 핵심 키워드·금액에만")
    # K-192 효과음은 움직임마다: 장면 수 + 표지 + CTA 이상
    _sfx = pg.evaluate("() => (window.SFX||[]).length")
    if _sfx < len(S["장면"]) + 2: bad.append(f"[효과음] 효과음 {_sfx}개 — 장면마다·표지·CTA에 하나 이상({len(S['장면']) + 2}개↑, K-192)")
    v = pg.evaluate("window.CTAT||null"); c = S["CTA"]
    if v:   # 11/17 22:16 대표 "또 CTA페이지 제대로 안하고"(K-236): CTA 장면엔 대본 CTA 글만(화면에서 글을 지어 넣지 않음, K-227 규칙 1), 큰 말은 두 줄까지
        pg.evaluate("t => {window.__zsTxt=[];window.seek(t)}", 초 - 0.05)
        _rows = [r for r in pg.evaluate("() => window.__zsTxt") if not r[7] and str(r[0]).strip()]
        _cta = "".join(str(c.get(k, "")) for k in ("큰말", "이유", "단추")).replace(" ", "")
        _cta += str((UI룩().get("엔진_개편_1128") or {}).get("끝_단추_완료글", "")).replace(" ", "") if _ui_look_ok_d else ""   # 대표 2026-11-28 '저장 버튼 클릭 시 … ✓ 저장 완료 칩' — 단추 상태 글(마스터에 등록한 것만)
        _fr = [str(r[0]) for r in _rows if str(r[0]).replace(" ", "") not in _cta]
        if _fr: bad.append(f"[CTA] 대본에 없는 글이 CTA 장면에: {', '.join(_fr[:4])} — 대본 CTA(큰말·이유·단추)만(K-236)")
        _big = sorted({round(r[2]) for r in _rows if r[5] >= B.get("cta_min_px", 84) - 0.5})
        if len(_big) > 2: bad.append(f"[CTA] 큰 말이 {len(_big)}줄 — 두 줄까지(K-236)")
        빠짐 = 나옴([x for x in (c.get("큰말"), c.get("이유"), c.get("단추")) if x], float(v[0]) + 0.8, 초 - 0.05)  # K-228: 이유 줄은 있을 때만
        if 빠짐: bad.append(f"[대본≠화면] CTA 장면에 대본 글이 안 나와요: {빠짐[0][:20]}…(K-227)")
    return bad


def 균형_검사(pg, 초, ch="reel", 간격=0.25):
    """화면 픽셀로 장면 균형을 잰다(11/11 대표 13:27). 글 칸 안에서 배경과 다른 픽셀의 묶음 상자를 구해
    ① 위 간격(상단 고정 줄 + gap_top) ② 세로·가로 가운데 ③ 채움(작은 글만 위에 떠 있는 장면) 을 본다.
    hold 초 넘게 이어질 때만 문제로 친다. 배경색은 글 칸 가장자리 픽셀의 중앙값."""
    import numpy as np, io
    from PIL import Image
    B = CS.BALANCE; C = CS.CH[ch]; z = {r[0]: r[1:5] for r in C["zones"]}
    sx0, sx1 = C["safe"][0], C["safe"][2]; top = z["상단 고정"][3]; bot = z["하단 고정"][1]
    ay0, ay1 = top + 10, bot - 10; acx = (sx0 + sx1) / 2; acy = (top + bot) / 2   # 11/13 K-203: 핸들~핸들 가운데(옛 값은 위만 60 띄우고 아래는 10 이라 아래로 쏠려도 통과)
    keys = {"위 간격": [], "아래 간격": [], "상하 균형": [], "균형 리듬": [], "상자 색": [], "가운데": [], "채움": []}
    # K-325(대표 2026-11-26 제미나이 네온 F-17 ① "현재 '채움 관문(폭 72%)'을 '작은 셋업 컷' 1~2회에 한해 예외"): 페이지가 window.SETUP_CUT=[[a,b],…] 로 밝힌
    # 셋업 컷(작은 셋업 문장 → 다음 프레임 거대 단어)은 채움만 빼고 잰다. 3회 넘게 밝히면 앞 2회만 예외로 친다(나머지는 그대로 잰다)
    _su = (pg.evaluate("window.SETUP_CUT||[]") or [])[:2]
    # 대표 2026-11-28 '장면 전환(0.3~0.4초) 순간에만 카메라 플라이인 허용 · 안착된 멈춤 화면은 조판 값 100% 엄수' + '첫 박자 대형 펀치(0.2초) 후 안착':
    # 페이지가 window.__zsTransit=[[시작, 길이],…] 로 밝힌 장면 진입 움직임 구간은 간격·균형 검사에서 뺀다(구간 하나 0.45초까지만 인정, 넘으면 그대로 잰다)
    _tr = [(float(a_), float(d_)) for a_, d_ in (pg.evaluate("window.__zsTransit||[]") or []) if float(d_) <= 0.45]
    n = int(초 / 간격)
    for i in range(n + 1):
        t = min(i * 간격, 초 - 0.01)
        if any(a_ <= t < a_ + d_ for a_, d_ in _tr): continue
        pg.evaluate("t => {window.__zsTxt=[];window.__zsBox=[];window.__zsDot=[];window.seek(t)}", t)
        a = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)
        # 11/11 대표 13:38 "뱃지나 텍스트, 그래픽 구성 요소들 간 간격이 붙지 않게": 글자 상자 둘레(글자 크기의 1/4, 최소 14px)에
        # 다른 것(선·그림·다른 글자·뱃지 가장자리)이 들어와 있으면 '붙음'. 뱃지 안 글자는 뱃지 여백이 모자랄 때 걸린다.
        rows_ = pg.evaluate("() => window.__zsTxt.concat(window.__zsDom())")
        # 상자 간격(대표 11/12 16:51): 상자끼리, 상자와 그 밖의 글 사이가 BALANCE['box_gap'] 보다 좁으면 '간격'
        bx_ = []; bx_모두 = [q for q in pg.evaluate("() => window.__zsBox||[]") if q[2] - q[0] >= 40 and q[3] - q[1] >= 30]   # 11/17: 같은 줄에 나란한 카드도 '글이 상자 안에 든 것'을 알아야 해서 거르지 않은 목록을 따로 둔다
        for q in pg.evaluate("() => window.__zsBox||[]"):
            w_, h_ = q[2] - q[0], q[3] - q[1]
            if w_ < 40 or h_ < 30 or w_ > a.shape[1] * .95 or q[1] < top or q[3] > bot: continue
            if not any(abs(q[i] - r[i]) < 3 for r in bx_ for i in range(4)) or not bx_: bx_.append(q)
        # 점 줄(K-266, 11/23 검수 ③-②): 같은 높이(±16px, 튀어 오르는 점 포함)에 60px 안쪽으로 이어진 작은 동그라미 3개 이상 = 한 상자
        _줄 = []
        for q in sorted(pg.evaluate("() => window.__zsDot||[]"), key=lambda q: q[0]):
            cy_ = (q[1] + q[3]) / 2
            for R_ in _줄:
                if abs(R_[4] - cy_) <= 16 and q[0] - R_[2] < 60:
                    R_[0] = min(R_[0], q[0]); R_[1] = min(R_[1], q[1]); R_[2] = max(R_[2], q[2]); R_[3] = max(R_[3], q[3]); R_[5] += 1; break
            else: _줄.append([q[0], q[1], q[2], q[3], cy_, 1])
        for R_ in _줄:
            if R_[5] >= 3 and R_[1] >= top and R_[3] <= bot: bx_.append(R_[:4])
        def _gap(p_, q_):
            dx = max(q_[0] - p_[2], p_[0] - q_[2]); dy = max(q_[1] - p_[3], p_[1] - q_[3]); return max(dx, dy)
        def _안(p_, q_): return p_[0] >= q_[0] - 2 and p_[1] >= q_[1] - 2 and p_[2] <= q_[2] + 2 and p_[3] <= q_[3] + 2
        for ii in range(len(bx_)):
            for jj in range(ii + 1, len(bx_)):
                p_, q_ = bx_[ii], bx_[jj]
                if _안(p_, q_) or _안(q_, p_): continue
                g_ = _gap(p_, q_)
                if g_ < B["box_gap"]: keys.setdefault("간격 · 상자끼리", []).append((t, f"상자 사이 {g_:.0f}px ({p_[0]:.0f},{p_[1]:.0f},{p_[2]:.0f},{p_[3]:.0f})·({q_[0]:.0f},{q_[1]:.0f},{q_[2]:.0f},{q_[3]:.0f}) — {B['box_gap']}px 이상 띄우세요" if g_ >= 0 else f"상자끼리 {-g_:.0f}px 겹침 — 겹치지 않게"))
            for r in rows_:
                tb = r[1:5]
                if any(_안(tb, q) for q in bx_): continue
                g_ = _gap(bx_[ii], tb)
                if 0 <= g_ < B["box_gap"]: keys.setdefault("간격 · " + str(r[0])[:10], []).append((t, f"'{r[0]}' 와 상자 사이 {g_:.0f}px — {B['box_gap']}px 이상"))
        # 한 덩어리 글(줄바꿈한 두 줄, 같은 글자 크기)은 하나로 합친다 — 같은 글의 줄 사이는 '붙음'이 아니다
        rows_.sort(key=lambda r: (r[2], r[1]))
        def _붙일(q, r):
            fs_ = max(q[5] or 40, r[5] or 40); 같은크기 = abs((q[5] or 0) - (r[5] or 0)) <= .3 * fs_
            세로잇기 = -fs_ * .6 < r[2] - q[4] < fs_ * .6 and min(q[3], r[3]) > max(q[1], r[1])           # 줄바꿈한 다음 줄
            가로잇기 = min(q[4], r[4]) - max(q[2], r[2]) > .5 * min(q[4] - q[2], r[4] - r[2]) and max(q[1], r[1]) - min(q[3], r[3]) < fs_ * .6   # 같은 줄의 굵게·색 바꾼 조각
            return 같은크기 and (세로잇기 or 가로잇기)
        합 = [list(r) for r in rows_]; 바뀜 = True
        while 바뀜:
            바뀜 = False
            for ii in range(len(합)):
                for jj in range(ii + 1, len(합)):
                    q, r = 합[ii], 합[jj]
                    if r[2] < q[2]: q, r = r, q
                    if _붙일(q, r):
                        u = [q[0] + " " + r[0], min(q[1], r[1]), min(q[2], r[2]), max(q[3], r[3]), max(q[4], r[4]), q[5], q[6], (q[7] if len(q) > 7 else 0) or (r[7] if len(r) > 7 else 0)]
                        합[ii] = u; del 합[jj]; 바뀜 = True; break
                if 바뀜: break
        # 11/15 17:27 대표(K-213) ① 같은 글 두 줄도 줄 사이가 좁으면 붙어 보인다 — 합치기 전에 잰다
        for ii in range(len(rows_)):
            for jj in range(len(rows_)):
                q, r = rows_[ii], rows_[jj]
                if ii == jj or (len(q) > 7 and q[7]) or (len(r) > 7 and r[7]): continue
                fs_ = max(q[5] or 40, r[5] or 40)
                if abs((q[5] or 0) - (r[5] or 0)) > .3 * fs_ or min(q[3], r[3]) <= max(q[1], r[1]): continue
                g_l = r[2] - q[4]
                if 0 <= g_l < fs_ * .6 and g_l < B["line_gap"] * fs_:
                    keys.setdefault("간격 · 줄 사이 · " + str(q[0])[:8], []).append((t, f"'{q[0]}'↔'{r[0]}' 줄 사이 {g_l:.0f}px — 글자 {fs_:.0f}px × {B['line_gap']} = {B['line_gap'] * fs_:.0f}px 이상"))
        # 11/17 13:58 대표: 같은 속성 줄(같은 크기 ±30%, 가로로 겹쳐 쌓임, 상자 밖)은 한 요소 — 줄 사이는 CTA 수준(글자 × line_gap_max) 이하.
        # 더 벌리려면 줄마다 크기·모양·모션을 달리해 서로 다른 요소로 만든다.
        for ii in range(len(rows_)):
            for jj in range(len(rows_)):
                q, r = rows_[ii], rows_[jj]
                if ii == jj or (len(q) > 7 and q[7]) or (len(r) > 7 and r[7]): continue
                if any(_안(q[1:5], b_) or _안(r[1:5], b_) for b_ in bx_모두): continue
                fs_ = max(q[5] or 40, r[5] or 40)
                if abs((q[5] or 0) - (r[5] or 0)) > .3 * fs_ or min(q[3], r[3]) <= max(q[1], r[1]): continue
                if min(q[3], r[3]) - max(q[1], r[1]) < .5 * min(q[3] - q[1], r[3] - r[1]): continue
                g_l = r[2] - q[4]
                if any(w[2] >= q[4] - 1 and w[4] <= r[2] + 1 and w is not q and w is not r and min(w[3], q[3]) > max(w[1], q[1]) for w in rows_): continue   # 사이에 다른 줄이 끼면 이웃 줄이 아니다
                if B["line_gap_max"] * fs_ < g_l < 3 * fs_:
                    keys.setdefault("줄 간격 넓음 · " + str(q[0])[:8], []).append((t, f"'{q[0]}'↔'{r[0]}' 같은 요소 줄 사이 {g_l:.0f}px — 글자 {fs_:.0f}px × {B['line_gap_max']} = {B['line_gap_max'] * fs_:.0f}px 이하(CTA 수준). 벌리려면 줄마다 다른 요소로(크기·모양·모션)"))
        # ④ 다른 종류 글(크기·색이 다른 글) 사이 세로 간격 — 같은 글 줄 사이(line_gap)와 따로 정한다(11/15 17:51 대표 '다른 종류의 글과 글 사이 간격')
        for ii in range(len(rows_)):
            for jj in range(ii + 1, len(rows_)):
                q, r = rows_[ii], rows_[jj]
                if (len(q) > 7 and q[7]) or (len(r) > 7 and r[7]): continue
                if r[2] < q[2]: q, r = r, q
                fs_ = max(q[5] or 40, r[5] or 40)
                if abs((q[5] or 0) - (r[5] or 0)) <= .3 * fs_: continue                 # 같은 크기 = 같은 글(line_gap 이 잼)
                if min(q[3], r[3]) <= max(q[1], r[1]): continue                          # 가로로 안 겹치면 옆 글
                g_p = r[2] - q[4]
                need = max(B["para_min"], B["para_gap"] * min(q[5] or 40, r[5] or 40))
                if 0 <= g_p < need:
                    keys.setdefault("간격 · 다른 글 · " + str(q[0])[:6], []).append((t, f"'{q[0]}'({q[5]:.0f}px)↔'{r[0]}'({r[5]:.0f}px) 사이 {g_p:.0f}px — 작은 글자 × {B['para_gap']} = {need:.0f}px 이상"))
        # ② 글 상자 바로 위·아래 그림 화소(옅은 빛번짐은 빼고 강한 화소만) — 빛 원이 글 뒤를 덮으면 띠 검사가 놓친다
        bg0 = np.median(np.concatenate([a[top + 10:bot - 10, :24].reshape(-1, 3), a[top + 10:bot - 10, -24:].reshape(-1, 3)]), 0)
        강 = np.abs(a - bg0).max(2) > 100
        강0 = 강.copy()   # 글자·상자를 지우기 전 원본: 글이 알약·카드 안에 있는지(둘레에 강한 화소) 보려고
        def _안에있나(r_):
            x0_, y0_, x1_, y1_ = [int(round(v)) for v in r_[1:5]]
            H_, W_ = 강0.shape
            면 = [강0[max(y0_ - 16, 0):max(y0_ - 1, 0), x0_:x1_].any(), 강0[min(y1_ + 1, H_):min(y1_ + 16, H_), x0_:x1_].any(),
                 강0[y0_:y1_, max(x0_ - 16, 0):max(x0_ - 1, 0)].any(), 강0[y0_:y1_, min(x1_ + 1, W_):min(x1_ + 16, W_)].any()]
            pad = 강0[max(y0_ - 16, 0):min(y1_ + 16, H_), max(x0_ - 16, 0):min(x1_ + 16, W_)]
            return sum(면) >= 3 or pad.mean() > .35   # 사방 16px 안에 알약·카드 가장자리가 있거나, 글 둘레가 큰 색 면(시계 칸·원판)이면 그 안에 든 글
        for r in rows_ + [[None, *q] for q in bx_]:
            x0_, y0_, x1_, y1_ = [int(round(v)) for v in r[1:5]]
            강[max(y0_ - 6, 0):y1_ + 6, max(x0_ - 6, 0):x1_ + 6] = False    # 글자·상자 자체는 뺀다
        for r in rows_:
            # 11/28: 페이지가 그린 상자 안의 글은 판 위의 글 — bx_ 는 모서리 하나만 같아도(같은 열 칩) 상자를 버려서, 바탕과 색 차이가 100 아래인 칩(20번 살구)이
            # 상자 밖 글로 잡히던 오탐. 512·564줄처럼 거르지 않은 목록(화면 폭 95% 넘는 판은 뺌)으로 잰다.
            if (len(r) > 7 and r[7]) or any(_안(r[1:5], q) for q in bx_ + [q for q in bx_모두 if q[2] - q[0] <= a.shape[1] * .95]) or _안에있나(r): continue
            x0_, y0_, x1_, y1_ = [int(round(v)) for v in r[1:5]]
            if y0_ < top or y1_ > bot: continue
            D = B["text_graphic"]
            for 쪽, (ya, yb) in (("아래", (y1_ + 1, y1_ + D)), ("위", (y0_ - D, y0_ - 1))):
                ya, yb = max(ya, top), min(yb, bot)
                if yb <= ya: continue
                blk = 강[ya:yb, x0_:x1_]
                if blk.sum() > 30:
                    yy = np.where(blk.any(1))[0]; d_ = (yy.min() if 쪽 == "아래" else D - 1 - yy.max())
                    keys.setdefault("간격 · 글과 그림 · " + str(r[0])[:8], []).append((t, f"'{r[0]}' {쪽} {d_}px 에 그림 — {D}px 이상 띄우세요"))
        # ③ 옅은 빛번짐(배경과 20~100 다른 넓은 면)이 글·상자 바로 위·아래 띠를 절반 넘게 덮으면 붙은 것(11/15 17:37 K-213)
        d_all = np.abs(a - bg0).max(2); 약 = (d_all > 20) & (d_all <= 100)
        for r in [q for q in rows_ if not (len(q) > 7 and q[7])] + [[None, *q] for q in bx_]:
            x0_, y0_, x1_, y1_ = [int(round(v)) for v in r[1:5]]
            if y0_ < top or y1_ > bot or x1_ <= x0_: continue
            if r[0] is not None and any(_안(r[1:5], q) for q in bx_모두): continue   # 11/24 칩·카드 안의 글은 판 위의 글(②와 같은 기준). 굵은 글자가 상자 안을 70% 넘게 채우면 '글 자리 옅은 면 < .3' 예외를 못 받던 오탐(검수 ③ ③편 '용띠' 칩)
            G = B["glow_gap"]
            for 쪽, (ya, yb) in (("아래", (y1_ + 6, y1_ + 6 + G)), ("위", (y0_ - 6 - G, y0_ - 6))):
                ya, yb = max(ya, top), min(yb, bot)
                if yb <= ya: continue
                if 약[ya:yb, x0_:x1_].mean() > .5 and not 강[ya:yb, x0_:x1_].any() and 약[y0_:y1_, x0_:x1_].mean() < .3:   # 글 자리까지 같은 색 면이면 판 위의 글(옅은 카드·그라데이션)이라 빛번짐이 아니다
                    keys.setdefault("간격 · 빛번짐 · " + str(r[0] or "상자")[:8], []).append((t, f"'{r[0] or '상자'}' {쪽}쪽 {G}px 띠를 빛번짐이 덮음 — 빛 원을 줄이거나 {G}px 이상 띄우세요"))
        for row in 합:
            if len(row) > 7 and row[7]: continue      # 일부러 붙이는 효과(녹는 단어 등)는 '붙음'을 재지 않는다
            tx, bx0, by0, bx1, by1, px = row[0], *[int(round(v)) for v in row[1:5]], row[5] or 40
            mg = min(64, max(14, int(px * B["near"])))   # 11/12 대표 "떠돌이 팔자?랑 아니예요랑 너무 붙어" — 큰 글자는 둘레도 넓게(상한 40→64)
            X0, Y0, X1, Y1 = max(bx0 - mg, 0), max(by0 - mg, 0), min(bx1 + mg, a.shape[1] - 1), min(by1 + mg, a.shape[0] - 1)
            if Y1 <= Y0 or X1 <= X0 or by0 < top or by1 > bot: continue
            R_ = a[Y0:Y1, X0:X1]; inner = np.zeros(R_.shape[:2], bool); inner[by0 - Y0:by1 - Y0, bx0 - X0:bx1 - X0] = True
            ring = R_[~inner]
            if len(ring) < 50: continue
            med = np.median(ring, 0); diff = np.abs(ring - med).max(1) > 60
            if diff.mean() > 0.03: keys.setdefault("붙음 · " + tx[:12], []).append((t, f"'{tx}' 둘레 {mg}px 안에 다른 요소({diff.mean() * 100:.0f}%)"))
        A = a[ay0:ay1, :]
        edge = np.concatenate([A[:, :24].reshape(-1, 3), A[:, -24:].reshape(-1, 3)])
        bg = np.median(edge, 0)
        m = np.abs(A - bg).max(2) > 48
        if 0 < len(bx_모두) < 6:   # 11/17 K-224: 알약·배지 하나가 바탕과 거의 같은 색이면 여백이 안 맞아 보인다(격자 칸 6개 이상은 제외)
            _L = lambda c_: .2126 * ((c_[0] / 255) ** 2.2) + .7152 * ((c_[1] / 255) ** 2.2) + .0722 * ((c_[2] / 255) ** 2.2)
            for q_ in bx_모두:
                if q_[2] - q_[0] > .95 * a.shape[1]: continue
                px_ = a[int((q_[1] + q_[3]) / 2), int(q_[0]) + 12]; l1, l2 = _L(px_) + .05, _L(bg) + .05
                if max(l1, l2) / min(l1, l2) < B["box_min_contrast"]: keys["상자 색"].append((t, f"상자(y{int(q_[1])}~{int(q_[3])})가 바탕과 거의 같은 색(밝기 비 {max(l1, l2) / min(l1, l2):.2f}, {B['box_min_contrast']} 이상) — 알약·배지는 바탕과 눈에 띄게 다른 색으로"))
        for q_ in bx_모두:   # 11/17 대표: 옅은 카드(안 켜진 띠 칸)도 눈에는 '박스' — 색 차이가 작아 빠지던 것을 상자 위치로 채운다
            if q_[2] - q_[0] > .95 * a.shape[1] or q_[3] - q_[1] > .6 * (ay1 - ay0): continue
            ya_, yb_ = max(int(q_[1]) - ay0, 0), min(int(q_[3]) - ay0, A.shape[0]); xa_, xb_ = max(int(q_[0]), 0), min(int(q_[2]), A.shape[1])
            if yb_ > ya_ and xb_ > xa_: m[ya_:yb_, xa_:xb_] = True
        rows = np.where(m.sum(1) > 14)[0]
        if len(rows) == 0: continue
        cols = np.where(m[rows.min():rows.max() + 1].sum(0) > 14)[0]
        if len(cols) == 0: continue
        y0, y1 = rows.min() + ay0, rows.max() + ay0; x0, x1 = cols.min(), cols.max()
        h, w = y1 - y0, x1 - x0
        if y0 < top + B["gap_top"] - 4: keys["위 간격"].append((t, f"내용 위 끝 y{y0} (상단 고정 줄 아래 {y0 - top}px, {B['gap_top']}px 이상)"))
        # 11/13 K-203: 블록(글·그림 덩어리) 사이 간격을 잰다. 줄 사이(rhythm_band 미만)는 한 덩어리.
        ys_ = rows + ay0; 블록 = []; s_ = ys_[0]; p_ = ys_[0]
        for yy in ys_[1:]:
            if yy - p_ - 1 >= B["rhythm_band"]: 블록.append((s_, p_)); s_ = yy
            p_ = yy
        블록.append((s_, p_))
        # 11/15 14:58 대표 "요소별 간격, 여백 규칙 적용했는데 또 이래??"(11/22 시간 퀴즈: 원판과 '정답은 1번 미시' 알약 17px):
        # 큰 그림(원판·카드 묶음, graphic_h 이상)과 이웃 줄 사이는 rhythm_band 미만이라 한 블록으로 묶여 아무 검사도 안 받았다.
        # 픽셀 줄 띠를 나눠, 큰 그림 띠와 바로 옆 띠 사이가 box_gap 미만이면 막는다(글 줄 사이는 둘 다 작아서 안 걸림).
        띠 = []; s2 = ys_[0]; p2 = ys_[0]
        for yy in ys_[1:]:
            if yy - p2 - 1 >= 6: 띠.append((s2, p2)); s2 = yy
            p2 = yy
        띠.append((s2, p2))
        for k_ in range(len(띠) - 1):
            g2 = 띠[k_ + 1][0] - 띠[k_][1] - 1
            h_a, h_b = 띠[k_][1] - 띠[k_][0], 띠[k_ + 1][1] - 띠[k_ + 1][0]
            if max(h_a, h_b) < B["graphic_h"]: continue
            if m[띠[k_][1] - ay0 + 1:띠[k_ + 1][0] - ay0].sum() > 0: continue   # 틈에 가는 선·점이 지나가면 한 그림의 부분(삼합 원판의 꼭짓점 원 등)
            if any(r_[2] <= 띠[k_][1] and r_[4] >= 띠[k_ + 1][0] for r_ in rows_): continue   # 11/24 K-294: 한 글자 상자 안의 틈('?'·'!' 의 점, 'ㅎ' 꼭지)은 그림과 이웃 사이가 아니다 — ⑱ v7 '?' 360px 오탐
            gr_ = np.abs(A[띠[k_][1] - ay0 + 1:띠[k_ + 1][0] - ay0] - bg).max(2) > 20
            if len(gr_) and (gr_.sum(1) > 14).all(): continue   # 11/15 K-213: 틈이 배경과 비슷한 색 띠(촛대 줄무늬 등)로 꽉 차 있으면 한 그림의 부분
            # 11/15 15:23 대표 "선택 카드랑 위에 텍스트 문장 간격이 붙어서": 큰 그림 바로 위의 제목 줄은 그 줄 높이만큼 이상 띄운다(92px 제목에 77px 간격이 붙어 보임)
            req = max(B["box_gap"], h_a) if h_a < B["graphic_h"] <= h_b else B["box_gap"]
            if g2 < req:
                keys.setdefault("간격 · 그림 옆", []).append((t, f"큰 그림과 {'위 제목' if req > B['box_gap'] else '이웃 요소'} 사이 {g2}px (y{띠[k_][1]}→y{띠[k_ + 1][0]}) — {req}px 이상 띄우세요"))
        g_top, g_bot = 블록[0][0] - top, bot - 블록[-1][1]
        안 = [블록[i + 1][0] - 블록[i][1] for i in range(len(블록) - 1)]
        if g_bot < B["gap_bottom"] - 4: keys["아래 간격"].append((t, f"내용 아래 끝 y{블록[-1][1]} (하단 고정 줄 위 {g_bot}px, {B['gap_bottom']}px 이상)"))
        if abs(g_top - g_bot) > B["edge_tol"]: keys["상하 균형"].append((t, f"상단 핸들↔내용 {g_top}px · 내용↔하단 핸들 {g_bot}px (차이 {abs(g_top - g_bot)}px, {B['edge_tol']}px 이하)"))
        전부 = [g_top, g_bot] + 안
        if os.environ.get("ZS_DBG"): print(f"  [dbg t={t:.2f}] 간격 {[int(v) for v in 전부]} 블록 {[(int(a_), int(b_)) for a_, b_ in 블록]} 상자 {len(bx_모두)}")
        if 안 and max(전부) > B["rhythm_ratio"] * max(min(전부), 1) and max(전부) - min(전부) > B["rhythm_slack"]: keys["균형 리듬"].append((t, f"간격 [위,아래,사이…]={[int(v) for v in 전부]} 블록 y={[(int(a_), int(b_)) for a_, b_ in 블록]} — 가장 넓은 것이 가장 좁은 것의 {max(전부) / max(min(전부), 1):.1f}배({B['rhythm_ratio']}배 이하로)"))
        if abs((y0 + y1) / 2 - acy) > B["center_tol_y"] or abs((x0 + x1) / 2 - acx) > B["center_tol_x"]:
            keys["가운데"].append((t, f"내용 묶음 가운데 ({(x0 + x1) / 2:.0f},{(y0 + y1) / 2:.0f}) — 칸 가운데 ({acx:.0f},{acy:.0f})"))
        if h < B["min_fill_h"] * (bot - top - B["gap_top"]) and w < B["min_fill_w"] * (sx1 - sx0) and not any(a_ <= t < b_ for a_, b_ in _su):
            keys["채움"].append((t, f"내용 {w}x{h}px — 비어 보임(글자를 키우거나 그림을 더 크게)"))
    문제 = []
    for k, v in keys.items():
        if not v: continue
        ts = [x[0] for x in v]; run = 1; s0 = 0; best = (1, 0)
        for j in range(1, len(ts)):
            if ts[j] - ts[j - 1] <= 간격 + 1e-6: run += 1
            else: run = 1; s0 = j
            if run > best[0]: best = (run, s0)
        # 11/15: 정답 알약처럼 1초 안쪽으로 보이는 장면도 멈춰 보면 붙어 보인다 → '그림 옆' 간격은 0.5초(2컷)만 이어져도 막는다
        if best[0] * 간격 > (B["hold_balance"] if k in ("위 간격", "아래 간격", "상하 균형", "균형 리듬") else 0.4 if k.startswith(("간격 · 그림", "간격 · 글과 그림", "간격 · 줄 사이", "간격 · 다른 글", "줄 간격 넓음")) else B["hold"] * .75 if k.startswith(("붙음", "간격")) else B["hold"]):
            x = v[best[1]]; 문제.append(f"[{k}] {x[0]:.2f}초부터 {best[0] * 간격:.1f}초 동안 — {x[1]}")
    return 문제


금지 = [  # (찾을 것, 까닭) — 시간은 seek(t) 하나가 정한다. 꾸밈만 하는 효과는 안 쓴다(K-073·빌더 조쉬 금지 목록)
    (r"@keyframes|animation\s*:", "CSS 애니메이션 — 시간이 seek 밖에서 흐른다"),
    (r"transition\s*:", "transition — 프레임마다 결과가 달라진다"),
    (r"setTimeout|setInterval|requestAnimationFrame", "타이머 — seek(t) 하나로 정해야 한다"),
    (r"Math\.random|Date\.now|performance\.now", "무작위·현재 시각 — 몇 번을 돌려도 같은 영상이어야 한다"),
    (r"filter\s*:[^;]*blur|backdrop-filter", "blur — 흐림 등장·배경 흐림 금지"),
    (r"text-shadow\s*:[^;]*\d{2,}px", "큰 글자 그림자(glow) 금지"),
]


def 금지_검사(html):
    import re
    s = open(html, encoding="utf-8").read()
    걸림 = [why for pat, why in 금지 if re.search(pat, s)]
    if 걸림:
        raise SystemExit("[막음] " + os.path.basename(html) + " — " + " / ".join(걸림))


def 확인컷(html, 시각, ch="reel", 설계="reel"):
    """박자 시각 몇 개만 찍어 가로로 붙인 한 장(1/3 크기). 채널이 설계와 다르면 자동으로 옮긴 모습을 찍는다. 돌려줌: png 경로."""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    import channel_remap as RM
    금지_검사(html)
    옮김 = ch != 설계 and RM.옮길수있나(설계, ch); src = 설계 if 옮김 else ch
    C = CS.CH[src]; w, h = C["w"], C["h"]; ims = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h}); pg.add_init_script(_spec_js(src) + ("window.__zsNoFrame=1;" if 옮김 else ""))
        pg.goto("file://" + os.path.abspath(html)); pg.wait_for_function("typeof window.seek === 'function'")
        pg.evaluate("document.fonts.ready")
        for t in 시각:
            pg.evaluate("t => {window.__zsFrameOpt=null;window.seek(t)}", t); f = tempfile.mktemp(suffix=".png"); pg.screenshot(path=f)
            ims.append((f, pg.evaluate("window.__zsFrameOpt") or {"ai": ""}))
        b.close()
    shots = ims; ims = []
    for f, o in shots:     # 브라우저를 닫은 뒤 옮긴다(고정판도 브라우저를 쓴다)
        if 옮김: RM.옮기기(f, 설계, ch, RM.고정판(ch, o, 브랜드()))
        ims.append(Image.open(f).convert("RGB").resize((w // 3, h // 3))); os.remove(f)
    c = Image.new("RGB", (w // 3 * len(ims), h // 3), "white")
    for i, im in enumerate(ims): c.paste(im, (i * (w // 3), 0))
    if os.environ.get("ZS_GUIDE") == "1":      # --가이드: 데드존 판을 얹어 본다(deadzone_guide.py, 값은 channel_specs)
        import deadzone_guide as DG
        g = DG.guide(ch).resize((w // 3, h // 3))
        c = c.convert("RGBA")
        for i in range(len(ims)): c.alpha_composite(g, (i * (w // 3), 0))
        c = c.convert("RGB")
    out = os.path.splitext(os.path.abspath(html))[0] + (f"_확인_{ch}.png" if ch != "reel" else "_확인.png"); c.save(out); return out


def _sfx_root():
    """효과음 파일 자리: 정본 kcos-motion/assets/sfx(사본 엔진은 옆 저장소 kcos-motion 을 찾는다). KCOS_SFX 로 바꿀 수 있다."""
    for r in (os.environ.get("KCOS_SFX"), os.path.join(os.path.dirname(HERE), "assets", "sfx"), os.path.join(os.path.dirname(os.path.dirname(HERE)), "kcos-motion", "assets", "sfx")):
        if r and os.path.isdir(r): return r
    return None


def _재질표():
    r = _sfx_root()
    if not r: return {}
    for p in (os.path.join(os.path.dirname(r), "..", "specs", "sfx_materials.json"),):
        if os.path.exists(p):
            d = json.load(open(p, encoding="utf-8"))["재질"]
            return {k: ([os.path.join(r, "kenney", f) for f in v["files"]], float(v.get("gain", 1)), v.get("자름_초")) for k, v in d.items()}
    return {}


# 오디오 4층(대표 11/24 "오디오 4층 싱크 + 덕킹 + 마스터링(알렉스 B)") — 값 정본 specs/audio_layers.json, 아래는 파일이 없을 때 기본값
_층기본 = {
    "층": {"음악": {"db": -3.0, "기준_LUFS": -16.0},
          "이동": {"db": 0.0, "선행_초": 0.06, "k": ["whoosh", "swoosh", "라이저", "글리치"]},
          "타격": {"db": 0.0, "k": []},
          "저음": {"db": -3.0, "k": ["subdrop", "thud", "저음임팩트"]}},
    "효과음_리미터": {"한계": 0.5, "attack_ms": 1, "release_ms": 40},
    "컷_클릭": {"k": "click", "겹침_초": 0.03},
    "덕킹": {"db": -12.0, "어택_초": 0.12, "릴리스_초": 0.3},
    "마스터": {"I": -16.0, "TP": -1.0, "LRA": 11.0, "허용_LUFS": 1.0, "리미터_release_ms": 250, "리미터_attack_ms": 5},
}
효과음층 = ("이동", "타격", "저음")


def 층표():
    """specs/audio_layers.json(없으면 _층기본). 정본 저장소의 specs 를 _sfx_root 옆에서 찾는다(사본 엔진도 같은 표)."""
    r = _sfx_root()
    p = os.path.join(os.path.dirname(r), "..", "specs", "audio_layers.json") if r else os.path.join(ROOT, "specs", "audio_layers.json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    return _층기본


def 소리층(k, 표=None):
    """window.SFX 의 k → '이동'|'타격'|'저음'. 표에 없으면 '타격'."""
    표 = 표 or 층표()
    for 층 in ("이동", "저음", "타격"):
        if k in 표["층"][층].get("k", []): return 층
    return "타격"


def 큐정리(cues, cuts=(), lead=None, 표=None):
    """페이지 큐 → [{t(섞을 시각), t0(화면 시각), k, v, 층}…].
    ① 층을 정한다 ② 이동 층은 선행(기본 0.06초, 큐 lead 가 있으면 그 값 — lead:0 이면 끔, 페이지 window.SFX_LEAD 는 lead 인자로)
    ③ window.CUTS 의 컷마다 click(±겹침_초 안에 타격 큐가 이미 있으면 건너뜀). 시각은 0 아래로 내려가지 않는다."""
    표 = 표 or 층표(); 기본선행 = float(표["층"]["이동"].get("선행_초", 0.06) if lead is None else lead)
    out = []
    for c in cues:
        k = c.get("k"); 층 = 소리층(k, 표); t0 = float(c["t"])
        앞 = float(c["lead"]) if c.get("lead") is not None else (기본선행 if 층 == "이동" else 0.0)
        out.append({**c, "t": max(0.0, t0 - 앞), "t0": t0, "층": 층})
    cc = 표.get("컷_클릭", {}); ck = cc.get("k", "click"); 겹 = float(cc.get("겹침_초", 0.03))
    for x in cuts or ():
        x = x if isinstance(x, dict) else {"t": x}
        t0 = float(x["t"]); k = x.get("k", ck)
        if any(o["층"] == "타격" and abs(o["t"] - t0) <= 겹 for o in out): continue
        out.append({"t": t0, "t0": t0, "k": k, "v": float(x.get("v", 1.0)), "층": 소리층(k, 표), "컷": True})
    return sorted(out, key=lambda o: o["t"])


def 서브드롭(sr=48000, 길이=0.6, f0=80.0, f1=40.0):
    """반전·폭발용 Sub Drop: f0→f1Hz 지수 스윕 사인 + 5ms 어택 + 지수 감쇠(대표 11/24 '40~80Hz'). 돌려줌 numpy 배열."""
    import numpy as np
    t = np.arange(int(sr * 길이)) / sr
    f = f0 * (f1 / f0) ** (t / 길이)                       # 순간 주파수
    ph = 2 * np.pi * np.cumsum(f) / sr
    env = np.minimum(1, t / 0.005) * np.exp(-t * 4.5) * np.minimum(1, (길이 - t) / 0.02)   # 끝 20ms 페이드(딸깍 소리 방지)
    return 0.9 * np.sin(ph) * env


def 짧은클릭(sr=48000, 길이=0.03):
    """0.03초 클릭(합성): 2.4kHz 사인 + 잡음 한 번, 빠른 감쇠. Kenney click 파일이 없을 때."""
    import numpy as np
    t = np.arange(int(sr * 길이)) / sr; g = np.random.default_rng(11)
    return (.45 * np.sin(2 * np.pi * 2400 * t) + .25 * g.standard_normal(len(t))) * np.exp(-t * 160) * np.minimum(1, (길이 - t) / 0.004)


_소리캐시 = {}
def _파일소리(path, sr):
    import numpy as np
    if path not in _소리캐시:
        raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        _소리캐시[path] = np.frombuffer(raw, dtype=np.float32).astype(float)
    return _소리캐시[path]


def _효과음(path, 초, cues, sr=48000):
    """옛 이름(make_motiontoon·시험 스크립트가 부름): 층을 나누지 않고 다 더해 wav 로. 시각은 큐 그대로(선행 없음)."""
    import numpy as np, wave
    a = sum(_효과음층(초, cues, sr).values())
    s = (np.tanh(a * 1.2) * .85 * 32767).astype("int16")
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(np.stack([s, s], 1).tobytes()); w.close()


def _효과음층(초, cues, sr=48000, 표=None):
    """큐 → {'이동': 배열, '타격': 배열, '저음': 배열}(층 크기를 곱하기 전, mono). 큐에 '층'이 없으면 k 로 정한다."""
    import numpy as np
    표 = 표 or 층표()
    n = int(sr * 초); 층들 = {L: np.zeros(n) for L in 효과음층}; tt = lambda d: np.arange(int(sr * d)) / sr
    g = np.random.default_rng(7)   # 씨앗 고정 — 같은 영상엔 같은 소리
    def sw():  t = tt(.4);  return .10 * g.standard_normal(len(t)) * np.sin(np.pi * t / .4)
    def tick(): t = tt(.04); return .12 * g.standard_normal(len(t)) * np.exp(-t * 120)
    def chime(f): t = tt(1.2); return .22 * (np.sin(2*np.pi*f*t) + .5*np.sin(4*np.pi*f*t)) * np.exp(-t * 3.5)
    def press(): t = tt(.12); return .35 * np.sin(2*np.pi*(180 - 600*t)*t) * np.exp(-t * 30)
    # 11/11 대표 "효과음 같은 것도 넣어주고": 종류 더함 — pop(말풍선) · ding(정답) · whoosh(빠른 이동) · boing(통통) · cash(돈) · sparkle(반짝) · thud(쾅)
    def pop(): t = tt(.09); return .4 * np.sin(2*np.pi*(500 + 2400*t)*t) * np.exp(-t * 45)
    def ding(): t = tt(1.0); return .26 * (np.sin(2*np.pi*1568*t) + .6*np.sin(2*np.pi*2349*t)) * np.exp(-t * 4)
    def whoosh(): t = tt(.35); n = g.standard_normal(len(t)); f = np.convolve(n, np.ones(6)/6, "same"); return .22 * f * np.sin(np.pi * t / .35) ** 2
    def boing(): t = tt(.4); return .3 * np.sin(2*np.pi*(220 + 160*np.sin(2*np.pi*9*t))*t) * np.exp(-t * 7)
    def cash(): t = tt(.6); return .22 * (np.sin(2*np.pi*2093*t) + np.sin(2*np.pi*2637*t)) * np.exp(-t * 6) * (t > .04) + ding()[:len(t)] * .0
    def sparkle(): t = tt(.7); return .14 * sum(np.sin(2*np.pi*f*t) * np.exp(-((t - k*.08) ** 2) / .0006) for k, f in enumerate([2637, 3136, 3520, 4186]))
    def thud(): t = tt(.3); return .6 * np.sin(2*np.pi*(90 - 40*t)*t) * np.exp(-t * 14)
    ci = 0
    mat = _재질표(); mi = {}
    for c in cues:
        k = c.get("k"); L = c.get("층") or 소리층(k, 표); a = 층들[L]
        if k in mat:   # K-294 B+: 재질 이름이면 Kenney CC0 실제 파일(specs/sfx_materials.json). 같은 이름은 목록을 차례로 돌림
            fs_, gn, cut = mat[k]; j = mi.get(k, 0); mi[k] = j + 1
            s_ = _파일소리(fs_[j % len(fs_)], sr) * gn * float(c.get("v", 1.0))
            if cut:   # 자름_초(click 0.03초): 앞 무음을 건너뛰고 잘라 끝 4ms 페이드
                nz = np.flatnonzero(np.abs(s_) > 1e-3 * (np.abs(s_).max() + 1e-12)); s_ = s_[(nz[0] if len(nz) else 0):][:int(sr * float(cut))].copy()
                f4 = min(len(s_), int(sr * .004)); s_[len(s_) - f4:] *= np.linspace(1, 0, f4)
        else:
            s_ = {"swoosh": sw, "tick": tick, "press": press, "pop": pop, "ding": ding, "whoosh": whoosh, "boing": boing, "cash": cash, "sparkle": sparkle, "thud": thud,
                  "subdrop": lambda: 서브드롭(sr), "click": lambda: 짧은클릭(sr)}.get(k, lambda: None)()
            if k == "chime": s_ = chime([880, 1174.7, 1318.5][ci % 3]); ci += 1
            if s_ is None: continue
            s_ = s_ * float(c.get("v", 1.0)) if k in ("subdrop", "click") else s_   # 옛 합성음은 v 를 안 썼다 — 옛 영상 소리를 바꾸지 않게 새 둘만
        i = int(float(c["t"]) * sr); j = min(n, i + len(s_))
        if i < n: a[i:j] += s_[:j - i]
    return 층들


def 덕킹곡선(n, sr, ducks, 표=None):
    """window.DUCK=[{t,d,db,a,r}] → 음악 층에 곱할 이득(길이 n). t 부터 a 초 동안 코사인으로 내려가 t+d 까지 유지, r 초 동안 올라옴.
    겹치면 더 깊은 쪽(최소 이득). 계단 없음(K-295)."""
    import numpy as np
    표 = 표 or 층표(); D = 표.get("덕킹", {}); g = np.ones(n); t = np.arange(n) / sr
    for x in ducks or ():
        t0 = float(x["t"]); d = float(x.get("d", 0.5)); a = float(x.get("a", D.get("어택_초", .12))); r = float(x.get("r", D.get("릴리스_초", .3)))
        깊 = 10 ** (float(x.get("db", D.get("db", -12))) / 20)
        u = np.ones(n)
        dn = (t >= t0) & (t < t0 + a); u[dn] = .5 + .5 * np.cos(np.pi * (t[dn] - t0) / a)
        u[(t >= t0 + a) & (t < t0 + d)] = 0
        up = (t >= t0 + max(d, a)) & (t < t0 + max(d, a) + r); u[up] = .5 - .5 * np.cos(np.pi * (t[up] - t0 - max(d, a)) / r)
        g = np.minimum(g, 깊 + (1 - 깊) * u)
    return g


def 덕킹구간(ducks, 표=None):
    """음악빠짐_검사에서 뺄 (시작, 끝) — 램프까지 포함."""
    D = (표 or 층표()).get("덕킹", {})
    return [(float(x["t"]), float(x["t"]) + max(float(x.get("d", .5)), float(x.get("a", D.get("어택_초", .12)))) + float(x.get("r", D.get("릴리스_초", .3)))) for x in ducks or ()]


def _라우드(path, af=""):
    """ffmpeg loudnorm 측정(json). af 는 앞에 붙일 필터(끝에 ',' 포함)."""
    M = 층표()["마스터"]
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", f"{af}loudnorm=I={M['I']}:TP={M['TP']}:LRA={M['LRA']}:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return json.loads(o[o.rindex("{"):o.rindex("}") + 1])


def 안전리미터(x, sr, 한계_dBFS=-1.5, attack_ms=5, release_ms=250):
    """느린 안전 리미터(numpy, 미리보기 attack·지수 release). 피크가 한계를 넘는 곳만 부드럽게 낮춘다 — 넘지 않으면 이득 1(음악을 건드리지 않음).
    ffmpeg alimiter 는 같은 값에서도 효과음 피크마다 50ms 칸 하나를 6dB 눌렀다(⑱ v8 재합성 2.3초 측정) → 직접 계산."""
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view as swv
    lim = 10 ** (한계_dBFS / 20); pk = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    need = np.minimum(1.0, lim / np.maximum(pk, 1e-12))
    if need.min() >= 1.0: return x
    A = max(1, int(sr * attack_ms / 1000))
    g = swv(np.pad(need, (A, A), constant_values=1.0), 2 * A + 1).min(1)          # 피크 앞뒤 attack 만큼 미리 낮춤
    k = 1 - np.exp(-1 / (sr * release_ms / 1000)); idx = np.flatnonzero(g < 1.0)
    out = g.copy(); i = idx[0]; n = len(g)
    while i < n:                                                                    # release: 1 쪽으로 천천히(지수). 다 돌아오면 다음 낮춤 자리로 건너뜀
        prev = out[i - 1] if i else 1.0
        out[i] = min(g[i], prev + (1 - prev) * k)
        if out[i] > 0.99999 and g[i] >= 1.0:
            nx = idx[np.searchsorted(idx, i)] if np.searchsorted(idx, i) < len(idx) else n
            out[i:nx] = 1.0; i = nx; continue
        i += 1
    out = np.minimum(out, np.convolve(out, np.ones(A) / A, "same"))               # attack 모서리를 둥글게(계단 없음, 피크 자리 이득은 그대로 이하)
    return x * (out[:, None] if x.ndim == 2 else out)


def 마스터링(mp4, 표=None):
    """대표 11/24 '마스터 -14 LUFS / -1 dBTP'(K-303 11/25 대표 '기존 릴스처럼' → 목표 -16, 표 specs/audio_layers.json): 목표까지 선형 이득 → 느린 안전 리미터(release ≥200ms, 음악을 툭툭 누르지 않게 K-295) → loudnorm 2패스 linear.
    완성본(aac)을 다시 재서 TP 가 넘으면 리미터 한계를 내려 다시(최대 3번). 돌려줌 {LUFS, TP, LRA, 리미터_dBFS, 방식, 통과}."""
    M = (표 or 층표())["마스터"]; sr = 48000; x0 = _pcm(mp4, None, sr); I0 = float(_라우드(mp4)["input_i"])
    한계 = M["TP"] - 0.5; wav = mp4 + ".mst.wav"; tmp = mp4 + ".mst.mp4"; r = {}
    for _ in range(3):
        _wav쓰기(wav, 안전리미터(x0 * 10 ** ((M["I"] - I0) / 20), sr, 한계, M["리미터_attack_ms"], M["리미터_release_ms"]), sr)
        m = _라우드(wav)
        ln = (f"loudnorm=I={M['I']}:TP={M['TP']}:LRA={M['LRA']}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json")
        o = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-af", ln + ",aresample=48000", "-c:v", "copy",
                            "-c:a", "aac", "-ar", "48000", "-b:a", "256k", "-movflags", "+faststart", tmp], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if o.returncode: raise SystemExit("[막음] 마스터링 ffmpeg 실패: " + o.stderr[-400:])
        방식 = json.loads(o.stderr[o.stderr.rindex("{"):o.stderr.rindex("}") + 1]).get("normalization_type", "?")
        f = _라우드(tmp); r = {"LUFS": float(f["input_i"]), "TP": float(f["input_tp"]), "LRA": float(f["input_lra"]), "리미터_dBFS": round(한계, 2), "방식": 방식}
        if r["TP"] <= M["TP"]: break
        한계 -= (r["TP"] - M["TP"]) + 0.2
    os.replace(tmp, mp4); os.remove(wav)
    r["통과"] = abs(r["LUFS"] - M["I"]) <= M.get("허용_LUFS", 1.0) and r["TP"] <= M["TP"]
    if not r["통과"]: print(f"  [경고] 마스터 실측 {r['LUFS']} LUFS · TP {r['TP']} dBTP — 목표 {M['I']}±{M.get('허용_LUFS', 1.0)} LUFS · TP ≤ {M['TP']}")
    return r


DROP_DB = -14.0   # K-288 무음 드롭 깊이: 사양서 측정 '평균보다 8~16dB 낮춤'의 가운데 쪽(specs/reel_motion_sound_map.json 무음드롭)


def 무음드롭(mp4, drops, db=DROP_DB):
    """window.DROP=[{t:시작초, d:길이초(기본 1)}] 구간의 소리를 db 만큼 낮춘다(K-288). 영상은 다시 인코딩하지 않는다.
    다시 터뜨리는 타격(thud)은 대본 쪽 SFX 가 다음 장면 첫 프레임에 넣는다(script_reel.py)."""
    g = 10 ** (db / 20)
    parts = []
    for x in drops:
        a = float(x["t"]); b = a + float(x.get("d", 1.0))
        parts.append(f"volume=enable='between(t,{a:.3f},{b:.3f})':volume={g:.4f}")
    if not parts: return
    tmp = mp4 + ".d.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-af", ",".join(parts), "-c:v", "copy", "-c:a", "aac",
                    "-ar", "48000", "-b:a", "160k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)


def 음악빠짐_검사(ref, mp4, 제외=(), 창=0.05):
    """K-295(대표 11/24 ⑱ "음악이 툭툭 끊기는 느낌" 4회 → v8 승인·규칙 변경 2): 섞은 뒤 음악이 순간적으로 빠지는 곳을 잰다.
    음악만 소리(ref)와 완성본의 킥·베이스 대역(40~150Hz, 효과음이 거의 없는 대역) 50ms 음량 차이를 보고, 음악이 들리는 칸만 센다.
    돌려줌 {'3dB': [초…], '6dB': [초…], '흔들림': dB}. 6dB 넘게 빠진 칸이 있으면 소리붙이기가 막는다(무음 드롭 구간과 window.DUCK 으로 선언한 덕킹 구간(램프 포함)은 제외 로 뺀다 — 선언 없는 빠짐은 그대로 막음)."""
    import numpy as np
    SR = 22050; W = int(SR * 창)
    def pcm(p):
        c = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-af", "highpass=f=40,lowpass=f=150", "-f", "f32le", "-"]
        return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, dtype=np.float32)
    def rms(x): n = len(x) // W; return np.sqrt((x[:n * W].reshape(n, W) ** 2).mean(1))
    a, b = rms(pcm(ref)), rms(pcm(mp4)); n = min(len(a), len(b)) - int(0.5 / 창)   # 끝 0.5초(페이드)는 뺀다
    if n <= 0: return {"3dB": [], "6dB": [], "흔들림": 0.0}
    a, b = a[:n], b[:n]; t = np.arange(n) * 창
    ok = (a > 0.05 * a.max()) & ~np.array([any(x0 - 창 <= tt < x1 + 창 for x0, x1 in 제외) for tt in t], dtype=bool)
    if not ok.any(): return {"3dB": [], "6dB": [], "흔들림": 0.0}
    d = 20 * np.log10((b[ok] + 1e-9) / (a[ok] + 1e-9)); d = d - np.median(d); tt = t[ok]
    return {"3dB": [round(float(x), 2) for x in tt[d < -3]], "6dB": [round(float(x), 2) for x in tt[d < -6]], "흔들림": round(float(d.std()), 2)}


def _pcm(path, 초, sr=48000):
    """음원 → (n,2) float 배열, 길이 초에 맞춰 자르거나 0 으로 채움."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-vn", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).astype(float).reshape(-1, 2); n = len(x) if 초 is None else int(sr * 초)
    return np.vstack([x[:n], np.zeros((max(0, n - len(x)), 2))])


def _wav쓰기(path, x, sr=48000):
    import numpy as np, wave
    x = np.atleast_2d(x.T).T if x.ndim == 1 else x
    if x.shape[1] == 1: x = np.repeat(x, 2, 1)
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("int16").tobytes()); w.close()


def 소리붙이기(mp4, 초, html, 분위기="fun", 이름=None, 음악파일=None, 신원=None):
    """음악 + HTML 의 window.SFX 효과음 → 4층 섞기·덕킹(기본 끔)·마스터(-16 LUFS / -1 dBTP, K-303) → 48kHz aac. 영상은 다시 인코딩하지 않는다.
    대표 11/24 "오디오 4층 싱크 + 덕킹 + 마스터링(알렉스 B)". 층 표 specs/audio_layers.json.
    페이지 API: window.SFX=[{t,k,v,lead}] (k 로 층: 이동·타격·저음, 이동 층은 0.06초 선행, lead:0 이면 끔)
               window.SFX_LEAD=초(이동 층 기본 선행을 바꿈) · window.CUTS=[초 | {t,k,v}…](컷마다 0.03초 click)
               window.DUCK=[{t,d,db:-12,a,r}]+window.DUCK_OK=true(기본 끔 K-303. 켜면 음악 층만 램프로 낮춤 — 음악빠짐_검사에서 뺌) · window.DROP/DROP_OK(K-295) · window.VO
    음악파일: 주면 그 파일(0초부터)을 쓰고(main --음악), 없으면 music_plan 합성곡."""
    import numpy as np
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        pg.add_init_script(_SCRIPT_TRAP_JS + ("window.ZS_BEAT=" + json.dumps({"bpm": BEAT["bpm"], "offset": BEAT["offset"]}) + ";" if BEAT else ""))   # K-294 박자 · B-C02-F01 SCRIPT 덫(관문과 같은 근거)
        pg.goto(__import__("pathlib").Path(os.path.abspath(html)).as_uri())   # 윈도 경로도 되게(file:///C:/…)
        cues = pg.evaluate("() => window.SFX || []"); vo = pg.evaluate("() => window.VO || []")
        drops = pg.evaluate("() => window.DROP || []"); drop_ok = pg.evaluate("() => window.DROP_OK === true")
        ducks = pg.evaluate("() => window.DUCK || []"); duck_ok = pg.evaluate("() => window.DUCK_OK === true"); cuts = pg.evaluate("() => window.CUTS || []")
        lead = pg.evaluate("() => (typeof window.SFX_LEAD === 'number') ? window.SFX_LEAD : null")
        _신원_s = 대본_신원(html, pg, 신원)   # B-C02-F01: 관문이 정한 신원을 이어받는다(이 브라우저만 보고 비대본으로 바꾸지 않음)
        ui_look = True if _신원_s["script"] else pg.evaluate("() => window.ZS_LOOK !== 'legacy'")
        if _신원_s["script"] and not _신원_s["sid"]:
            b.close(); raise SystemExit("[막음] " + _신원_막음(_신원_s, "소리 붙이기"))
        _Up = _UI정책_문제(UI룩()) if _신원_s["script"] else []
        if _Up:
            b.close(); raise SystemExit(f"[막음] 대본 릴스 UI 룩 음량 정책(rules_master reel.ui_look) 필수 항목({'·'.join(_Up)})이 없어요 — 기본값으로 넘기지 않음(B-F08·B-C02)")
        auto = pg.evaluate("() => window.SFX_AUTO === true"); end_tail = pg.evaluate("() => window.END_TAIL || null"); loop = pg.evaluate("() => window.LOOP === true")
        evs = []
        if auto:   # 알렉스 B(중) 사건→효과음: 타임라인을 1/30초로 훑어 효과 함수가 적은 사건을 모은다
            pg.wait_for_function("typeof window.seek === 'function'", timeout=15000); pg.evaluate("() => {window.__zsEv={}}"); t_ = 0.0
            while t_ < 초: pg.evaluate("t => window.seek(t)", t_); t_ += 1 / 30
            evs = pg.evaluate("() => Object.values(window.__zsEv||{})")
        b.close()
    if drops and not drop_ok:   # K-295(대표 11/24 ⑱ v7 "무음 드롭을 빼는게 낫지 않겠냐?" → v8 승인·규칙 변경 1): 무음 드롭은 기본 끔. 대표가 그 편에서 확인한 때만 window.DROP_OK=true
        print(f"  [알림] 무음 드롭 {len(drops)}곳은 적용하지 않았어요 — 기본 끔(K-295). 꼭 필요하면 대표 확인 뒤 페이지에 window.DROP_OK=true"); drops = []
    if ducks and not duck_ok:   # K-303(대표 11/25 "기존방식으로"): 덕킹도 무음 드롭처럼 기본 끔 — ⑱ v9 에서 음악이 0.55초 동안 원곡보다 6dB 넘게 빠짐(끊김). 대표가 그 편에서 확인한 때만 window.DUCK_OK=true
        print(f"  [알림] 덕킹 {len(ducks)}곳은 적용하지 않았어요 — 기본 끔(K-303). 꼭 필요하면 대표 확인 뒤 페이지에 window.DUCK_OK=true"); ducks = []
    표 = 층표(); SR = 48000; 층db = {L: float(표["층"][L].get("db", 0)) for L in 표["층"]}
    if ui_look:   # 대표 2026-11-27 UI 인터랙션 룩(rules_master reel.ui_look 음량): BGM -22 · 음성·커서 동작 구간 -26 자동 더킹(4dB — K-295 6dB 막음 밖, K-303 기본 끔은 이 룩에서만 해제)
        U = (UI룩().get("음량") or {}); 기준 = float(표["층"]["음악"].get("기준_LUFS", -16))
        층db["음악"] = float(U.get("BGM_LUFS", -22)) - 기준; 깊 = float(U.get("더킹_LUFS", -26)) - float(U.get("BGM_LUFS", -22))
        a_, r_ = float(U.get("더킹_어택_s", .08)), float(U.get("더킹_릴리스_s", .25))
        동작 = [c for c in cues if c.get("ui") and c.get("ui") != "move"]   # 음성 구간은 아래 목소리 사이드체인이 같은 깊이로 낮춤
        ducks = list(ducks) + [{"t": max(0.0, float(c["t"]) - a_), "d": float(c.get("d", .3)) + a_, "db": 깊, "a": a_, "r": r_} for c in 동작]
        cues = [dict(c, k="swoosh", v=float(c.get("v", 1)) * .5) if c.get("k") == "소프트우쉬" else c for c in cues]   # 소프트 우쉬 = 합성 swoosh 절반 크기
    if evs:
        AM = 표.get("자동_효과음", {}); 겹 = float(AM.get("겹침_초", .06)); 늘 = []
        for k, t in sorted(evs, key=lambda e: e[1]):
            sk = AM.get("표", {}).get(k)
            if not sk or t >= 초 or any(abs(float(c.get("t", -9)) - t) < 겹 for c in list(cues) + 늘): continue
            늘.append({"t": t, "k": sk, "자동": k})
        cues = list(cues) + 늘; print(f"  자동 효과음 {len(늘)}개(사건 {len(evs)}개 · 손 큐와 겹친 것 뺌): " + " ".join(f"{c['자동']}→{c['k']}@{c['t']:.2f}" for c in 늘[:10]))
    # ① 음악 층: 파일 또는 music_plan → 기준 LUFS(-16)로 선형 맞춤 → 층 크기
    if 음악파일:
        info = {"style": os.path.basename(음악파일), "bpm": (BEAT or {}).get("bpm", "?"), "key": "-", "음악파일": 음악파일}
        music = _pcm(음악파일, 초, SR); f = int(SR * 0.4); music[-f:] *= np.linspace(1, 0, f)[:, None]   # 끝 0.4초 페이드
    else:
        import music_plan as MP
        info = MP.choose(분위기, 이름 or os.path.splitext(os.path.basename(mp4))[0])
        MP.mux(mp4, [초], info, 91); music = _pcm(mp4, 초, SR)   # 음악(박자 맞춤)은 기존 도구 그대로
    if end_tail:   # 알렉스 B(중): 마지막 컷에서 음악을 끊고 잔향만
        ET = 표.get("끝_잔향", {}); te = int(SR * float(end_tail.get("t", 초 - 1))); L = int(SR * float(end_tail.get("len", ET.get("기본_len", 1.4))))
        seg = music[max(0, te - int(SR * .25)):te].copy(); n_ = np.arange(L) / SR; ir = np.random.default_rng(7).standard_normal(L) * np.exp(-n_ / float(ET.get("감쇠_초", .55))) * .02
        tail = np.stack([np.convolve(seg[:, c], ir)[:L] for c in range(seg.shape[1])], 1) * float(ET.get("gain", .6))
        music[te:] = 0; m_ = min(L, len(music) - te); music[te:te + m_] += tail[:m_]; info["끝_잔향"] = {"t": te / SR, "len": L / SR}
    if loop:       # 알렉스 B(중): 끝을 곡 첫머리로 이어 붙이기(크로스페이드)
        xf = int(SR * float(표.get("루프", {}).get("xf", .35))); r_ = np.linspace(0, 1, xf)[:, None]
        music[-xf:] = music[-xf:] * (1 - r_) + music[:xf] * r_; info["루프"] = xf / SR
    ref = mp4 + ".ref.wav"; _wav쓰기(ref, music, SR)   # K-295 음악 빠짐 검사용 음악만 소리(덕킹 전)
    I = float(_라우드(ref)["input_i"]); I = I if np.isfinite(I) else -16.0
    music *= 10 ** ((float(표["층"]["음악"].get("기준_LUFS", -16)) - I + 층db["음악"]) / 20)
    music *= 덕킹곡선(len(music), SR, ducks, 표)[:, None]   # ⑤ 덕킹: 음악 층만, 램프(K-295 계단 금지)
    # ②~④ 효과음 3층: 선행·컷 클릭·층 크기 → 효과음 줄에만 부드러운 한계(K-295)
    q = 큐정리(cues, cuts, lead, 표); 층들 = _효과음층(초, q, SR, 표)
    s = sum(층들[L] * 10 ** (층db[L] / 20) for L in 효과음층); EL = 표.get("효과음_리미터", {}); Lm = float(EL.get("한계", .5))
    s = 안전리미터(s, SR, 20 * np.log10(Lm), float(EL.get("attack_ms", 1)), float(EL.get("release_ms", 40)))   # K-303: 예전 방식(alimiter limit=0.5·attack 1·release 40) — tanh 는 효과음 머리를 깎아 덜 또렷했음
    if ui_look and _신원_s["script"]: s = s * 10 ** (float(UI룩()["음량"]["효과음_dB"]) / 20)   # B-C03-F03: 대본 릴스는 검증된 승인 값만(기본값 0 없음)
    elif ui_look: s = s * 10 ** (float((UI룩().get("음량") or {}).get("효과음_dB", 0)) / 20)   # 대표 2026-11-28 'BGM보다 효과음이 너무 커' — rules_master reel.ui_look.음량.효과음_dB
    mix = music + s[:, None]
    if drops:   # K-288 무음 드롭(K-295 뒤로는 대표 확인한 편만): 음악+효과음을 그 구간만 낮춘다(10ms 램프, 목소리는 뒤에 얹으므로 낮아지지 않음)
        mix *= 덕킹곡선(len(mix), SR, [{"t": x["t"], "d": x.get("d", 1.0), "db": DROP_DB, "a": .01, "r": .01} for x in drops], 표)[:, None]; info["무음드롭"] = drops
    wav = mp4 + ".mix.wav"; _wav쓰기(wav, mix / max(1.0, np.abs(mix).max()), SR); tmp = mp4 + ".s.mp4"   # 여기선 넘치지만 않게 — 크기는 마스터에서
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-ar", "48000",
                    "-b:a", "320k", "-t", f"{초:.3f}", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4); os.remove(wav)
    제외 = [(float(x["t"]), float(x["t"]) + float(x.get("d", 1))) for x in drops] + 덕킹구간(ducks, 표)
    if vo:   # 목소리 사이드체인은 일부러 음악을 낮추므로 빠짐 검사는 목소리 전에
        빠짐 = 음악빠짐_검사(ref, mp4, 제외=제외)
        import narration as NR, tempfile as _tf   # 11/12: window.VO=[{t,text,who,slot}] — 말하는 동안 음악·효과음을 낮춘다(사이드체인)
        parts, log = NR.목소리들(vo, _tf.mkdtemp(prefix="vo_")); tmp = mp4 + ".v.mp4"
        NR.섞기(mp4, parts, tmp, music_vol=(10 ** (깊 / 20) if ui_look else 0.55))   # UI 룩: 음성 구간도 -26(BGM -22에서 4dB)
        os.replace(tmp, mp4); info["목소리"] = log   # 2026-12-09 K-399: 11/27(1eef6c0)부터 이 두 문장이 주석 안에 들어가 목소리 섞은 파일(.v.mp4)이 버려지던 것 되살림
        info["마스터"] = 마스터링(mp4, 표)   # ⑥ 목소리 뒤에 마스터
    else:
        info["마스터"] = 마스터링(mp4, 표); 빠짐 = 음악빠짐_검사(ref, mp4, 제외=제외)   # 마스터 리미터까지 포함해서 잰다
    os.remove(ref); info["음악빠짐"] = 빠짐
    info["층"] = {L: {"db": 층db[L], "큐": sum(1 for c in q if c["층"] == L)} for L in 효과음층} | {"음악": {"db": 층db["음악"], "원래_LUFS": round(I, 2)}}
    info["선행_초"] = float(표["층"]["이동"].get("선행_초", .06) if lead is None else lead); info["컷클릭"] = sum(1 for c in q if c.get("컷"))
    if ducks: info["덕킹"] = ducks
    if 빠짐["6dB"]:
        raise SystemExit(f"[막음] 음악이 6dB 넘게 빠지는 순간 {len(빠짐['6dB'])}곳(K-295): {빠짐['6dB'][:6]}초 — 효과음 크기·리미터·음량 계단을 확인하세요(덕킹은 window.DUCK 으로 선언)")
    return info


def render_html(html, 나갈경로, 초, fps=30, ch="reel"):
    """motion_* 모듈이 부르는 이름(소리 없이 렌더만 — 음악은 부른 쪽이 MP.mux 로 붙인다). 돌려줌: 초."""
    out, secs = render(html, "_tmp_" + os.path.basename(나갈경로).rsplit(".", 1)[0], 초, fps, ch)
    os.makedirs(os.path.dirname(os.path.abspath(나갈경로)), exist_ok=True); shutil.move(out, 나갈경로); return secs


def 브랜드(이름=None):
    """brands/<id>.json(모션 엔진 브랜드 설정). 이름이 없으면 ZS_BRAND 환경 변수, 그것도 없으면 zaoseon."""
    이름 = 이름 or os.environ.get("ZS_BRAND") or "zaoseon"
    p = os.path.join(HERE, "brands", 이름 + ".json")
    if not os.path.exists(p): raise SystemExit(f"[막음] 브랜드 설정이 없어요: {p} (brands/_example.json 을 복사해 만드세요)")
    return {k: v for k, v in json.load(open(p, encoding="utf-8")).items() if not k.startswith("_")}


def _fxlog():
    p = os.path.join(ROOT, 브랜드().get("fx_log", "ads/fx_log.json"))
    if os.path.isdir(os.path.dirname(p)): return p
    return os.path.join(ROOT, "docs", "status", "fx_log.json")   # 11/28: 정본 저장소(kcos-motion)엔 ads/ 가 없음 — 저장 위치 표 kcos:상태 에 기록(자오선 사본은 sns-images/ads 그대로)


def 기법_검사(html, 이름, 기록=False, 신원=None, fx_rt=None):
    """11/10 대표 22:04 "같은 틀이라니 모션이 얼마나 많은데": HTML 의 window.FX(motion_fx.js 기법 이름)가
    앞 3편과 3개 넘게 겹치면 막는다. ZS_FX_OK=1 로만 건너뛴다. 기록=True 면 렌더 뒤 fx_log 에 적는다."""
    _신원_f = 대본_신원(html, 이전=신원)   # B-C02-F01: 브라우저 관문이 정한 신원(신원)을 이어받는다. 대본 릴스면 ZS_FX_OK 로 줄이지 못함(B-F04)
    _is_script_reel = _신원_f["script"]
    m = re.search(r"window\.FX\s*=\s*\[([^\]]*)\]", open(html, encoding="utf-8").read())   # 대표 승인 정책 ②: 기존 글자 선언 방식(호환용)
    if _is_script_reel and isinstance(fx_rt, list) and fx_rt:
        fx = [str(x) for x in fx_rt]   # B-C03-F01: 대본 릴스는 관문 브라우저가 읽은 실제 window.FX(빈 배열 선언 뒤 push 로 채운 것 포함)를 먼저 잰다
    elif m:
        fx = [_js문자열(x) for x in m.group(1).split(",") if x.strip()]   # b1: \uXXXX 로 적은 한글 이름도 같은 이름으로
    elif _is_script_reel:
        raise SystemExit("[막음] 대본 릴스인데 window.FX 기법 목록이 없어요(글자 window.FX=[…] 도, 실행 중 window.FX 배열도 없음) — 기법 겹침 검사를 건너뛸 수 없어요(B-F04)")
    else:
        return
    try: log = json.load(open(_fxlog(), encoding="utf-8"))
    except Exception: log = []
    판 = lambda n: re.sub(r"(_b\d+)?_v\d+$|_b\d+$", "", os.path.basename(str(n)))   # 11/15: 고친 판(_v2)은 같은 편 · 11/28: 색조합 시안(_b08 등)도 같은 편 — 자기 옛판과 비교하지 않는다
    이름 = 판(이름)
    앞 = [x for x in log if 판(x.get("name")) != 이름][-3:]
    # 대표 2026-11-28: UI 룩 페이지(ZS_LOOK 'ui')는 모든 편에 필수인 공통 기법(K-310 켄번즈·어절시차·마우스커서 · K-325 훅직격 · ui_look 끝 단추 모핑·스냅 펀치)을
    # 겹침 셈에서 뺀다 — 빼지 않으면 두 확정 규칙(필수 기법 · 앞 3편 3개 이하 겹침)이 부딪혀 모든 편이 막힌다. 장면 기법만 센다.
    _src = open(html, encoding="utf-8").read()
    # 대표 2026-12-05 '권장안대로': K-379(11/28) 박자 사건·전환 카메라 플라이인도 모든 UI 룩 편 필수라 같은 이유로 뺀다(빼지 않으면 늘 2개가 겹쳐 셈).
    # 대본 릴스는 승인된 UI 룩 정책(B-F07) — 공통 필수 기법을 겹침 셈에서 뺀다. 대본이 아니면 예전처럼 페이지의 ZS_LOOK='ui' 글자로.
    # (R01C-2B 운영 반영 2026-12-07: K-383 과 R01B B-F07 을 함께 담음 — 대표 결정 OWNER_DECISION_R01C_2B_HTML_MOTION_MERGE_AND_SCOPE_20261207)
    _base = {"훅직격", "마우스커서", "켄번즈", "어절시차", "버튼상태전환", "컴포넌트모핑", "스냅펀치", "박자사건", "카메라줌"} if (_is_script_reel or "ZS_LOOK='ui'" in _src) else set()
    for x in 앞:
        겹 = sorted((set(fx) & set(x.get("fx", []))) - _base)
        if len(겹) > 3 and (_is_script_reel or os.environ.get("ZS_FX_OK") != "1"):
            raise SystemExit(f"[막음] 기법이 '{x['name']}' 와 {len(겹)}개 겹쳐요({'·'.join(겹)}). 3개까지만. motion_fx.js LIST 에서 다른 기법을 고르세요.")
    # 11/17 17:19 대표 '모조리 다 이렇게 같은 식으로 만들면 어떡해'(K-225): 같은 기법 이름만 바꾼 복제를 막는다. window.COMP='구도 이름' 을 적고,
    # 앞 3편과 같은 구도면 막는다(색 판만 바꾼 복제도 같은 구도). 구도 = 화면 구성·움직임의 뼈대(슬롯격자·원형짝선·달력넘김·카드뽑기 …).
    mc = re.search(r"window\.COMP\s*=\s*['\"]([^'\"]+)['\"]", open(html, encoding="utf-8").read()); comp = mc.group(1) if mc else None
    if comp:
        for x in 앞:
            if x.get("comp") == comp and (_is_script_reel or os.environ.get("ZS_FX_OK") != "1"):
                raise SystemExit(f"[막음] 구도 '{comp}' 가 '{x['name']}' 와 같아요(K-225). 앞 3편과 다른 구도로 — 색·글만 바꾼 복제는 같은 구도예요.")
    # 11/17 20:38 대표 "왜 다 같은 색이고… 너 정리한거 못찾냐?"(K-231): window.PAL='색 판 id' 가 앞 3편과 같으면 막고, 기법은 목록(FX.LIST)에 있는 이름으로 4개 이상
    # K-405(2026-12-09 MOTION_AND_BRAND_FIX): 색 판 id 는 window.PAL='id'(옛 페이지)와 window.ZS_PALETTE={…}(UI 룩 ui_reel·script_reel) 둘 다 읽는다.
    # ZS_PALETTE 가 null(브랜드 기본 UI팔레트)이면 판 id 없음 — 같은 기본 판을 일부러 쓰는 것이라 판 겹침은 재지 않는다.
    pal = None
    mp = re.search(r"window\.(?:PAL|ZS_PALETTE)\s*=\s*(['\"][^'\"]+['\"]|\{.*?\}(?=;\s*window\.)|null)", _src)
    if mp:
        v = mp.group(1)
        if v[:1] in "'\"": pal = v[1:-1]
        elif v.startswith("{"):
            try:
                _pv = json.loads(v); pal = (f"{_pv.get('세트') or 'branding'}_{_pv['번호']}" if isinstance(_pv, dict) and _pv.get("번호") is not None else None)
            except Exception: pal = None
    if pal:
        # K-223(대표 11/17 16:17 "이 색조합 별로, 앞으로 안 씀"): color_combos.json 에 '쓰지 않음'이 적힌 판은 막는다
        try:
            _cc = json.load(open(os.path.join(ROOT, "assets", "palettes", "color_combos.json"), encoding="utf-8")).get("palettes", [])
            _no = {x["id"]: x["쓰지 않음"] for x in _cc if x.get("쓰지 않음")}
        except Exception: _no = {}
        if pal in _no: raise SystemExit(f"[막음] 색 판 '{pal}' 은 쓰지 않기로 했어요 — {_no[pal]}(K-223)")
        for x in 앞:
            if x.get("pal") == pal and (_is_script_reel or os.environ.get("ZS_FX_OK") != "1"):
                raise SystemExit(f"[막음] 색 판 '{pal}' 이 '{x['name']}' 와 같아요(K-231). 앞 3편과 다른 판으로(assets/palettes/color_combos.json).")
    # K-231 기법 검사는 색 판과 무관하게 돈다(K-405 — 예전엔 if pal: 안에 들어 있어 window.PAL 이 없는 UI 룩 페이지에서 통째로 건너뜀).
    # 대본 릴스는 늘 재고, 대본이 아닌 광고·옛 페이지는 예전처럼 ZS_FX_OK=1 로 건너뛸 수 있다(R01B b2 — 깃발은 비대본 페이지에서만 존중).
    if not _is_script_reel and os.environ.get("ZS_FX_OK") == "1" and not pal:   # 판이 있는 비대본 페이지는 HEAD 처럼 잼
        if 기록:
            log = [x for x in log if 판(x.get("name")) != 이름] + [{"name": 이름, "fx": fx, "comp": comp, "pal": pal}]
            json.dump(log, open(_fxlog(), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return
    _기법_목록_검사(fx, _base)
    if 기록:
        log = [x for x in log if 판(x.get("name")) != 이름] + [{"name": 이름, "fx": fx, "comp": comp, "pal": pal}]
        json.dump(log, open(_fxlog(), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def _기법_목록_검사(fx, _base):
    """K-231 FX.LIST 이름·4개 이상 + K-405 UI 룩 장면 기법 4종 이상(기법_검사에서 떼어 냄 — 겹침 파싱 시험은 이것만 막아 둘 수 있게)."""
    js = os.path.join(HERE, "motion_fx.js")
    out = subprocess.run(["node", "-e", f"global.window={{}};require({json.dumps(js)});require({json.dumps(js.replace('motion_fx.js','motion_fx100.js'))});require({json.dumps(js.replace('motion_fx.js','motion_uikit.js'))});console.log(JSON.stringify(Object.keys(window.FXK.LIST)))"], capture_output=True, text=True).stdout
    이름들 = set(json.loads(out or "[]")); 모름 = [f for f in fx if 이름들 and f not in 이름들]
    if 모름: raise SystemExit(f"[막음] 기법 목록에 없는 이름 {모름} — motion_fx.js FX.LIST 이름으로(K-231)")
    if len(fx) < 4: raise SystemExit(f"[막음] 기법이 {len(fx)}개 — 한 편에 4개 이상(K-231, 모션 기법 목록에서 상황별로)")
    # K-405: UI 룩은 공통 필수 기법(_base)을 겹침 셈에서 빼므로, 그것만으로 4개를 채우는 '매번 같은 편'을 막으려면 장면 기법(필수 밖)이 따로 4개 이상이어야 한다
    _장면기법 = sorted(set(fx) - _base)
    if _base and len(_장면기법) < 4:
        raise SystemExit(f"[막음] 장면 기법(공통 필수 밖)이 {len(_장면기법)}개({'·'.join(_장면기법) or '없음'}) — UI 룩 편은 장면 전환·등장 기법을 4종 이상(K-405)")


def 광고모션_검사(pg, 초, ch, 간격=0.1):
    """K-198(대표 11/12 18:56): 광고 영상은 문장 통째로 뜨는 글만으로 만들지 않는다.
    ① 두 어절 이상을 한 번에 그린 시간 비율 ≤ sentence_share(상자 안 글·__zsLoose 는 뺀다)
    ② 캐릭터가 아닌 그림 하나가 zoom_min 배 넘게 확대 ③ 크기·기울기가 바뀌며 들어오는 글 조각 kinetic_min 개 이상."""
    if not ch.startswith("meta_ad"): return []
    M = CS.AD_MOTION; 문장 = 0; 전체 = 0; 배율 = {}; 움직 = {}; 작은주 = 0; 작은글 = {}
    for i in range(int(초 / 간격) + 1):
        t = min(i * 간격, 초 - 0.01)
        pg.evaluate("t => {window.__zsTxt=[];window.__zsBox=[];window.__zsImg=[];window.__zsKin=[];window.seek(t)}", t)
        rows = pg.evaluate("() => window.__zsKin"); boxes = pg.evaluate("() => window.__zsBox||[]"); txt = pg.evaluate("() => window.__zsTxt")
        def 상자안(tb): return any(tb[0] >= q[0] - 2 and tb[1] >= q[1] - 2 and tb[2] <= q[2] + 2 and tb[3] <= q[3] + 2 for q in boxes)
        안 = {r[0] for r in txt if 상자안(r[1:5])}
        보임 = [r for r in rows if r[0].strip()]
        fs_ = [r for r in txt if (r[5] or 0) > 0]
        if fs_:
            if max(r[5] for r in fs_) < M["main_min"]: 작은주 += 1
            for r in fs_:
                if r[5] < M["body_min"] - 0.5: 작은글[r[0][:12]] = min(작은글.get(r[0][:12], 999), r[5])
        if 보임:
            전체 += 1
            if any(len(r[0].split()) >= 2 and not r[3] and r[0][:20] not in 안 for r in 보임): 문장 += 1
        for s_, k in pg.evaluate("() => window.__zsImg"):
            if "ZS_CUST" in s_ or "characters" in s_: continue
            lo, hi = 배율.get(s_, (k, k)); 배율[s_] = (min(lo, k), max(hi, k))
        for r in 보임:
            lo, hi, ro = 움직.get(r[0], (r[1], r[1], 0)); 움직[r[0]] = (min(lo, r[1]), max(hi, r[1]), max(ro, abs(r[2])))
    문제 = []
    if 전체 and 문장 / 전체 > M["sentence_share"]:
        문제.append(f"[광고 모션] 두 어절 넘는 글을 한 번에 그린 시간 {문장 / 전체 * 100:.0f}% (≤{M['sentence_share'] * 100:.0f}%) — 어절·글자 단위로 따로 들어오게(K-198)")
    if 전체 and 작은주 / 전체 > 0.1:
        문제.append(f"[광고 모션] 가장 큰 글이 {M['main_min']}px 안 되는 화면 {작은주 / 전체 * 100:.0f}% — 훅·자막을 크게(대표 11/12 21:08 '폰트 크기 작게 보여')")
    if 작은글:
        문제.append("[광고 모션] " + str(M['body_min']) + "px 안 되는 글: " + ", ".join(f"'{k}' {v:.0f}px" for k, v in list(작은글.items())[:6]) + " — 광고 영상 글은 " + str(M['body_min']) + "px 이상")
    줌 = max([hi / max(lo, 1e-3) for lo, hi in 배율.values()] or [0])
    if 줌 < M["zoom_min"]:
        문제.append(f"[광고 모션] 화면 확대 {줌:.1f}배 — 결과 화면 등 그림 하나를 {M['zoom_min']:.0f}배 넘게 확대해 화면 안 내용을 보여 주세요(K-198)")
    n움 = sum(1 for lo, hi, ro in 움직.values() if hi / max(lo, 1e-3) > 1.3 or ro > 0.08)
    if n움 < M["kinetic_min"]:
        문제.append(f"[광고 모션] 크기·기울기가 바뀌며 들어오는 글 {n움}개 (≥{M['kinetic_min']}) — 쾅·튀기·돌며 들어오기 같은 글자 모션을 쓰세요(K-198)")
    return 문제


def UI프리셋_검사(pg, 초):
    """대표 2026-11-28 'UI 조작 룩 프리셋 풀'(motion/motion_uikit.js): 프리셋 움직임은 단독으로 시작하지 않는다 — 커서 동작과 1:1.
    페이지가 남긴 대조표 window.__zsUIK(프리셋·시각·동작·누를 요소 상자)와 커서 길 window.__zsCUR 을 맞춰 본다.
    ① 프리셋 동작마다 같은 시각(1프레임 안)에 같은 동작의 커서 점이 있는지 ② 그 점이 누를 요소 상자 안인지(클릭·탭은 가운데 ±25% 안)
    ③ 무늬 컷(window.__zsPatternFlash)은 하나에 0.2초 이하인지. 대조표가 없는 페이지(옛 룩)는 재지 않는다."""
    U = pg.evaluate("window.__zsUIK||null")
    if U is None: return []
    C = pg.evaluate("window.__zsCUR||[]"); bad = []
    for e in U:
        hit = [c for c in C if c.get("act") == e["act"] and abs(c["t"] - e["t"]) <= 1 / 60 + 1e-6]
        if not hit:
            bad.append(f"[UI 프리셋] {e['t']:.2f}초 '{e['프리셋']}' 움직임에 커서 {e['act']} 이 없어요 — 단독 발동 금지(커서 동작과 1:1)"); continue
        x0, y0, w, h = e["rect"]; cx, cy = hit[0]["x"], hit[0]["y"]
        if not (x0 - 1 <= cx <= x0 + w + 1 and y0 - 1 <= cy <= y0 + h + 1):
            bad.append(f"[UI 프리셋] {e['t']:.2f}초 '{e['프리셋']}' 커서가 누를 요소 밖({cx:.0f},{cy:.0f}) — 요소 상자 {[round(v) for v in e['rect']]}")
        elif e["act"] in ("click", "tab") and (abs(cx - (x0 + w / 2)) > .25 * w or abs(cy - (y0 + h / 2)) > .25 * h):
            bad.append(f"[UI 프리셋] {e['t']:.2f}초 '{e['프리셋']}' 커서가 요소 가운데가 아닌 곳을 눌러요({cx:.0f},{cy:.0f}) — 가운데 ±25% 안")
    for a, d in pg.evaluate("window.__zsPatternFlash||[]"):
        if d > 0.2 + 1e-6: bad.append(f"[UI 프리셋] {a:.2f}초 무늬 컷 {d:.2f}초 — 무늬는 반전·경고 1컷 0.2초 이하만(일반 장면은 단색)")
    return bad


def 자오선_판_검사(pg, 초, 간격=0.5):
    """11/24 대표 '자오선 릴스 디자인·폰트 긴급 수정'(K-291): 브랜드 reel_rules 가 있는 브랜드만 잰다(지금은 자오선).
    ① 글꼴: 캔버스에 쓴 글의 글꼴이 reel_rules.글꼴만(PL) 인지, 그 굵기가 실제로 읽혔는지(document.fonts.check) · motion_fx 가 못 읽은 글꼴(__zsFontFail)
    ② 배경: 화면 왼쪽·오른쪽 가장자리 24px 띠의 위쪽·아래쪽 색이 배경만(네이비·크림) ±10 안인지, 위아래 차가 8 넘으면 그라데이션"""
    import io, re as _re
    import numpy as np
    from PIL import Image
    R = 브랜드().get("reel_rules")
    if not R: return []
    hx = lambda c: np.array([int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)])
    okbg = {k: hx(v) for k, v in R.get("배경만", {}).items()}; fams = set(R.get("글꼴만", []))
    # 대표 2026-11-28 '포스터 세트 안에서 편마다 돌리기': 페이지가 고른 팔레트(window.ZS_PALETTE)가 브랜드 허용 번호면 그 배경색도 허용, 아니면 막음
    _pal = pg.evaluate("window.ZS_PALETTE||null"); _allow = (R.get("포스터_팔레트") or {}).get("허용") or []
    if _pal and _pal.get("세트") == "branding": _allow = (R.get("브랜딩_팔레트") or {}).get("후보") or [] if (R.get("브랜딩_팔레트") or {}).get("켬") else []   # 대표 11/28 브랜딩 세트(1~18)
    if _pal:
        if _pal.get("번호") not in _allow: return [f"[자오선 판 · 팔레트] {_pal.get('번호')}번은 허용 번호({_allow})가 아니에요 — 제외·보류 팔레트는 쓰지 않아요"]
        okbg["팔레트 %s 배경" % _pal["번호"]] = hx(_pal["역할색"]["배경"][0])
        for _k, _th in enumerate(_pal["역할색"].get("판") or []):   # 대표 11/28 반전 판(그 조합 세 색 중 채도 색 전면 바탕)도 그 조합 색이면 허용
            if _th.get("배경") and _th["배경"][0].upper() in [c.upper() for c in _pal.get("색", [])]: okbg["팔레트 %s 판%d" % (_pal["번호"], _k)] = hx(_th["배경"][0])
    bad = {}; fail = pg.evaluate("window.__zsFontFail||[]")
    if fail: bad.setdefault("글꼴 못 읽음", []).append((0, f"motion_fx 가 글꼴 파일을 못 읽었어요(기본 글꼴로 바뀜): {fail[:3]} — motion_fx.js 옆 fonts/ 폴더 경로를 확인"))
    # 대표 2026-12-08(CT ZAOSEON_REEL_COVER '표지만 연다'): 표지 구간(window.ZS_COVER)만 실사 사진 풀블리드 + 하단 그라데이션 허용 — 본문은 아래 단색 검사 그대로
    표지끝 = 0.0; CE = R.get("표지_예외") or {}; _cov = pg.evaluate("window.ZS_COVER||null")
    pg.evaluate("window.__zsShowCover=1")         # 간격·균형 관문은 표지 사진을 빼고 재지만(배경 층과 같음) 이 검사는 사진째 잰다
    if CE.get("켬") and isinstance(_cov, dict):
        _e = float(_cov.get("끝") or 0)
        if _e > CE["표지_최대초"]:
            bad.setdefault("표지 구간", []).append((0, f"표지 구간 {_e:.2f}초 > {CE['표지_최대초']}초 — 표지 밖 장면은 사진 예외 없음"))
        elif not _cov.get("사진"):
            pass                                   # 사진 없는 표지는 예외 없이 단색 검사
        elif int(_cov.get("줄") or 0) > CE["줄_최대"] or int(_cov.get("줄") or 0) < 1:
            bad.setdefault("표지 글", []).append((0, f"표지 글 {_cov.get('줄')}줄 — 하단 그라데이션 위 1~{CE['줄_최대']}줄"))
        else:
            표지끝 = _e
    n = int(초 / 간격)
    for i in range(n + 1):
        t = min(i * 간격, 초 - 0.01)
        pg.evaluate("t => {window.__zsFontUsed=[];window.seek(t)}", t)
        for f in set(pg.evaluate("() => window.__zsFontUsed||[]")):
            m = _re.search(r"(\d+(?:\.\d+)?)px\s+(.+)$", f); fam = (m.group(2) if m else f).strip().strip("'\"")
            if fams and fam not in fams: bad.setdefault("글꼴 " + fam, []).append((t, f"'{f}' — 자오선 릴스는 {'/'.join(sorted(fams))}(페이퍼로지)만"))
            elif not pg.evaluate("f => document.fonts.check(f)", f): bad.setdefault("글꼴 안 읽힘 " + f, []).append((t, f"'{f}' 굵기 파일이 안 읽혀 기본 글꼴로 그려짐"))
        if not okbg: continue
        if t < 표지끝: continue                    # 표지(사진 풀블리드·하단 그라데이션) — 배경색·그라데이션 검사 예외
        if any(x <= t < x + d for x, d in pg.evaluate("window.__zsPatternFlash||[]")): continue   # 대표 2026-11-28: 반전·경고 1컷 무늬(0.2초 이하)는 단색 예외
        a = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int); H = a.shape[0]
        top_ = np.median(np.concatenate([a[H // 8:H * 3 // 8, :24].reshape(-1, 3), a[H // 8:H * 3 // 8, -24:].reshape(-1, 3)]), 0)
        bot_ = np.median(np.concatenate([a[H * 5 // 8:H * 7 // 8, :24].reshape(-1, 3), a[H * 5 // 8:H * 7 // 8, -24:].reshape(-1, 3)]), 0)
        near = min(okbg.items(), key=lambda kv: np.abs(kv[1] - top_).max())
        if np.abs(near[1] - top_).max() > 10:
            bad.setdefault("배경색", []).append((t, f"배경 #{''.join('%02X' % int(v) for v in top_)} — 자오선 릴스 배경은 " + " · ".join(f"{k} {v}" for k, v in R["배경만"].items()) + " 단색만"))
        elif np.abs(top_ - bot_).max() > 8:
            bad.setdefault("배경 그라데이션", []).append((t, f"배경 위 #{''.join('%02X' % int(v) for v in top_)} ↔ 아래 #{''.join('%02X' % int(v) for v in bot_)} — 그라데이션 금지, 단색 컷"))
    pg.evaluate("window.__zsShowCover=0")
    out = []
    for k, v in bad.items():
        out.append(f"[자오선 판 · {k}] {v[0][0]:.2f}초 등 {len(v)}곳 — {v[0][1]} (K-291)")
    return out


def 엔진효과_검사(pg, 초, html, 신원=None):
    """K-310(대표 11/25 "1→2→7 먼저", 릴스 누락 감사 ㉗ — 5대 스펙·알렉스 A(상)이 엔진에만 있고 발행 릴스가 안 씀): 대본 릴스(window.SCRIPT)가
    specs/reel_core_fx.json 의 화면 효과를 실제로 그렸는지(FX.mark, 1/60초 간격)·컷 클릭·whoosh·박자 격자·빠른 블러를 재서, 빠지면 [미지원(BLOCKED)].
    B CORRECTION: 페이지의 window.CORE_FX_SKIP·옛 승인 경로 이름은 예외가 아니다(확인 줄만) — 신뢰 외부 승인 연결은 R01C."""
    신원 = 신원 or 대본_신원(html, pg)   # B-F01
    if not 신원["script"]: return []
    if not 신원["sid"]:
        return [_신원_막음(신원, "K-310 검사")]
    import json as _j
    root = _루트()
    _c = [os.path.join(root, "specs", "reel_core_fx.json"), os.path.join(os.path.dirname(root), "kcos-motion", "specs", "reel_core_fx.json")]   # 사본 엔진(sns-images)은 옆 정본 표
    _f = next((x for x in _c if os.path.exists(x)), None)
    if not _f: return ["[미지원(BLOCKED)] K-310 specs/reel_core_fx.json 을 찾지 못해 릴스 기본 효과를 잴 수 없어요 — kcos-motion 을 옆에 두세요"]
    try:
        R = _j.load(open(_f, encoding="utf-8"))
        _문제_R = _FX정책_문제(R)
    except Exception as e:
        R, _문제_R = {}, [f"읽기 실패 {type(e).__name__}"]
    if _문제_R:   # B-F08·B-C02 ④: 필수 정책 표·내부 필수 항목이 빠지면 약하게(legacy 목록으로) 넘기지 않고 막음
        return [f"[미지원(BLOCKED)] K-310 specs/reel_core_fx.json 필수 항목({'·'.join(_문제_R[:6])})이 없어 대본 릴스 기본 효과를 잴 수 없어요(B-F08·B-C02)"]
    norm = os.path.abspath(html).replace("\\", "/")
    if any(norm.endswith(p) for p in (R.get("기존_승인_예외") or {}).get("페이지", [])):   # B-F03
        print(f"  [확인] K-310 옛 승인 경로와 이름이 같아요({os.path.basename(html)}) — 경로만으로는 새 출력 승인이 아니에요(신뢰 외부 승인 연결 없음, R01C). 전체 검사")
    _skip_req = pg.evaluate("window.CORE_FX_SKIP||{}") or {}
    if _skip_req:   # B-F02: 페이지가 낸 증빙(_sha 등)은 신뢰 외부 승인이 아니다 — 필수 효과는 그대로 잰다
        _names = sorted(map(str, _skip_req.keys())) if isinstance(_skip_req, dict) else [str(_skip_req)[:40]]
        print(f"  [확인] CORE_FX_SKIP {_names} 무시 — 페이지 증빙은 신뢰 외부 승인이 아니에요(R01C). 필수 효과는 그대로 잼")
    skip = {}
    _ui_e = R["UI룩"]   # B-F07: 대본 릴스 = 승인된 UI 룩 필수 목록(페이지 legacy 선언을 따르지 않음)
    used0 = set(pg.evaluate("() => Object.keys(window.__zsFxUsed||{})"))   # 불러올 때 표시된 것(F.tempoCuts 는 장면 표를 만들 때 한 번 표시)
    notes0 = pg.evaluate("() => window.__zsNote || []")
    pg.evaluate("() => {window.__zsFxUsed={};window.__zsNote=[]}"); t_ = 0.0
    while t_ < 초: pg.evaluate("t => window.seek(t)", t_); t_ += 1 / 60
    used = used0 | set(pg.evaluate("() => Object.keys(window.__zsFxUsed||{})"))
    cuts = pg.evaluate("() => window.CUTS || []"); sfx = pg.evaluate("() => (window.SFX||[]).map(c => c.k)")
    fast = pg.evaluate("() => (window.FAST||[]).length"); notes = notes0 + [n for n in pg.evaluate("() => window.__zsNote || []") if n not in notes0]
    bad, 표 = [], []
    def 판(이름, ok, 확인=False):
        if ok: 표.append((이름, "있음")); return
        if 이름 in skip: 표.append((이름, f"뺌 — {skip[이름]}")); print(f"  [확인] K-310 {이름} 뺌: {skip[이름]}"); return
        if 확인: 표.append((이름, "없음(확인)")); print(f"  [확인] K-310 {이름} 없음"); return
        표.append((이름, "없음")); bad.append(f"[미지원(BLOCKED)] K-310 {이름} — 대본 릴스 기본 효과를 그리지 않았어요(specs/reel_core_fx.json · F.reelBase). 빼는 예외는 신뢰 외부 승인 연결(R01C) 전에는 받지 않아요 — 효과를 그리세요")
    _ui = _ui_e
    for x in (R["UI룩"]["화면"] if _ui else R["화면"]):
        판(x["이름"], any(m in used for m in x["마크"]) if x.get("하나면") else all(m in used for m in x["마크"]))
    for x in (R["UI룩"]["소리"] if _ui else R["소리"]):
        v = x["값"]
        ok = bool(cuts) if v == "CUTS" else any(k in v.split(":", 1)[1].split("|") for k in sfx)
        판(x["이름"], ok, x.get("등급") == "확인")
    판(R["박자"]["이름"], bool(BEAT))
    if not _ui: 판(R["빠른블러"]["이름"], fast > 0)   # UI 룩은 빠른 휙 전환이 없어 모션 블러 필수 아님
    # 알렉스 A(상) '강조색 한 화면 한 곳'(확인 등급, 막지 않음): 0.5초마다 캔버스를 1/8로 줄여 브랜드 강조색 덩어리를 센다
    many = pg.evaluate("""async (D) => { const out=[]; const c=document.querySelector('canvas'); if(!c||!window.FXK) return out;
      const A=(window.FXK.BRAND.accent||'#F4CE62').replace('#',''), ar=parseInt(A.slice(0,2),16), ag=parseInt(A.slice(2,4),16), ab=parseInt(A.slice(4,6),16);
      const k=8, w=Math.floor(c.width/k), h=Math.floor(c.height/k), o=document.createElement('canvas'); o.width=w; o.height=h; const x=o.getContext('2d');
      for(let t=0.25;t<D;t+=0.5){ window.seek(t); x.clearRect(0,0,w,h); x.drawImage(c,0,0,w,h); const d=x.getImageData(0,0,w,h).data, m=new Uint8Array(w*h);
        for(let i=0;i<w*h;i++){ const r=d[i*4]-ar,g=d[i*4+1]-ag,b=d[i*4+2]-ab; if(r*r+g*g+b*b<2500) m[i]=1 }
        let n=0; const seen=new Uint8Array(w*h);
        for(let i=0;i<w*h;i++){ if(!m[i]||seen[i]) continue; let st=[i],sz=0; seen[i]=1; while(st.length){ const j=st.pop(); sz++; const px=j%w,py=(j/w)|0;
          for(const q of [px>0?j-1:-1,px<w-1?j+1:-1,py>0?j-w:-1,py<h-1?j+w:-1]) if(q>=0&&m[q]&&!seen[q]){seen[q]=1;st.push(q)} } if(sz>=40) n++ }
        if(n>1) out.push([Math.round(t*100)/100,n]) } return out }""", 초)
    if many:
        print(f"  [확인] 강조색 한 화면 한 곳(알렉스 A): 강조색 덩어리가 2곳 이상인 순간 {len(many)}번 — " + ", ".join(f"{t}초 {n}곳" for t, n in many[:6]))
    for code, msg in notes:   # K-310 ③: 타이포 8~12자 등 엔진 메모를 확인 등급으로 보인다(숨기지 않음)
        print(f"  [확인] {code}: {msg}")
    print("  K-310 릴스 기본 효과 대조: " + " · ".join(f"{a} {b}" for a, b in 표))
    return bad


def 안전영역_막기(html, 초, ch="reel", 표지채널=None, 맥락=None):
    """B-C02-F01: 맥락(dict)을 주면 이 관문이 정한 신원·실행 중 window.FX 를 담아 돌려준다 — render 가 기법·소리·최종 출력까지 같은 값을 넘긴다."""
    from playwright.sync_api import sync_playwright
    C = CS.CH[ch]
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": C["w"], "height": C["h"]})
        # 11/19 대표 승인 "배경 무늬/모션 레이어는 간격 검사에서 제외하고, 앞의 글자·상자·로고·칩·버튼 사이 간격만": 관문 페이지는 배경 층(F.layerBG 로 그린 것)을 빼고 그린다.
        # 모션 렌더(html_motion)에만 있는 예외다 — 카드·표지(card_gate)·툰 관문은 이 깃발을 모른다. 실제 영상(_shoot)은 배경 층을 그린다.
        pg.add_init_script(_SCRIPT_TRAP_JS + _spec_js(ch) + "window.__zsNoBG=1;"   # B-F01: SCRIPT 를 지웠다 다시 null 로 만들어도 남는 덫
                          # K-291: 쓴 글꼴을 모두 적는다(고정 요소 포함)
                          "(function(){const P=CanvasRenderingContext2D.prototype;['fillText','strokeText'].forEach(k=>{const o=P[k];P[k]=function(...a){try{(window.__zsFontUsed=window.__zsFontUsed||[]).push(this.font)}catch(e){}return o.apply(this,a)}})})();")
        pg.goto("file://" + os.path.abspath(html)); pg.wait_for_function("typeof window.seek === 'function'", timeout=15000)
        pg.evaluate("async () => { await (window.__zsFonts||Promise.resolve()); await document.fonts.ready }")
        src = open(html, encoding="utf-8").read(); frame = ".frame(" in src
        신원 = 대본_신원(html, pg, (맥락 or {}).get("신원"))   # B-F01·B-C02-F01: 한 번 정하고(앞 채널에서 정한 것도 이어받음) 모든 관문·최종 판정이 같은 값을 쓴다
        _legacy_decl = pg.evaluate("() => window.ZS_LOOK === 'legacy'") is True
        _jwok_rt = pg.evaluate("() => window.__zsJWOK === true") is True
        문제, 칸 = 안전영역_검사(pg, 초, ch); 문제 += 균형_검사(pg, 초, ch); 문제 += 표지_검사(pg, 표지채널 or ch); 문제 += CTA_검사(pg, 초, ch); 문제 += 대본_검사(pg, 초, ch, html, 신원); 문제 += 엔진효과_검사(pg, 초, html, 신원); 문제 += 광고모션_검사(pg, 초, ch); 문제 += 자오선_판_검사(pg, 초); 문제 += UI프리셋_검사(pg, 초)
        _신원2 = 대본_신원(html, pg, 신원)   # B-C02-F01: 관문들이 seek 한 뒤 다시 잰다 — 늦게 생긴 SCRIPT·새 id 도 놓치지 않음
        if (_신원2["script"], _신원2["sid"]) != (신원["script"], 신원["sid"]):
            문제.insert(0, f"[대본] 검사 도중 대본 근거가 바뀌었어요({'·'.join(신원['why']) or '없음'} → {'·'.join(_신원2['why'])}) — 처음 판정으로 잰 관문을 믿을 수 없어 막음(B-C02-F01)")
            if _신원2["script"] and not _신원2["sid"]: 문제.insert(0, _신원_막음(_신원2, "관문"))
        신원 = _신원2
        _fx_rt = pg.evaluate(_FX_RT_JS)
        if 맥락 is not None:
            맥락["신원"] = 신원; 맥락["fx_rt"] = _fx_rt if isinstance(_fx_rt, list) else None
        b.close()
    canvas = "<canvas" in src
    # 11/12 16:45 대표 "정월이 나오는거 너무 어색하고 별로" → 릴스·광고 영상에 실사 정월 누끼(characters/cut/)를 넣지 않는다(K-197)
    _src = open(html, encoding="utf-8").read() if os.path.exists(html) else ""
    _is_script_reel = 신원["script"]   # B-F01/F04: 같은 판정으로 ZS_SAFE_OK 를 막는다
    if _is_script_reel and _legacy_decl:   # B-F07
        문제.insert(0, "[UI 룩] 대본 릴스의 window.ZS_LOOK='legacy' 자기 선언은 인정하지 않아요 — 신뢰 외부 승인 연결 없음(R01C). 승인된 UI 인터랙션 룩만")
    # B-F06(K-197): 예외는 대본이 아닌 페이지가 실제로 window.__zsJWOK=true 를 세울 때만(주석·false 글자는 예외 아님). 대본 릴스는 예외 없음(R01C)
    if "characters/cut/" in _src and not ((not _is_script_reel) and _jwok_rt): 문제.insert(0, "영상에 실사 정월 누끼(characters/cut/) — 넣지 않아요(K-197). 글자·모션으로, 사람이 필요하면 그림 캐릭터로")
    if canvas and not frame and "UIK.page(" not in _src: 문제.insert(0, "고정 요소 없음 — draw 끝에 F.frame(g) 를 부르세요(위 가운데 한 줄·AI 고지·주소, 글자는 brands/<id>.json)")
    if 문제 and (_is_script_reel or os.environ.get("ZS_SAFE_OK") != "1"):
        raise SystemExit(f"[막음] 안전 영역·균형({ch}) — 글 칸 x {칸[0]}~{칸[2]}, y {칸[1]}~{칸[3]}:\n  " + "\n  ".join(문제[:200])
                         + "\n  (규격: pipeline/channel_specs.py. 가운데는 F.cx, 칸은 F.area())")


def _고정옵션(html, 초, ch):
    """페이지가 F.frame 에 넘긴 값(ai 고지 등)을 읽는다 — 채널을 옮길 때 새 자리에 같은 고정 요소를 그리려고."""
    from playwright.sync_api import sync_playwright
    C = CS.CH[ch]
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": C["w"], "height": C["h"]}); pg.add_init_script(_spec_js(ch) + "window.__zsNoFrame=1;")
        pg.goto("file://" + os.path.abspath(html)); pg.wait_for_function("typeof window.seek === 'function'", timeout=15000)
        pg.evaluate("document.fonts.ready"); pg.evaluate("t => window.seek(t)", 초 / 2)
        o = pg.evaluate("window.__zsFrameOpt||null"); b.close()
    return o


def render(html, 이름, 초=15.0, fps=30, ch="reel", 블러=1, 설계="reel", 맥락=None):
    """ch 가 페이지를 짠 채널(설계, 기본 reel)과 다르고 비율이 같으면 channel_remap 으로 자동으로 옮긴다:
    관문은 설계 채널로 재고(옮기기는 기하 변환이라 글 칸 안이 보장된다), 고정 요소는 새 채널 자리에 다시 그린다."""
    import channel_remap as RM
    옮김 = ch != 설계 and RM.옮길수있나(설계, ch)
    if ch != 설계 and not 옮김:
        raise SystemExit(f"[막음] {설계} 로 짠 장면은 {ch}({CS.CH[ch]['w']}x{CS.CH[ch]['h']})로 자동으로 못 옮겨요 — 비율이 달라요. 이 채널용 장면을 따로 짜세요.")
    맥락 = {} if 맥락 is None else 맥락   # B-C02-F01: 이 작업의 신원 — 관문(브라우저)에서 정하고 기법·소리·최종 출력이 같은 값을 쓴다
    금지_검사(html); 안전영역_막기(html, 초, 설계 if 옮김 else ch, 표지채널=ch, 맥락=맥락)
    기법_검사(html, 이름, 신원=맥락.get("신원"), fx_rt=맥락.get("fx_rt"))   # 브라우저 신원을 정한 뒤에 기법 겹침을 잰다(runtime SCRIPT 도 ZS_FX_OK 로 못 줄임)
    if 맥락.get("최종_무음") and (맥락.get("신원") or {}).get("script"):   # B-C03-F02: 최종 무음 출력 요청이면 대본 릴스 확인 즉시 촬영·인코딩 전에 멈춤(중간 영상 API 는 이 칸이 없어 그대로)
        raise SystemExit("[막음] 대본 릴스는 소리 없이 만들지 않아요(K-070, B-C03-F02) — 렌더 관문이 대본 릴스로 정해 촬영·인코딩 전에 멈춤")
    if 옮김:
        M = RM.행렬(설계, ch)
        print(f"  {설계} → {ch} 자동 옮김: 배율 {M[0]:.3f}, 글 칸 {RM.글칸(설계)} → {RM.글칸(ch)}")
    C = CS.CH[설계 if 옮김 else ch]
    w, h = C["w"], C["h"]            # 크기는 channel_specs 에서 — 여기 숫자를 박지 않는다
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="htmlmo_")
    try:
        구역 = {z[0]: z[4] for z in C["zones"]}          # 구역 이름 → 아래 끝 y
        고정top = {z[0]: z[2] for z in C["zones"]}.get("하단 고정", h - 495)
        # 넘으면 안 되는 선은 **하단 고정 구역이 시작하는 자리**다. 전에는 brand_frame 의
        # bottom(=zaoseon.com 글자 줄, y1465)을 썼는데 고지 칸은 y1425 에서 시작해
        # 1441 까지 글이 내려와도 통과했다 — 실제로는 이미 겹친 상태였다(10/16).
        한계 = 고정top - 24
        n = asyncio.run(_shoot(html, 초, fps, w, h, tmp, 한계, 구역, 블러, 설계 if 옮김 else ch, 고정없이=옮김, 표지채널=ch))
        if 옮김:
            opts = json.load(open(os.path.join(tmp, "frame_opts.json"), encoding="utf-8")); 판들 = {}
            for i in range(n):
                key = json.dumps(opts[i] or {"ai": ""}, ensure_ascii=False, sort_keys=True)
                if key not in 판들: 판들[key] = RM.고정판(ch, json.loads(key), 브랜드())
                RM.옮기기(os.path.join(tmp, f"f{i:05d}.png"), 설계, ch, 판들[key], M)
        out = os.path.join(OUT, 이름 + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps),
                        "-i", os.path.join(tmp, "f%05d.png"),
                        "-vf", "format=yuv420p", "-c:v", "libx264", "-profile:v", "high",
                        "-crf", "16", "-preset", "medium", "-g", str(fps), "-maxrate", "6M", "-bufsize", "12M",   # 11/12 '멈췄다 나오는 끊김': 1초마다 키프레임·순간 비트레이트 상한
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-movflags", "+faststart", out], check=True)
        return out, n / fps
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def 음원권리_검사(path, 채널들):
    """K-296(대표 11/24 '메타 사운드컬렉션 … 사용 조건 확인해서 사용 가능하면 이것들 사용하자'): specs/bgm_sources.json 에 적힌 곡이면
    그 곡의 허용 채널만 렌더한다. 메타 사운드 컬렉션 곡은 instagram·facebook(채널 이름 reel·instagram·facebook)만 — 유튜브 쇼츠·네이버 클립·스레드(확인 불가)는 막음."""
    import hashlib
    for p in (os.path.join(os.path.dirname(HERE), "specs", "bgm_sources.json"), os.path.join(os.path.dirname(os.path.dirname(HERE)), "kcos-motion", "specs", "bgm_sources.json")):
        if os.path.exists(p): break
    else:
        return
    led = json.load(open(p, encoding="utf-8")); sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    곡 = next((x for x in led.get("곡", []) if x.get("sha256") == sha), None)
    if not 곡: return
    ok = {"reel", "instagram", "facebook", "feed", "insta_carousel", "meta_ad_feed", "meta_ad_story"}   # channel_specs 이름 중 메타 서비스 채널
    bad = [c for c in 채널들 if c not in ok]
    if bad:
        raise SystemExit(f"[막음] '{곡['곡명']}' 은 메타 사운드 컬렉션 곡이라 인스타·페이스북에만 쓸 수 있어요 — 이 채널은 안 돼요: {bad} (K-296, specs/bgm_sources.json 조건)")
    print(f"  음원 권리: '{곡['곡명']}' 메타 사운드 컬렉션 — 인스타·페이스북만. 완성 영상은 공개 저장소에 올리지 말고 Metricool 에 직접 올려요(K-296)")


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = lambda k, d=None: next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + k + "=")), d)
    if opt("브랜드"): os.environ["ZS_BRAND"] = opt("브랜드")
    브랜드()   # 없는 브랜드면 여기서 멈춘다
    if any(x.startswith("--기법") for x in sys.argv):
        # 11/11 대표 "어떤 콘텐츠 만들든 상황이나 내용에 따라 사용할 수 있게": 상황별 기법 표(motion_fx.js FX.USE·LIST)
        js = os.path.join(HERE, "motion_fx.js")
        out = subprocess.run(["node", "-e", f"global.window={{}};require({json.dumps(js)});require({json.dumps(js.replace("motion_fx.js","motion_fx100.js"))});console.log(JSON.stringify({{u:window.FXK.USE,l:window.FXK.LIST}}))"], capture_output=True, text=True).stdout
        d = json.loads(out); want = opt("기법", "")
        for k, v in d["u"].items():
            if want and want not in k: continue
            print(f"[{k}]"); [print(f"  · {n} — {d['l'].get(n, '')}") for n in v]
        print("함수 쓰는 법·견본: 2026-reels-test/fx_gallery/ad.html, 목록 문서: zaoseon-site docs/모션_기법_목록_2026-11-11.md"); return 0
    chs = [c.strip() for c in opt("채널", "reel").split(",")]   # 11/11: 같은 페이지를 채널마다(reel·naver_clip·youtube_shorts·youtube). 위치는 F.SPEC 이 채널대로 바꾼다
    for c in chs:
        if c not in CS.CH: raise SystemExit(f"[막음] 모르는 채널 {c} — channel_specs.VIDEO: {CS.VIDEO}")
    if any(x == "--가이드" for x in sys.argv): os.environ["ZS_GUIDE"] = "1"
    _bm = (브랜드().get("bgm_meta") or {}).get("파일") or []
    _meta_ch = {"reel", "instagram", "facebook", "feed", "insta_carousel", "meta_ad_feed", "meta_ad_story"}
    if _bm and set(chs) <= _meta_ch and a and len(a) >= 2:
        # 대표 2026-11-28 "기괴한 앰비언트 노이즈 삭제하고, 원래 자오선 고유 BGM 파일 경로로 즉시 원복": 인스타·페이스북 채널은 브랜드 bgm_meta(대표 11/24 배정)만.
        # --음악 을 안 주면 그중 하나를 페이지 이름으로 고정해 고르고, 목록 밖 곡을 주면 막는다.
        _root = os.path.dirname(HERE) if os.path.isdir(os.path.join(os.path.dirname(HERE), "assets")) else os.path.join(os.path.dirname(os.path.dirname(HERE)), "kcos-motion")
        _abs = [os.path.normcase(os.path.abspath(os.path.join(_root, f))) for f in _bm]
        if not opt("음악"):
            import hashlib as _hl, re as _re0
            _mz = _re0.search(r"window\.ZS_BGM=(\{[^;]*?\});", open(a[0], encoding="utf-8").read())
            _pz = (json.loads(_mz.group(1)) or {}).get("file") if _mz and _mz.group(1) != "null" else None   # 페이지가 고른 곡(박자를 그 곡에 맞춰 짬, tools/ui_reel.py pick_bgm)
            _pick = _pz if _pz in _bm else _bm[int(_hl.sha256(os.path.basename(a[1]).encode("utf-8")).hexdigest(), 16) % len(_bm)]
            sys.argv.append("--음악=" + os.path.join(_root, _pick)); print(f"  BGM: 브랜드 bgm_meta(대표 11/24 배정) {os.path.basename(_pick)}")
        elif os.path.normcase(os.path.abspath(opt("음악"))) not in _abs:
            raise SystemExit(f"[막음] BGM '{os.path.basename(opt('음악'))}' 은 브랜드 bgm_meta(대표 11/24 배정) 목록 밖이에요 — {[os.path.basename(f) for f in _bm]} 중에서만(대표 11/28 '원래 자오선 고유 BGM 으로 원복')")
    if opt("음악"):   # K-294: 음악의 실제 BPM·첫 박을 재서 페이지에 넣는다(F.BEAT). 소리붙이기 음악과 같은 파일을 쓸 때만 의미가 있다
        global BEAT
        음원권리_검사(opt("음악"), chs)   # K-296: 메타 사운드 컬렉션 곡은 인스타·페이스북 채널만
        sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "tools")]; import beat_grid as BG   # 정본 tools/ · 사본 pipeline/
        BEAT = BG.measure(opt("음악"), float(opt("초", "60")) + 1); print(f"  박자 격자: {BEAT['bpm']}bpm · 첫 박 {BEAT['offset']}초 ({BEAT['file']})")
    설계 = opt("설계", "reel")   # 11/12: 페이지를 어느 채널 규격으로 짰나(메타 스토리 광고 등). 다른 채널은 여기서 자동으로 옮긴다
    if 설계 not in CS.CH: raise SystemExit(f"[막음] 모르는 설계 채널 {설계}")
    if a and opt("확인"):
        for c in chs:
            print(f"[{c}] 확인 컷:", 확인컷(a[0], [float(x) for x in opt("확인").split(",")], c, 설계))
            import channel_remap as RM
            g = 설계 if c != 설계 and RM.옮길수있나(설계, c) else c
            try: 안전영역_막기(a[0], float(opt("초", "15")), g, 표지채널=c); print(f"[{c}] 안전 영역: 통과" + (f" ({g} 로 재고 자동 옮김)" if g != c else ""))
            except SystemExit as e: print(e)
        return 0
    if len(a) < 2:
        print(__doc__); return 1
    초 = float(next((x.split("=")[1] for x in sys.argv if x.startswith("--초=")), 15))
    # 11/12 17:08 대표 "왜 자꾸 영상이 끊기냐": 30fps·블러 없이 큰 움직임이 한 프레임에 30px 넘게 뛰어 끊겨 보였다 → 기본 60fps + 모션 블러 2장
    fps = int(next((x.split("=")[1] for x in sys.argv if x.startswith("--fps=")), 60))
    무음 = opt("소리", 브랜드().get("music", "fun")) == "없음"
    맥락 = {"최종_무음": 무음}   # B-C02-F01/F02·B-C03-F02: 단일·다중 채널 모두 이 한 작업 신원과 최종 무음 요청을 기법·안전·소리·렌더에 넘긴다
    if 무음:   # B-C02-F02: 최종 출력을 만들기 전에 막는다 — 소스·대본 표, 그다음 브라우저(덫·타임라인)로 잰 신원
        맥락["신원"] = 대본_신원(a[0])
        if not 맥락["신원"]["script"]:
            맥락["신원"] = _신원_브라우저(a[0], 초, 설계, 맥락["신원"])
        if 맥락["신원"]["script"]: raise SystemExit("[막음] 대본 릴스는 소리 없이 만들지 않아요(K-070, B-C02-F02) — 최종 출력을 만들기 전에 멈춤")

    def _무음_뒤막기(p):   # 예비 방어(정상 경로는 render 가 촬영 전에 막음): 그래도 파일이 생겼으면 지우고 멈춤(옮기기·기록 전)
        if 무음 and 맥락.get("신원", {}).get("script"):
            try:
                os.remove(p); _남음 = ""
            except OSError as e:
                _남음 = f" — 파일을 지우지 못했어요({type(e).__name__}): {p} 를 손으로 지우세요"
            raise SystemExit("[막음] 대본 릴스는 소리 없이 만들지 않아요(K-070, B-C02-F02)" + (_남음 or " — 만든 파일을 지웠어요"))
    if len(chs) > 1:     # 채널 여럿: 이름 뒤에 _채널 을 붙여 하나씩 렌더하고 소리까지 붙인다
        for c in chs:
            p, d = render(a[0], f"{a[1]}_{c}", 초, fps, c, 블러=int(opt("블러", "2")), 설계=설계, 맥락=맥락)
            _무음_뒤막기(p)
            if not 무음: 소리붙이기(p, d, a[0], opt("소리", 브랜드().get("music", "fun")), a[1], 음악파일=opt("음악"), 신원=맥락.get("신원"))
            print(f"[{c}] {p}")
        기법_검사(a[0], a[1], 기록=True, 신원=맥락.get("신원"), fx_rt=맥락.get("fx_rt")); return 0
    p, d = render(a[0], a[1], 초, fps, chs[0], 블러=int(opt("블러", "2")), 설계=설계, 맥락=맥락)
    _무음_뒤막기(p)
    기법_검사(a[0], a[1], 기록=True, 신원=맥락.get("신원"), fx_rt=맥락.get("fx_rt"))
    if opt("출력"):
        os.makedirs(os.path.dirname(os.path.abspath(opt("출력"))), exist_ok=True); shutil.move(p, opt("출력")); p = opt("출력")
    if not 무음:
        mi = 소리붙이기(p, d, a[0], opt("소리", 브랜드().get("music", "fun")), a[1], 음악파일=opt("음악"), 신원=맥락.get("신원")); print(f"  음악: {mi['style']} {mi['bpm']}bpm {mi['key']} + 효과음 · 마스터 {mi['마스터']['LUFS']} LUFS / TP {mi['마스터']['TP']}")
    else:
        print("  [주의] 소리 없음 — 릴스·클립·광고로 내보내지 않는다(K-070)")
    print(f"  {p} · {d:.1f}초 · {fps}fps · {CH['w']}x{CH['h']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
