"""완성 파일 감사 — 릴스·클립·쇼츠(영상) · 캐러셀(카드 그림) · 네이버 대표 이미지(섬네일) · 네이버 본문 이미지(모바일).
(11/14 대표 "릴스·캐러셀·쇼츠·네이버 대표이미지(섬네일 고려)·원고 내부 이미지 모바일 최적화도 감사도구가 필요하다", K-208)

만드는 쪽 관문(card_gate·html_motion)이 '그리기 전·그리는 중'을 막는다면, 이 도구는 **끝난 파일**을 다시 잰다.
어느 프로젝트가 만들었든(자오선·인스타툰·BB) 파일만 있으면 같은 값(channel_specs)으로 잰다 — 규격·균형 값은 specs/channel_specs.py 한 곳.

사용:
  python3 tools/content_audit.py video  <채널> 파일.mp4 [...]          # 채널: reel · naver_clip · youtube_shorts
  python3 tools/content_audit.py carousel 폴더또는카드.jpg [...]        # 인스타 캐러셀 1080x1440
  python3 tools/content_audit.py thumb 파일.jpg [...]                   # 네이버 대표 이미지 1200x720
  python3 tools/content_audit.py body 파일.jpg [...]                    # 네이버 본문 이미지(1280 폭, 모바일)
  python3 tools/content_audit.py card45 폴더또는카드.png [...]          # 4:5 카드 1080x1350(B.O.M. 등) — <그림>.layout.json Safe Zone 기록 필수(§L-7)
  python3 tools/content_audit.py card45z 폴더또는카드.png [...]         # 자오선 4:5 카드·그리드 — Safe Zone + 12-02 그리드·헤더·라벨(대표 12-08)
  --경고도   경고(참고)까지 실패로 센다.
  --brand <브랜드>   브랜드 추가 검사(tools/content_audit_brand.py: 여백 밖·잘림·휴대폰 글자 크기, 공통 해석기 값). 인스타툰·BB는 이것을 붙여 쓴다.   종료 코드: 막음 있으면 1.
채널 규격 위치: ZS_SPECS=<channel_specs.py 가 있는 폴더> (없으면 이 저장소 specs/ → sns-images pipeline/)."""
import os, sys, io, json, subprocess, glob
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.environ.get("ZS_SPECS"), os.path.join(HERE, "..", "specs"), os.path.join(HERE, "..", "pipeline"), HERE):
    if p and os.path.exists(os.path.join(p, "channel_specs.py")): sys.path.insert(0, p); break
import channel_specs as CS
B = CS.BALANCE

def _z(ch): return {r[0]: r[1:5] for r in CS.CH[ch]["zones"]}
def _bbox(a, ay0, ay1, bgthr=48):
    """a: HxWx3. ay0~ay1 사이에서 배경(양옆 24px 중앙값)과 다른 픽셀의 상자와 블록들."""
    A = a[ay0:ay1]; edge = np.concatenate([A[:, :24].reshape(-1, 3), A[:, -24:].reshape(-1, 3)]); bg = np.median(edge, 0)
    m = np.abs(A - bg).max(2) > bgthr; rows = np.where(m.sum(1) > 14)[0]
    if not len(rows): return None
    cols = np.where(m[rows.min():rows.max() + 1].sum(0) > 14)[0]
    if not len(cols): return None
    ys = rows + ay0; blocks = []; s = ys[0]; p = ys[0]
    for y in ys[1:]:
        if y - p - 1 >= B["rhythm_band"]: blocks.append((int(s), int(p))); s = y
        p = y
    blocks.append((int(s), int(p)))
    return dict(y0=int(rows.min() + ay0), y1=int(rows.max() + ay0), x0=int(cols.min()), x1=int(cols.max()), fill=float(m.mean()), blocks=blocks)

def _run(문제, key, t, msg, hold, step):
    pass

