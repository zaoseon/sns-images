"""네이버 n114·n115: 노션 ㉞ 대표 승인(12/01 확인, 잠금 8704af18f0cb·06097864ffe2) 자오선 블로그 v3 2편을 네이버 원고(pages.json)로 옮긴다.
- n114 = 2027년 이직운 v3 (kcos-motion:content/zaoseon/blog-ijik2027/zaoseon_blog-ijik2027_v3.md)
- n115 = 2027년 재물운 v3 (kcos-motion:content/zaoseon/blog-tunjang2027/zaoseon_blog-tunjang2027_v3.md)
- 본문 문장은 승인본 그대로 옮긴다(고치지 않음). 더하는 것: 출처 낱말에 원문 링크(K-162 N3), 글 중간 입력칸·끝 배너(K-142),
  연결글 👇 한 줄(K-155, 발행된 글), 표지 그림, 태그·kw_vol(저장소 kw_volume.json 값).
- 바꾼 문장(네이버 관문에만 걸린 3곳, subs): '~마세요' 명령형 2곳·글말 '세 겹' 1곳 — 대표 11/19 확정 명령형 규칙·표현가이드 14. 나머지는 승인본 그대로.
- 날짜: 대표 12/01 통합 방 지시 — n114 12/03 18:00, n115 12/04 18:00.
사용: SITE=<zaoseon-site> KM=<kcos-motion> python3 naver/build_naver_114_115.py"""
import os, sys, json, re, html, shutil
import datetime as D
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
os.chdir(HERE)
import cover_v3 as V, make_page as MP
SITE = os.environ.get("SITE", os.path.join(HERE, "..", "..", "zaoseon-site"))
KM = os.environ.get("KM", os.path.join(HERE, "..", "..", "kcos-motion"))
RAW = "https://raw.githubusercontent.com/zaoseon/sns-images/main/naver/img/"
BL = "<p>&nbsp;</p>"
def P(*ls): return "".join(f"<p>{l}</p>" for l in ls) + BL
def IMG(name, alt): return f'<p><img src="{RAW}{name}" alt="{html.escape(alt, quote=True)}"></p>' + BL
def H(t): return f"<p><b>{t}</b></p>"
def MID(date_txt): return ('<table style="width:100%;max-width:440px;margin:0 auto;border-collapse:collapse"><tbody>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b>내 생일로 움직일 달이 궁금하다면</b></td></tr>'
       f'<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><span style="color:#9a9a9a">[ {date_txt} ]</span></td></tr>'
       '<tr><td style="padding:12px 10px;text-align:center;border:1px solid #d0d0d0"><b><a href="https://zaoseon.com/?utm_source=naver&amp;utm_medium=mid#free">내 태어난 날 글자 보기 →</a></b></td></tr>'
       '</tbody></table>' + BL)
CTA = ('<p><a href="https://zaoseon.com/?utm_source=naver&utm_medium=cta#free"><img src="' + RAW +
       'naver_cta5_1%EC%B4%88%EB%AC%B4%EB%A3%8C%ED%92%80%EC%9D%B4.jpg" alt="자오선 무료 1초 풀이 안내 배너"></a></p>')
TD = 'style="padding:10px;border:1px solid #d0d0d0'
LAW58 = "https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98%EB%B2%95/%EC%A0%9C58%EC%A1%B0"

