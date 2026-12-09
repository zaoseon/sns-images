#!/usr/bin/env python3
"""R01C-2F sns-images 송신 안전잠금 — HANDOFF 5단계(Metricool createScheduledPost) 앞뒤를 kcos-motion 송신 대장으로 묶는다.

근거: kcos-motion R01C-2E 결과문(KCOS_R01C_2E_RESULT_20261207.md '외부 저장소 후속 반영 위치·호출 계약', ⑧ 6번)
      — "sns-images HANDOFF 5단계를 publish_send begin/check/finish 로 감싸기".
판정·대장·서명은 전부 kcos-motion tools/publish_send.py 가 한다. 이 파일은 그 앞에 붙는 얇은 다리다(값·판정 없음).

이 저장소만의 빈칸: 인스타·스레드 예약은 staging 파일이 아니라 공개 주소(raw.githubusercontent.com/zaoseon/sns-images/...)를
Metricool 에 넘긴다. publish_send 는 staging 바이트만 보증하므로, 공개 주소가 내려주는 바이트가 송신표의 바이트와 같은지
여기서 잰다(url). 다르면 보내지 않는다.

순서(한 게시물마다, 정확히 한 번) — 2026-12-09 본선 마무리 1차부터 조건 없이 필수(옛 순서 폐지, 우회 0):
  1) python pipeline/send_lock.py begin   <bundle.json> --channel <채널> --account <계정>   → 송신표 경로 출력
  2) python pipeline/send_lock.py payload <송신표> <미리보기 payload.json> --out <보낼 payload.json>
       → 송신표 check(종료 0) + payload 의 모든 미디어 공개 주소 바이트 = 송신표 바이트 일 때만 draft:false 본문을 씀.
         payloads.py·reel_payloads.py 는 draft:true 미리보기만 만든다(그대로 예약하면 발행되지 않음).
  3) (예전 check·url 은 payload 안에서 함께 함 — 따로 불러도 됨)
  4) Metricool createScheduledPost (2에서 쓴 본문 그대로, 한 번)
  5) python pipeline/send_lock.py finish <송신표> --result sent --platform-id <예약 id>
                                                   | --result not_sent --reason <도구 응답>
                                                   | --result unknown  --reason <끊김·시간 초과>
  6) python pipeline/send_lock.py audit <getScheduledPosts 결과.json> --since <YYYY-MM-DD> [--ledger <대장>]
       → Metricool 예약 중 송신 대장 sent(예약 id)에 없는 것 = 우회. 1건이라도 있으면 종료 1.
kcos-motion 위치: 환경 변수 KCOS_MOTION > 이 저장소 옆 ../kcos-motion. 없으면 막음(보내지 않음).
대장·HMAC 키·소유자 서명 키가 아직 등록되지 않았으면 begin 이 막힌다 — 그때는 보내지 않는다(옛 순서로 돌아가지 않음).
"""
import hashlib, json, os, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)


def kcos_motion():
    for p in (os.environ.get("KCOS_MOTION"), os.path.join(os.path.dirname(REPO), "kcos-motion")):
        if p and os.path.isfile(os.path.join(p, "tools", "publish_send.py")):
            return p
    return None


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def match_urls(ticket, fetched):
    """ticket: 송신표 dict · fetched: {url: bytes}. 돌려줌: 문제 목록(빈 목록 = 주소마다 송신표 바이트와 같고, 송신표 파일을 빠짐없이 덮음)."""
    items = ticket.get("items") or []
    if not items:
        return ["송신표에 파일(items)이 없어요 — 보내지 않음"]
    want = {it.get("sha256"): it.get("name") for it in items}
    bad, seen = [], set()
    if not fetched:
        bad.append("잴 주소가 없어요 — Metricool 에 넘길 주소를 모두 주세요")
    for url, data in fetched.items():
        if data is None:
            bad.append(f"주소를 못 받음: {url}"); continue
        s = sha_bytes(data)
        if s not in want:
            bad.append(f"주소 바이트가 송신표와 달라요(sha {s[:12]}): {url}")
        else:
            seen.add(s)
    miss = [want[s] for s in want if s not in seen]
    if miss and fetched:
        bad.append(f"송신표 파일 중 주소로 확인 안 된 것: {', '.join(map(str, miss))}")
    return bad


def payload_media(payload):
    """createScheduledPost 본문에서 Metricool 에 넘기는 미디어 주소 전부(본문 + 이어쓰기)."""
    urls = list(payload.get("media") or [])
    for d in payload.get("descendants") or []:
        urls += list(d.get("media") or [])
    return urls


def _check_ticket(ticket_path, km):
    r = subprocess.run([sys.executable, os.path.join(km, "tools", "publish_send.py"), "check", ticket_path],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout + r.stderr).strip().splitlines()[-3:]


def gate_payload(ticket_path, payload, km=None, fetcher=None, checker=None):
    """돌려줌 문제 목록(빈 목록 = 보내도 됨). 송신표 check(kcos-motion publish_send) + 미디어 주소 바이트 대조.
    checker: 시험용 — 같은 publish_send.check 를 하위 프로세스 대신 직접 부를 때(돌려줌 (통과, 이유 목록))."""
    km = km or kcos_motion()
    if not km:
        return ["kcos-motion 을 못 찾음(KCOS_MOTION 또는 ../kcos-motion) — 송신 대장 없이 보내지 않음"]
    try:
        t = json.load(open(ticket_path, encoding="utf-8"))
    except Exception as e:
        return [f"송신표를 못 읽어요: {e}"]
    ok, tail = checker(ticket_path) if checker else _check_ticket(ticket_path, km)
    tail = [str(x) for x in (tail or [])]
    bad = [] if ok else ["송신표 check 막음: " + " / ".join(tail)]
    urls = payload_media(payload)
    if not urls:
        bad.append("미디어 주소가 없는 본문 — 송신표 바이트로 덮을 수 없어 보내지 않음(글만 있는 예약도 그림 1장을 붙여 묶음으로)")
    f = fetcher or fetch
    bad += match_urls(t, {u: f(u) for u in urls}) if urls else []
    return bad


