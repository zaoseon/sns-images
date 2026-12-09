import re, json, glob, sys
ACTION = "맞으면 ♥, 떠오르는 사람이 있으면 공유하거나 태그해 주세요."
FOLLOW = "매일 저녁, 나를 알아보는 테스트가 올라와요. 팔로우해 두면 다음 편을 놓치지 않아요."
PROFILE = "내 타고난 기질은 프로필 링크에서 생년월일만 넣으면 1초면 볼 수 있어요."  # K-405 — 마스터 capfix.PROFILE 과 같음('기운' ABS-02 자가 탈락 제거)
BRAND = ["사주 하나, 별자리 하나만 보면 한쪽 이야기만 듣게 돼요.", "자오선은 여섯 가지 운명학을 겹쳐서, 같은 답이 나오는 곳을 찾아요."]
# 면책 문구는 2026-10-16 대표 지시로 **뺀다**("면책문구는 빼"). 캡션 끝에 붙이지 않고, 들어 있으면 지운다.
# 다섯 가지로 떠돌던 문구다(이 내용은 재미로… / 재미로 즐기는 운세 콘텐츠입니다 / ※ 재미로… / 재미로 참고해 주세요 / 재미와 자기 이해를 위한 참고로…).
# 그림 안의 AI 고지("정월은 가상의 AI 캐릭터입니다")는 **그대로 둔다** — 그건 면책이 아니라 AI 표기다.
DISC_RE = re.compile(r"^\s*※?\s*(이 내용은 재미로|재미로 즐기는|재미로 참고|재미와 자기 이해를|재미로, 그리고)")
CTA_RE = re.compile(r"프로필 링크|팔로우|저장해|♥|하트|공유|태그|매일 저녁, 나를")
def sents(line):
    return [s for s in re.split(r"(?<=[.?!])\s+", line.strip()) if s]
def split_long(s, lim=60):
    if len(s) <= lim: return [s]
    if ", " in s:
        parts = s.split(", "); best=None
        for i in range(1, len(parts)):
            a = ", ".join(parts[:i]) + ","; b = ", ".join(parts[i:])
            d = abs(len(a) - len(b))
            if best is None or d < best[0]: best = (d, a, b)
        return split_long(best[1], lim) + split_long(best[2], lim)
    return [s]
def rebuild(text):
    raw = text.split("\n")
    tagline = ""
    while raw and not raw[-1].strip(): raw.pop()
    if raw and raw[-1].lstrip().startswith("#") and re.match(r"^(#\S+\s*)+$", raw[-1].strip()):
        tagline = raw.pop().strip()
    tags = tagline.split()
    profile = None; teaser = None; body = []
    for ln in raw:
        if not ln.strip(): body.append(""); continue
        if BRAND[0][:12] in ln or "자오선은 여섯 가지 운명학을 겹쳐서" in ln: continue
        if DISC_RE.match(ln): continue          # 면책 문구는 어느 꼴이든 지운다(10/16 대표)
        keep = []
        for s in sents(ln):
            m = re.search(r"내일 저녁: ([^.]+)\.", s)
            if m: teaser = m.group(1)
            if "프로필 링크" in s and profile is None and "무료 풀이에서는" not in s:
                profile = s if s.endswith((".", "요", "다")) else s
                continue
            if CTA_RE.search(s) and not ("번호" in s and "댓글" in s) and not s.startswith("※"):
                continue
            keep.append(s)
        if keep: body.append(keep)
    # flatten: each kept sentence group -> lines
    out = []
    for item in body:
        if item == "": out.append(""); continue
        for s in item:
            out.extend(split_long(s))
    # collapse blank runs, strip edges
    res = []
    for l in out:
        if l == "" and (not res or res[-1] == ""): continue
        res.append(l)
    while res and res[-1] == "": res.pop()
    # tags: exactly 5, #사주 #운세 first
    topic = [t for t in tags if t not in ("#사주", "#운세")]
    for pad in ("#자오선", "#별자리", "#성격"):
        if len(topic) < 3 and pad not in topic: topic.append(pad)
    final_tags = ["#사주", "#운세"] + topic[:3]
    blocks = ["\n".join(res)]
    act = [ACTION]
    if teaser: act.append("내일 저녁: " + teaser + ".")
    act.append(FOLLOW); act.append(profile or PROFILE)
    blocks.append("\n".join(act))
    blocks.append("\n".join(BRAND))
    blocks.append(" ".join(final_tags))
    return "\n\n".join(b for b in blocks if b.strip())