# ───────────── 영상 ─────────────
VIDEO_LEN = {"reel": (7, 90), "naver_clip": (7, 60), "youtube_shorts": (7, 60)}   # 초. 너무 짧거나 긴 영상 거름(정확한 길이는 규격 문서가 아니라 채널 한계)
def video(path, ch="reel", step=0.25):
    막음, 경고 = [], []
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "json", path], capture_output=True, text=True).stdout)["streams"]
    v = [s for s in pr if s["codec_type"] == "video"][0]; C = CS.CH[ch]
    if (v["width"], v["height"]) != (C["w"], C["h"]): 막음.append(f"크기 {v['width']}x{v['height']} — {C['name']} 은 {C['w']}x{C['h']}")
    if not any(s["codec_type"] == "audio" for s in pr): 막음.append("소리 없음(릴스·클립·광고는 소리 없이 내보내지 않는다, K-070)")
    sec = float(v.get("duration") or 0); lo, hi = VIDEO_LEN.get(ch, (3, 120))
    if not lo <= sec <= hi: 경고.append(f"길이 {sec:.1f}초 (이 채널 {lo}~{hi}초)")
    z = _z(ch); top = z["상단 고정"][3]; bot = z["하단 고정"][1]; sx0, sx1 = C["safe"][0], C["safe"][2]; acx = (sx0 + sx1) / 2; acy = (top + bot) / 2
    n = int(sec / step); keys = {}
    def hit(k, t, m): keys.setdefault(k, []).append((t, m))
    for i in range(n + 1):
        t = min(i * step, max(sec - 0.05, 0))
        out = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not out: continue
        a = np.asarray(Image.open(io.BytesIO(out)).convert("RGB")).astype(int)
        b = _bbox(a, top + 10, bot - 10)
        if i == 0:   # 표지(0번 프레임)
            ok = b and b["fill"] >= B["cover_fill"] and (b["y1"] - b["y0"]) / (bot - top - 20) >= B["cover_h"]
            if not ok: (막음 if ch == "naver_clip" else 경고).append(f"표지(0초 프레임)가 비었어요 — 채움 {(b['fill'] if b else 0) * 100:.1f}%(5%↑) 높이 {((b['y1'] - b['y0']) / (bot - top - 20) if b else 0) * 100:.0f}%(22%↑). 목록 표지는 첫 프레임이다(K-205). 인스타 릴스는 예약에 표지 시각(videoCoverMilliseconds)이 있으면 그 장면이 표지")
        if not b: continue
        g_top, g_bot = b["blocks"][0][0] - top, bot - b["blocks"][-1][1]; 안 = [b["blocks"][j + 1][0] - b["blocks"][j][1] for j in range(len(b["blocks"]) - 1)]
        if b["y0"] < top + B["gap_top"] - 4: hit("위 간격", t, f"내용 위 끝이 상단 고정 줄 아래 {b['y0'] - top}px (60↑)")
        if g_bot < B["gap_bottom"] - 4: hit("아래 간격", t, f"내용 아래 끝이 하단 고정 줄 위 {g_bot}px (60↑)")
        if abs(g_top - g_bot) > B["edge_tol"]: hit("상하 균형", t, f"위 {g_top} · 아래 {g_bot} (차이 80↓)")
        전부 = [g_top, g_bot] + 안
        if 안 and max(전부) > B["rhythm_ratio"] * max(min(전부), 1) and max(전부) - min(전부) > B.get("rhythm_slack", 0): hit("균형 리듬", t, f"간격 {전부} — 가장 넓은 것이 가장 좁은 것의 {max(전부) / max(min(전부), 1):.1f}배({B['rhythm_ratio']}↓)")
        if abs((b["x0"] + b["x1"]) / 2 - acx) > B["center_tol_x"]: hit("가로 가운데", t, f"내용 가운데 x {(b['x0'] + b['x1']) / 2:.0f} (칸 {acx:.0f}±50)")
        if b["x0"] < sx0 - 4 or b["x1"] > sx1 + 4: hit("안전 영역 밖(경고: 배경·전환 효과일 수 있음)", t, f"내용 x {b['x0']}~{b['x1']} (안전 {sx0}~{sx1})")
    for k, v_ in keys.items():
        ts = [x[0] for x in v_]; run = best = 1
        for j in range(1, len(ts)):
            run = run + 1 if ts[j] - ts[j - 1] <= step + 1e-6 else 1; best = max(best, run)
        if best * step > B["hold"]: (경고 if k.startswith("안전 영역 밖") else 막음).append(f"[{k}] {v_[0][0]:.1f}초부터 {best * step:.1f}초 이상 — {v_[0][1]}")
    return 막음, 경고