def sent_ids(ledger_path):
    """송신 대장에서 sent 로 끝난 예약 id 모음(kcos-motion publish_once.Ledger · HMAC 키 필요)."""
    km = kcos_motion()
    if not km:
        raise RuntimeError("kcos-motion 을 못 찾음")
    import importlib.util
    sp = importlib.util.spec_from_file_location("_kcos_publish_once", os.path.join(km, "tools", "publish_once.py"))
    PO = importlib.util.module_from_spec(sp); sp.loader.exec_module(PO)
    lp = PO.resolve_ledger_path(ledger_path) if ledger_path is None else ledger_path
    ids = set()
    for r in PO.Ledger(lp).read():
        if r.get("state") == "sent":
            pid = ((r.get("sender_return") or {}).get("platform_id"))
            if pid is not None:
                ids.add(str(pid))
    return ids


def audit(scheduled, ids, since):
    """scheduled: getScheduledPosts 결과(목록 또는 {"data": 목록}) · ids: 대장 sent 예약 id · since: 'YYYY-MM-DD'.
    돌려줌 대장에 없는 예약 [(id, 날짜, 앞 30자)]."""
    rows = scheduled.get("data", scheduled) if isinstance(scheduled, dict) else scheduled
    out = []
    for p in rows or []:
        d = ((p.get("publicationDate") or {}).get("dateTime") or "")[:10]
        if d and d < since:
            continue
        pid = p.get("id") or p.get("uuid")
        if str(pid) not in ids:
            out.append((pid, d, (p.get("text") or "")[:30]))
    return out


def fetch(url, timeout=20):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read()
    except Exception:
        return None


def main(argv=None):
    for st in (sys.stdout, sys.stderr):           # 윈도 cp949 콘솔에서 '—' 등으로 죽지 않게(판정은 그대로)
        try:
            st.reconfigure(errors="replace")
        except Exception:
            pass
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] not in ("begin", "check", "finish", "url", "payload", "audit"):
        print(__doc__); return 2
    if a[0] == "payload":
        if len(a) < 3:
            print("[막음] payload <송신표> <미리보기 payload.json> [--out <파일>]"); return 1
        try:
            pl = json.load(open(a[2], encoding="utf-8"))
        except Exception as e:
            print(f"[막음] payload 를 못 읽어요: {e}"); return 1
        bad = gate_payload(a[1], pl)
        for x in bad:
            print("[막음]", x)
        if bad:
            print(f"payload 막음 {len(bad)} — 보내지 않음"); return 1
        tk = json.load(open(a[1], encoding="utf-8"))
        pl = dict(pl, draft=False, autoPublish=True)
        out = a[a.index("--out") + 1] if "--out" in a else None
        txt = json.dumps(pl, ensure_ascii=False)
        if out:
            open(out, "w", encoding="utf-8").write(txt)
        else:
            print(txt)
        print(f"payload 통과 — 이 본문으로 createScheduledPost 한 번, 끝나면 finish {a[1]} (송신 키 {str(tk.get('key', ''))[:12]})", file=sys.stderr)
        return 0
    if a[0] == "audit":
        if len(a) < 2 or "--since" not in a:
            print("[막음] audit <getScheduledPosts 결과.json> --since YYYY-MM-DD [--ledger <대장>]"); return 1
        try:
            sch = json.load(open(a[1], encoding="utf-8"))
            ids = sent_ids(a[a.index("--ledger") + 1] if "--ledger" in a else None)
        except Exception as e:
            print(f"[막음] 대조 못 함: {type(e).__name__}: {e}"); return 1
        miss = audit(sch, ids, a[a.index("--since") + 1])
        for pid, d, tx in miss:
            print(f"[우회] 예약 {pid} {d} '{tx}' — 송신 대장 sent 기록 없음")
        print(f"우회 {len(miss)}건")
        return 1 if miss else 0
    if a[0] == "url":
        if len(a) < 3:
            print("[막음] url <송신표> <주소> [...]"); return 1
        try:
            t = json.load(open(a[1], encoding="utf-8"))
        except Exception as e:
            print(f"[막음] 송신표를 못 읽어요: {e}"); return 1
        bad = match_urls(t, {u: fetch(u) for u in a[2:]})
        for x in bad:
            print("[막음]", x)
        print("주소 대조 통과 — 이 주소만 한 번 예약" if not bad else f"주소 대조 막음 {len(bad)} — 보내지 않음")
        return 1 if bad else 0
    km = kcos_motion()
    if not km:
        print("[막음] kcos-motion 을 못 찾음(KCOS_MOTION 또는 ../kcos-motion) — 송신 대장 없이 보내지 않음"); return 1
    return subprocess.call([sys.executable, os.path.join(km, "tools", "publish_send.py")] + a)


if __name__ == "__main__":
    sys.exit(main())
