#!/usr/bin/env python3
"""플랫폼별 Safe Zone 공통 검사기 — 모든 렌더 창(B.O.M.·자오선 독립 HTML·카드·그리드)이 import 해서 쓴다.

근거: 규칙 백로그 rules-backlog-2026-12.md §L-7 (fileId 1O9Aa0lTvz7JOzKOrkqb0o0UKC_4I4QNE, 대표 12-08 지적)
  "인스타 릴스·캐러셀·유튜브·블로그 Safe Zone은 이미 kcos-motion에 플랫폼별로 있다. B.O.M.·자오선이 독립 HTML로 바로 뽑느라
   그 검사기를 우회해서 매번 빠졌으니, 모든 렌더 창은 kcos-motion의 기존 플랫폼별 Safe Zone 검사기를 import해서 쓰고
   자체 수치를 새로 쓰지 않는다(검사기 통과 없으면 발행 금지)."

값은 specs/channel_specs.py CH[<채널>]["safe"] 하나만 읽는다. 이 파일에도 수치를 두지 않는다.

렌더 창이 하는 일(3줄):
    import safe_zone_check as SZ                               # sys.path 에 kcos-motion/tools
    SZ.write_layout(png, "zaoseon_card_45", [{"name": "제목", "kind": "핵심카피", "box": [x0, y0, x1, y1]}, ...])   # B.O.M. 은 "insta_card_45"
    → <그림>.layout.json 이 생기고, 발행 관문(content_audit card45 → bundle audit)이 그것을 다시 잰다.

상자 종류(kind): 로고 · 핵심카피 · 글 · 단추 · 라벨 → 안전 영역 안이어야 함(막음).
                 사진 · 배경 → 가장자리까지 가도 됨(풀블리드 허용, 재지 않음).
옆 파일이 없거나, 그림 SHA 가 다르거나(그린 뒤 바뀜), 크기가 채널과 다르면 막음.

  python3 tools/safe_zone_check.py <그림.png|폴더> [...]        종료 1 = 막음 있음
  python3 tools/safe_zone_check.py --scan <렌더 소스.html|.py|.js> [...]   자체 안전 여백 수치 적은 줄 찾기(막음)
  python3 tools/safe_zone_check.py --channels                   채널별 안전 영역 보기
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _p in (os.environ.get("ZS_SPECS"), os.path.join(ROOT, "specs"), HERE):   # HERE = sns-images pipeline/ 사본(channel_specs 옆)
    if _p and os.path.exists(os.path.join(_p, "channel_specs.py")):
        if _p not in sys.path:
            sys.path.insert(0, _p)
        break
import channel_specs as CS  # noqa: E402

INSIDE = ("로고", "핵심카피", "글", "단추", "라벨")
FREE = ("사진", "배경")
SUFFIX = ".layout.json"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def safe_of(channel):
    if channel not in CS.CH:
        raise KeyError(f"채널 '{channel}' 이 specs/channel_specs.py 에 없어요 — 렌더 창에서 새로 정하지 말고 규격 파일에 먼저 등록")
    return tuple(CS.CH[channel]["safe"])


def check_boxes(channel, boxes):
    """boxes: [{'name','kind','box':[x0,y0,x1,y1]}] → 문제 목록(빈 목록이면 통과)."""
    bad = []
    try:
        a, b, c, d = safe_of(channel)
    except KeyError as e:
        return [str(e)]
    W, H = CS.CH[channel]["w"], CS.CH[channel]["h"]
    if not boxes:
        bad.append("상자 목록이 비었어요 — 로고·핵심카피·글 상자를 넘겨야 잴 수 있어요")
    for bx in boxes or []:
        kind, name = bx.get("kind"), bx.get("name", "?")
        try:
            x0, y0, x1, y1 = [float(v) for v in bx["box"]]
        except Exception:
            bad.append(f"'{name}' 상자 좌표가 없어요"); continue
        if kind in FREE:
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
                bad.append(f"'{name}'({kind}) 가 화면 {W}×{H} 밖으로 나가요")
            continue
        if kind not in INSIDE:
            bad.append(f"'{name}' 종류 '{kind}' 를 몰라요 — {'·'.join(INSIDE + FREE)} 중 하나"); continue
        if x0 < a or y0 < b or x1 > c or y1 > d:
            bad.append(f"'{name}'({kind}) ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f}) 가 {channel} 안전 영역 ({a},{b},{c},{d}) 밖이에요")
    return bad


def write_layout(image, channel, boxes, extra=None):
    """렌더 창이 그린 직후 부른다. 그림 SHA 를 같이 적어 그린 뒤 바뀐 그림을 막는다. 돌려줌: (옆 파일 경로, 문제 목록)."""
    rec = {k: v for k, v in (extra or {}).items() if k not in ("channel", "image_sha256", "boxes", "checker", "problems")}
    rec.update({"channel": channel, "image_sha256": sha256(image), "boxes": boxes, "checker": "kcos-motion tools/safe_zone_check.py"})
    rec["problems"] = check_boxes(channel, boxes)
    p = image + SUFFIX
    with open(p, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    return p, rec["problems"]


def check_image(image, channel=None):
    """발행 관문이 부른다. 옆 파일(<그림>.layout.json)을 읽어 다시 잰다 — 렌더 창이 적은 problems 는 믿지 않는다."""
    from PIL import Image
    p = image + SUFFIX
    if not os.path.exists(p):
        return [f"Safe Zone 기록 없음({os.path.basename(p)}) — 렌더 창이 safe_zone_check.write_layout 을 부르지 않았어요(발행 금지, §L-7)"]
    try:
        rec = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        return [f"Safe Zone 기록을 못 읽어요: {e}"]
    ch = rec.get("channel")
    bad = []
    if channel and ch != channel:
        bad.append(f"기록 채널 '{ch}' 가 발행 채널 '{channel}' 과 달라요")
    if ch not in CS.CH:
        return bad + [f"채널 '{ch}' 이 규격 파일에 없어요"]
    if rec.get("image_sha256") != sha256(image):
        bad.append("그림이 Safe Zone 검사 뒤에 바뀌었어요(SHA 다름) — 다시 그리고 다시 재기")
    W, H = Image.open(image).size
    if (W, H) != (CS.CH[ch]["w"], CS.CH[ch]["h"]):
        bad.append(f"크기 {W}x{H} — {ch} 는 {CS.CH[ch]['w']}x{CS.CH[ch]['h']}")
    return bad + check_boxes(ch, rec.get("boxes"))


# 렌더 소스에 안전 여백을 손으로 적은 줄(자체 수치). card_gate '안전박힘' 과 같은 생각을 모든 렌더 창으로 넓힌 것.
_SCAN = [re.compile(r"(?i)\b(?:safe(?:[_-]?(?:zone|area|top|bottom|left|right|margin))?|SAFE[A-Z_]*)\s*[:=]\s*[\[({]?\s*\d"),
         re.compile(r"(?i)--safe[-a-z]*\s*:\s*\d"),
         re.compile(r"안전\s*(?:여백|영역)\s*[:=]\s*\d")]


def scan_source(path):
    out = []
    for i, ln in enumerate(open(path, encoding="utf-8", errors="replace").read().splitlines(), 1):
        if any(r.search(ln) for r in _SCAN):
            out.append(f"{os.path.basename(path)}:{i} 안전 여백을 손으로 적었어요 — safe_zone_check.safe_of('<채널>') 를 읽으세요: {ln.strip()[:80]}")
    return out


def _images(args):
    out = []
    for a in args:
        if os.path.isdir(a):
            out += sorted(os.path.join(a, f) for f in os.listdir(a) if f.lower().endswith((".png", ".jpg", ".jpeg")))
        else:
            out.append(a)
    return out


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a:
        print(__doc__); return 2
    if a[0] == "--channels":
        for k, v in CS.CH.items():
            print(k, f'{v["w"]}x{v["h"]}', "안전", v["safe"])
        return 0
    if a[0] == "--scan":
        bad = [x for p in a[1:] for x in scan_source(p)]
        for x in bad:
            print("[막음]", x)
        print(f"자체 수치 {len(bad)}줄"); return 1 if bad else 0
    ch = None
    if "--channel" in a:
        i = a.index("--channel"); ch = a[i + 1]; del a[i:i + 2]
    n = 0
    for im in _images(a):
        for x in check_image(im, ch):
            print(f"[막음] {os.path.basename(im)}: {x}"); n += 1
    print(f"Safe Zone 막음 {n}"); return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
