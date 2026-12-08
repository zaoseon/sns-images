#!/usr/bin/env python3
"""R01C-2F sns-images 송신 안전잠금 — HANDOFF 5단계(Metricool createScheduledPost) 앞뒤를 kcos-motion 송신 대장으로 묶는다.

근거: kcos-motion R01C-2E 결과문(KCOS_R01C_2E_RESULT_20261207.md '외부 저장소 후속 반영 위치·호출 계약', ⑧ 6번)
      — "sns-images HANDOFF 5단계를 publish_send begin/check/finish 로 감싸기".
판정·대장·서명은 전부 kcos-motion tools/publish_send.py 가 한다. 이 파일은 그 앞에 붙는 얇은 다리다(값·판정 없음).

이 저장소만의 빈칸: 인스타·스레드 예약은 staging 파일이 아니라 공개 주소(raw.githubusercontent.com/zaoseon/sns-images/...)를
Metricool 에 넘긴다. publish_send 는 staging 바이트만 보증하므로, 공개 주소가 내려주는 바이트가 송신표의 바이트와 같은지
여기서 잰다(url). 다르면 보내지 않는다.

순서(한 게시물마다, 정확히 한 번):
  1) python pipeline/send_lock.py begin  <bundle.json> --channel <채널> --account <계정>   → 송신표 경로 출력
  2) python pipeline/send_lock.py check  <송신표>                                         → 종료 0 일 때만 다음
  3) python pipeline/send_lock.py url    <송신표> <Metricool 에 넘길 주소> [...]          → 종료 0 일 때만 다음
  4) Metricool createScheduledPost (3에서 잰 주소만, 한 번)
  5) python pipeline/send_lock.py finish <송신표> --result sent --platform-id <예약 id>
                                                   | --result not_sent --reason <도구 응답>
                                                   | --result unknown  --reason <끊김·시간 초과>
kcos-motion 위치: 환경 변수 KCOS_MOTION > 이 저장소 옆 ../kcos-motion. 없으면 막음(보내지 않음).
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


def fetch(url, timeout=20):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read()
    except Exception:
        return None


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] not in ("begin", "check", "finish", "url"):
        print(__doc__); return 2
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