# ───────────── 이미지 공통 ─────────────
def _faint(path):
    try:
        import faint_gate as FG
        return [f"y {y} 근처 글자가 배경에 묻힘(대비 {r}:1)" for y, n, r in (FG.hits(path) or [])[:3]]
    except Exception: return []

def carousel(path, toon=False):
    막음, 경고 = [], []; C = CS.CH["insta_carousel"]; im = Image.open(path).convert("RGB"); W, H = im.size
    if (W, H) != (C["w"], C["h"]): 막음.append(f"크기 {W}x{H} — {C['w']}x{C['h']} 이어야 함")
    a = np.asarray(im).astype(int); z = _z("insta_carousel"); sx0, sy0, sx1, sy1 = C["safe"]
    위 = min(v[1] for k, v in z.items() if "고정" not in k); 아래 = max(v[3] for k, v in z.items() if "고정" not in k)
    if toon: 위, 아래 = sy0, sy1  # 툰 방식(11/16): 장마다 레이아웃이 달라 자오선 카드 구역이 아니라 채널 안전 영역을 기준으로 잰다
    b = _bbox(a, 위, 아래)
    if b:
        l, r = b["x0"] - sx0, sx1 - b["x1"]
        if abs(l - r) > (sx1 - sx0) * 0.07: 경고.append(f"좌우 여백 {l} 대 {r} — 치우침")
        g_top, g_bot = b["y0"] - 위, 아래 - b["y1"]
        if not toon and abs(g_top - g_bot) > B["edge_tol"]: 막음.append(f"위아래 여백 {g_top} 대 {g_bot} — 한쪽으로 쏠림(차이 80↓)")
        if b["y1"] > 아래 + 8: 막음.append(f"내용 맨 아래 y{b['y1']} 가 구역 끝 {아래} 을 넘음")
    else: 막음.append("내용이 비었음")
    if toon:   # 툰 방식: 장면 여백·균형은 합성 스크립트와 같은 함수·값(channel_specs BALANCE_TOON, 11/16 공통 통합)
        sys.path.insert(0, os.path.dirname(HERE)); from motion.doodle_compose import balance_check
        try: balance_check(path)
        except ValueError as e: 막음.append("장면 균형: " + str(e).split(" runs=")[0] + " " + str(e).split(" runs=")[-1][:90])
    막음 += _faint(path); return 막음, 경고

def card45z(path):
    """자오선 4:5 카드·그리드(channel_specs zaoseon_card_45) — Safe Zone 기록 + 12-02 그리드·헤더·라벨(tools/zaoseon_grid_check.py).
    그리드 검사기를 못 부르면(사본 저장소 등) 막음 — 조용히 건너뛰지 않는다."""
    sys.path.insert(0, HERE)
    try:
        import zaoseon_grid_check as ZG
    except Exception as e:
        return [f"자오선 그리드 검사기를 못 불러요({type(e).__name__}) — kcos-motion 정본에서 감사하세요"], []
    return ZG.check_image(path) + _faint(path), []

def card45(path):
    """4:5 카드(B.O.M. 등, channel_specs insta_card_45 — §L-6 상하만, 자오선은 card45z). 백로그 §L-7: 렌더 창이 남긴 Safe Zone 기록을 공통 검사기로 다시 잰다 —
    기록이 없거나 그린 뒤 바뀌었거나 상자가 안전 영역 밖이면 막음(검사기 통과 없으면 발행 금지)."""
    sys.path.insert(0, HERE); import safe_zone_check as SZ
    막음 = SZ.check_image(path, "insta_card_45")
    return 막음 + _card45_render(path) + _faint(path), []