POSTS = {
 "n114": dict(src="blog-ijik2027/zaoseon_blog-ijik2027_v3.md", dt="2026-12-03T18:00:00", pal="p_red_s", el="불",
   title="2027년 이직운, 사표 낼 달은 언제일까? 내 생일로 보는 법",   # 승인 제목이 K-233에 걸려 바꿈(대표 12/01 "다 권장안대로")
   kick="2027년 이직운", hook=["사표 낼 달은", "내 생일에"], sub="사주·수비학으로 찾는 움직일 달", items=["2~3월", "6~7월", "12월"],
   mid="1990 . 05 . 21",
   tags=["이직운", "2027년이직운", "이직준비", "이직운세", "직장운", "이직사주", "퇴사", "실업급여", "정미년", "자오선"],
   kw=["이직운", "이직준비", "이직운세", "직장운", "이직사주"],
   links=[("고용보험법 제58조", LAW58), ("1979년", "https://doi.org/10.2307/1914185"), ("1988년", "https://doi.org/10.1007/BF00055564")],
   subs=[("그래도 6~7월엔 홧김에 내지 마세요.", "그래도 6~7월 사표는 홧김에 내는 대신 하루 미뤄 두세요."),
         ("같은 불이 세 겹이라 다툼과 지출이 겹침", "같은 불이 세 번 겹쳐 다툼과 지출이 늘기 쉬움")],
   rel={"id": "n47", "title": "사주 보는 법 처음이라면, 일간·절기·태어난 시간 이 세 가지만 알면 돼요",
        "phrase": "내 생일 사주 글자를 처음 읽어 본다면, 사주 보는 법 처음이라면, 일간·절기·태어난 시간 이 세 가지만 알면 돼요",
        "url": "https://blog.naver.com/zaoseon/224430982699"}),
 "n115": dict(src="blog-tunjang2027/zaoseon_blog-tunjang2027_v3.md", dt="2026-12-04T18:00:00", pal="y_black_s", el="흙",
   kick="2027년 재물운", hook=["월급이 사흘 만에", "바닥나는 이유"], sub="내 생일로 찾는 돈 새는 달", items=["2~3월", "4·8·10월", "11~12월"],
   mid="1994 . 07 . 22",
   tags=["재물운", "2027년재물운", "돈새는사주", "돈모으는법", "월급관리", "통장쪼개기", "적금", "정미년", "심적회계", "자오선"],
   kw=["재물운", "2027년재물운", "돈모으는법", "월급관리", "통장쪼개기"],
   links=[("1985년", "https://doi.org/10.1287/mksc.4.3.199"), ("1999년", "https://doi.org/10.1257/aer.89.1.103")],
   subs=[("그래도 2~3월엔 새 적금부터 들지 마세요.", "그래도 2~3월엔 새 적금은 미뤄 두세요.")],
   rel={"id": "n05", "title": "2027년 돈 들어오는 띠 TOP3, 재물운 좋은 띠와 조심할 띠",
        "phrase": "띠별로 돈 들어오는 해를 먼저 보고 싶다면, 2027년 돈 들어오는 띠 TOP3, 재물운 좋은 띠와 조심할 띠",
        "url": "https://blog.naver.com/zaoseon/224426919405"}),
}

def parse(md_path):
    txt = open(md_path, encoding="utf-8").read()
    head, body = txt.split("\n---\n", 1)
    meta = dict(l.split(":", 1) for l in head.splitlines() if ":" in l)
    blocks = [b.strip() for b in re.split(r"\n\s*\n", body.strip()) if b.strip()]
    return {k.strip(): v.strip() for k, v in meta.items()}, blocks

def table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|[\s\-|]+\|$", l.strip())]
    h, rs = rows[0], rows[1:]
    out = '<table style="width:100%;border-collapse:collapse"><tbody>'
    out += "<tr>" + "".join(f'<td {TD};text-align:center"><b>{c}</b></td>' for c in h) + "</tr>"
    out += "".join("<tr>" + "".join(f'<td {TD}">{c}</td>' for c in r) + "</tr>" for r in rs)
    return out + "</tbody></table>" + BL