def check(t):
    pl = len(re.findall(r"프로필 링크", t)); bad=[]
    if pl != 1: bad.append(f"A{pl}")
    if "팔로우" not in t: bad.append("B")
    if not (("♥" in t or "하트" in t) and ("태그" in t or "공유" in t)): bad.append("C")
    if "사주 하나, 별자리 하나만 보면" not in t: bad.append("D")
    if DISC_RE.search(t) or re.search(r"재미로 즐기는|이 내용은 재미로", t): bad.append("E")   # 면책 문구가 남아 있으면 걸림(10/16 대표 "면책문구는 빼")
    tg = re.findall(r"(?:^|\s)(#[^\s#]+)", t.split("\n")[-1]);
    if len(tg) != 5 or "#사주" not in tg or "#운세" not in tg: bad.append("F")
    if sum(1 for l in t.split("\n") if "♥" in l) > 1: bad.append("H")
    body = [l for l in t.split("\n") if l.strip() and not l.startswith("#")]
    if any(l.rstrip().endswith((",", "을", "를", "은", "는", "과", "와")) for l in body): bad.append("J")      # 문장이 다음 줄로 이어짐(의미 단위 위반)
    if re.search(r"이라면 이야기예요|안쪽 생각|감각이 큰 사람|한 줄로는 '", t): bad.append("K")                   # 어색한 말(R26)
    if any(len(l) > 60 for l in body): bad.append("L")
    if any(len(l) > 70 for l in t.split("\n")): bad.append("G")
    bad += 앞부분(t)
    # O·P: 기계 흔적(대표 11/19 16:17, instagram-agent-skill /ig-human) — O 보이지 않는 글자·줄표가 남음(흔적지우기로 자동 정리) · P 대비 틀·미끼 말 같은 구조 흔적(사람이 고침)
    try:
        import copy_rules as _CR
        _h = _CR.흔적검사(t)
        if any(k == "지울 것" for k, _ in _h): bad.append("O")
        if any(k == "사람이 고칠 것" for k, _ in _h): bad.append("P")
    except ImportError:
        pass
    return bad


FEED_CUT = 125        # 피드에서 '... 더 보기' 앞에 보이는 글자 수(대표 10/16 레퍼런스 instagram-agent-skill)
_고정 = ("사주 하나, 별자리 하나만 보면", "자오선은 여섯 가지 운명학을 겹쳐서",
         "팔로우하고 더 많은", "팔로우해 두면",
         "맞으면 ♥", "맞다 싶으면 ♥", "프로필 링크")


def 앞부분(t):
    """피드에 보이는 앞 125자만 따로 검사한다.

    사람들은 캡션 전체를 안 본다 — '... 더 보기' 앞의 앞부분만 보고 누를지 만다.
    그 자리에 고정 문구(브랜드 두 줄·팔로우·프로필 링크)가 들어가면 훅 자리를 잡아먹는다.
    M: 앞 125자에 고정 문구가 있다
    N: 앞 125자 안에서 문장이 하나도 안 끝난다 — 보이는 자리가 토막이라 무슨 말인지 모른다

    N 은 '첫 줄이 길다'가 아니다. 줄이 길어도 125자 안에서 문장 하나가 끝나면 읽는 사람은
    온전한 한 마디를 본다. 반대로 짧은 줄이라도 125자까지 문장이 안 끝나면 토막만 보인다.
    """
    bad = []
    앞 = t[:FEED_CUT]
    if any(k in 앞 for k in _고정):
        bad.append("M")
    if not re.search(r"[.!?？！…]|[다요]\s*$|[다요][\s\n]", 앞):
        bad.append("N")
    return bad