def bom_label_hits(text, style, L, where="라벨"):
    """B.O.M. 지정 라벨 박스(값 rules_master bom.render.라벨 — 설계서 Stage 2·§L-10): 명사형 한 줄 · 20자 이내 · 순백 · 검정 1px · Paperlogy 400 22~24px."""
    import re as _re
    bad = []; t = "" if text is None else str(text)
    if not t.strip(): bad.append(f"BOM-LABEL {where} 글 없음")
    if L["한_줄"] and "\n" in t: bad.append(f"BOM-LABEL {where} 두 줄 — 한 줄만")
    if len(t.strip()) > L["최대_글자"]: bad.append(f"BOM-LABEL {where} {len(t.strip())}자 > {L['최대_글자']}자")
    if _re.search(L["명사형_끝_금지"], t.strip()): bad.append(f"BOM-LABEL {where} '{t.strip()[:20]}' — 명사형 한 줄(문장 끝맺음 금지)")
    st = style or {}
    if not st: return bad + [f"BOM-LABEL {where} 모양 기록(style: bg·border·font·weight·size_px) 없음 — 규격을 잴 수 없음"]
    hx = lambda v: (_re.search(r"#([0-9A-Fa-f]{6})\b", str(v or "")) or [None, None])[1]
    if (hx(st.get("bg")) or "").upper() != L["바탕"].lstrip("#").upper(): bad.append(f"BOM-LABEL {where} 바탕 '{st.get('bg')}' — 순백 {L['바탕']}")
    bd = str(st.get("border") or ""); px = _re.search(r"(\d+(?:\.\d+)?)\s*px", bd); c = hx(bd)
    if not px or float(px.group(1)) != L["테두리_px"] or not c or max(int(c[i:i + 2], 16) for i in (0, 2, 4)) > L["테두리_검정_최대채널"]:
        bad.append(f"BOM-LABEL {where} 테두리 '{bd}' — 검정 {L['테두리_px']}px")
    if L["글꼴"].lower() not in str(st.get("font") or "").lower(): bad.append(f"BOM-LABEL {where} 글꼴 '{st.get('font')}' — {L['글꼴']}")
    if str(st.get("weight")) != str(L["굵기"]): bad.append(f"BOM-LABEL {where} 굵기 '{st.get('weight')}' — {L['굵기']}")
    try: sz = float(st.get("size_px"))
    except (TypeError, ValueError): sz = None
    if sz is None or not L["크기_px"][0] <= sz <= L["크기_px"][1]: bad.append(f"BOM-LABEL {where} 글자 {st.get('size_px')}px — {L['크기_px'][0]}~{L['크기_px'][1]}px")
    return bad