def build(pid, c):
    meta, blocks = parse(os.path.join(KM, "content", "zaoseon", c["src"]))
    for a, b in c.get("subs", []):   # 네이버 관문(naver_expr_audit: '~마세요' 명령형·글말 '겹')에만 걸린 문장. 뜻은 그대로, 대표 보고에 바뀐 문장 적음
        hit = [i for i, x in enumerate(blocks) if a in x]; assert hit, (pid, a)
        blocks[hit[0]] = blocks[hit[0]].replace(a, b)
    srcdir = os.path.dirname(os.path.join(KM, "content", "zaoseon", c["src"]))
    os.makedirs(os.path.join(HERE, "img", "wide"), exist_ok=True)
    made, body, n_h, n_img, links = [], "", 0, 0, list(c["links"])
    first = True
    for b in blocks:
        lines = b.splitlines()
        if b.startswith("## "):
            n_h += 1; body += H(f"{n_h}. {b[3:].strip()}"); continue
        m = re.match(r"!\[(.*?)\]\((.*?)\)", b)
        if m:
            n_img += 1; f = m.group(2)
            if not os.path.exists(os.path.join(srcdir, f)): f = f[:-4] + "v2.jpg"
            dst = f"naver_z{pid[1:]}_s{n_img}.jpg"
            shutil.copy(os.path.join(srcdir, f), os.path.join(HERE, "img", dst)); made.append(dst)
            body += IMG(dst, m.group(1)); continue
        if lines[0].startswith("|"):
            body += table(lines) + MID(c["mid"]); continue
        if all(re.match(r"^(- |\d+\. )", l) for l in lines):
            body += P(*[("· " + l[2:]) if l.startswith("- ") else l for l in lines]); continue
        para = " ".join(l.strip() for l in lines) if len(lines) > 1 and not first else None
        ls = lines if para is None else [para]
        out = []
        for l in ls:
            for i, (ph, url) in enumerate(links):
                if ph in l:
                    l = l.replace(ph, f'<a href="{url}">{ph}</a>', 1); links[i] = (None, None)
            links = [x for x in links if x[0]]
            out.append(l)
        if first: out[0] = f"<b>{out[0]}</b>"; first = False
        body += P(*out)
    assert not links, f"{pid} 출처 낱말을 못 찾음 {links}"
    body += f'<p><b>👇 {c["rel"]["phrase"]}</b></p>' + CTA
    cover = f"wide/naver_z{pid[1:]}_a2.jpg"
    if not os.path.exists(os.path.join(HERE, "img", cover)):
        V.render(pid + "_new", {"d": "N", "el": c["el"], "kick": c["kick"], "hook": c["hook"], "sub": c["sub"], "items": c["items"]},
                 os.path.join(HERE, "img", cover), c["pal"])
    made.append(cover)
    for f in made:   # 사이트 사본(K-069)
        dst = os.path.join(SITE, "public", "naver", "img", f); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(HERE, "img", f), dst)
    return meta, body, cover, made

if __name__ == "__main__":
    kvp = json.load(open(os.path.join(SITE, "data", "keywords", "kw_volume.json"), encoding="utf-8"))
    flat = {}
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, (int, float)): flat.setdefault(k, v)
                else: walk(v)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(kvp)
    reg = json.load(open(MP.REG, encoding="utf-8"))
    import k151_check as K
    for pid, c in POSTS.items():
        assert pid not in reg or not reg[pid].get("done"), f"{pid} 이미 예약 끝난 글"
        meta, body, cover, made = build(pid, c)
        kw_vol = {k: flat[k] for k in c["kw"] if k in flat}
        reg[pid] = dict(dt=c["dt"], dt_tbd=None, title=c.get("title", meta["제목"]), tags=c["tags"], body=body, cover=cover, related=c["rel"],
                        thumbs=None, cid=None, clips=None, category="2027 운세", done=False, kw_vol=kw_vol,
                        k131=f"{pid} 12/01(㉞ v3 대표 승인본 옮김)", source=f"build_naver_114_115.py ← kcos-motion {c['src']}")
        json.dump(reg, open(MP.REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        v = reg[pid]
        MP.write_page(pid, D.datetime.fromisoformat(v["dt"]), v["title"], v["tags"], v["body"], None, v["cover"], v["related"], v["category"])
        print(pid, v["title"], "· 본문", len(re.sub(r"<[^>]+>|&nbsp;", "", body)), "자 · kw", kw_vol, "· 사진", made, "· K 검사", K.check(pid, v))
    MP.write_index()