def _card45_render(path):
    """B.O.M. 렌더 관문 편입(CT 2026-12-08 ZAOSEON_REEL_COVER_WIRE ④, 값 rules_master bom.render) — Safe Zone 기록(<그림>.layout.json)을 같이 읽어
    ① kind '라벨' 상자마다 B.O.M. 지정 라벨 규격(bom.render.라벨: 명사형 한 줄·20자·순백·검정 1px·Paperlogy 400 22~24px·한 장 3개까지)
    ② 같은 이름 영상이 옆에 있거나 기록에 motion:true 면 첫 화면 완성 시각(첫화면_완성초 ≤ 0.3초, 등장 모션 금지)을 잰다. 기록이 없으면 SZ 가 이미 막는다."""
    rp = path + ".layout.json"
    if not os.path.exists(rp): return []
    try:
        sys.path.insert(0, HERE); import zaoseon_visual as ZV, rules_master as RM
        RR = RM.section("bom")["render"]; rec = json.load(open(rp, encoding="utf-8"))
    except Exception as e:
        return [f"B.O.M. 렌더 관문을 못 돌려요({type(e).__name__}: {e}) — 건너뛰지 않고 막음"]
    bad = []; LB = [bx for bx in rec.get("boxes") or [] if bx.get("kind") == "라벨"]
    if len(LB) > RR["라벨"]["장당_최대"]: bad.append(f"BOM-LABEL 라벨 상자 {len(LB)}개 — 한 장 {RR['라벨']['장당_최대']}개까지")
    for bx in LB:
        bad += bom_label_hits(bx.get("text"), bx.get("style"), RR["라벨"], where=f"라벨 상자 '{bx.get('name', '?')}'")
    stem = os.path.splitext(path)[0]; vid = [stem + e for e in (".mp4", ".webm", ".mov") if os.path.exists(stem + e)]
    if vid or rec.get("motion"):
        t = rec.get("첫화면_완성초"); mx = RR["첫화면_완성초_최대"]; em = rec.get("첫화면_모션")
        if t is None: bad.append(f"BOM-FIRST 모션 카드({os.path.basename(vid[0]) if vid else 'motion'})인데 기록에 '첫화면_완성초' 없음 — 첫 {mx}초 완성 화면을 증명")
        elif float(t) > mx: bad.append(f"BOM-FIRST 첫 화면 완성 {float(t):.2f}초 > {mx}초")
        if isinstance(em, str) and __import__("re").search(ZV.conf()["모션"]["첫화면_등장모션"], em, __import__("re").I):
            bad.append(f"BOM-FIRST 첫 화면 '{em[:24]}' = 등장 모션 — 첫 {mx}초는 완성 화면")
    return bad

def thumb(path):
    막음, 경고 = [], []; C = CS.CH["naver_blog_thumb"]; im = Image.open(path).convert("RGB"); W, H = im.size
    if (W, H) != (C["w"], C["h"]): 막음.append(f"크기 {W}x{H} — {C['w']}x{C['h']} 이어야 함")
    a = np.asarray(im.convert("L"), float)
    if W == 1200 and max(a[:, :236].std(), a[:, 964:].std()) > 3: 막음.append("양옆 240px 띠에 글자·그림이 있음 — 목록이 정사각으로 자르면 잘림")
    # 목록에서 실제로 보이는 크기(가로 약 170px 정사각 중심)로 줄여 글자가 남는지: 가운데 720 을 160px 로 줄여 대비·채움을 본다
    c = im.crop((240, 0, 960, 720)).resize((160, 160)); g = np.asarray(c.convert("L"), float)
    if g.std() < 25: 막음.append(f"작게 줄이면(목록 크기) 대비가 약해 안 보임(밝기 편차 {g.std():.0f}, 25↑)")
    big = np.asarray(im.crop((240, 0, 960, 720)).convert("RGB")).astype(int); bb = _bbox(big, 40, 680)
    if bb and (bb["y1"] - bb["y0"]) < 0.35 * 640: 경고.append("내용 높이가 가운데 칸의 35% 미만 — 작게 보일 수 있음")
    if os.path.getsize(path) > 1_500_000: 경고.append(f"파일 {os.path.getsize(path) // 1000}KB — 목록 로딩 무거움(1.5MB↓)")
    막음 += _faint(path); return 막음, 경고

def body(path):
    막음, 경고 = [], []; im = Image.open(path).convert("RGB"); W, H = im.size
    if W not in (1280, 640, 480): 경고.append(f"폭 {W}px — 본문 이미지는 1280(원본)·640·480")
    if W >= 1000 and (H < 300 or H > 2400): 경고.append(f"높이 {H}px — 모바일 한 화면에 보기 어렵거나 너무 길어요(300~2400)")
    # 글자 크기는 끝난 파일에서 재지 않는다: 줄 높이로 어림하면 축 숫자·로고·글자 조각을 작은 글로 잘못 잡았다(11/14 첫 실행 8건 모두 실제 48px 안팎).
    # 대신 그리는 순간 잰다 — sns-images naver/imgkit.py Cv.text·check (channel_specs naver_blog_body min_text, 고정 요소 제외).
    if os.path.getsize(path) > 2_500_000: 경고.append(f"파일 {os.path.getsize(path) // 1000}KB — 모바일 로딩 무거움")
    막음 += _faint(path); return 막음, 경고

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) < 2: print(__doc__); return 2
    kind = a[0]; ch = "reel"
    if kind == "video": ch = a[1]; files = a[2:]
    else: files = a[1:]
    paths = []
    for f in files: paths += sorted(glob.glob(os.path.join(f, "*.jp*g")) + glob.glob(os.path.join(f, "*.png"))) if os.path.isdir(f) else [f]
    toon_ = False
    if "--brand" in sys.argv:
        try:
            sys.path.insert(0, os.path.dirname(HERE)); from specs.brand_layout import brand_json; toon_ = bool(brand_json(sys.argv[sys.argv.index("--brand") + 1]).get("toon_fonts"))
        except Exception: toon_ = False
    fn = {"video": lambda p: video(p, ch), "carousel": (lambda p: carousel(p, toon_)), "thumb": thumb, "body": body, "card45": card45, "card45z": card45z}[kind]
    경고도 = "--경고도" in sys.argv; 막힘 = 0
    brand = sys.argv[sys.argv.index("--brand") + 1] if "--brand" in sys.argv else None
    if brand:
        a_ = [x for x in a if x != brand]; files = a_[2:] if kind == "video" else a_[1:]
        paths = []
        for f in files: paths += sorted(glob.glob(os.path.join(f, "*.jp*g")) + glob.glob(os.path.join(f, "*.png"))) if os.path.isdir(f) else [f]
        sys.path.insert(0, HERE); import content_audit_brand as CB
        _fn = fn; fn = lambda p: tuple(x + y for x, y in zip(_fn(p), CB.check(p, kind, brand)))
    _b = (brand or "").strip().lower()   # Safe Zone 강제 편입(CT 2026-12-08 §M ⑤): 자오선·B.O.M. 그림 카드는 4:5 Safe Zone 검사기로만 — carousel 로 빠져나가지 못함
    _must = {"zaoseon": "card45z", "zs": "card45z", "자오선": "card45z", "bom": "card45", "b.o.m.": "card45"}.get(_b)
    if _b in ("bom", "b.o.m.") and kind == "video" and ch != "reel":   # B.O.M. 렌더 관문 편입(CT 2026-12-08 ④): 모션 카드도 card45 로만 — 첫 0.3초·라벨·Safe Zone 을 건너뛰지 못함
        # K-399(대표 2026-12-09 08:49 '우리도 릴스로') — 9:16 릴스(reel 채널)만 video 로 잰다. 4:5 모션 카드는 video() 크기 검사(1080×1920)에서 막힘
        print("[막음] bom 모션 카드는 content_audit card45 <포스터 그림>(같은 이름 영상 옆에) 로만 잰다 — video 로는 Safe Zone·라벨·첫 0.3초 기록 검사를 건너뜀(9:16 릴스는 video reel)"); return 1
    if _must and kind in ("carousel", "card45", "card45z") and kind != _must:
        print(f"[막음] {_b} 그림 카드는 content_audit {_must} 로만 잰다(지금 '{kind}') — Safe Zone 기록 검사를 건너뛸 수 없음"); return 1
    if kind == "carousel" and len(paths) < 7 and len(files) == 1 and os.path.isdir(files[0]): print(f"[막음] {files[0]}: 카드 {len(paths)}장 — 캐러셀은 최소 7장(R58)"); 막힘 += 1
    for p in paths:
        m, w = fn(p); name = os.path.relpath(p)
        for x in m: print(f"[막음] {name}: {x}")
        for x in w: print(f"[경고] {name}: {x}")
        막힘 += (1 if m else 0) + (1 if (w and 경고도) else 0)
    print(f"감사 {len(paths)}개 · 막힘 {막힘}"); return 1 if 막힘 else 0

if __name__ == "__main__": sys.exit(main())
