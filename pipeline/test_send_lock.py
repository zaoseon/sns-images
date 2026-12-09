"""R01C-2F 송신 안전잠금 시험 — 네트워크 0 · Metricool 0 · 파일 쓰기는 임시 폴더만.  python3 pipeline/test_send_lock.py"""
import hashlib, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import send_lock as SL  # noqa: E402


def _t(*blobs):
    return {"items": [{"name": f"{i:02d}.png", "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)} for i, b in enumerate(blobs, 1)]}


class T(unittest.TestCase):
    def test_same_bytes_pass(self):
        t = _t(b"A", b"B")
        self.assertEqual(SL.match_urls(t, {"u1": b"A", "u2": b"B"}), [])

    def test_changed_bytes_block(self):
        self.assertTrue(SL.match_urls(_t(b"A"), {"u1": b"A2"}))          # 공개 주소가 다른 그림(푸시 뒤 덮어씀 등)

    def test_missing_item_block(self):
        self.assertTrue(SL.match_urls(_t(b"A", b"B"), {"u1": b"A"}))     # 송신표 파일 하나가 주소로 확인 안 됨

    def test_unreachable_block(self):
        self.assertTrue(SL.match_urls(_t(b"A"), {"u1": None}))

    def test_empty_block(self):
        self.assertTrue(SL.match_urls(_t(b"A"), {}))
        self.assertTrue(SL.match_urls({"items": []}, {"u": b"A"}))

    def test_cli_url_bad_ticket_and_no_kcos_motion(self):
        self.assertEqual(SL.main(["url", os.path.join(tempfile.gettempdir(), "없는_송신표.json"), "http://x"]), 1)
        old = os.environ.get("KCOS_MOTION"); os.environ["KCOS_MOTION"] = tempfile.mkdtemp()
        try:
            real = SL.kcos_motion
            SL.kcos_motion = lambda: None                                 # kcos-motion 없으면 보내지 않음(닫힘)
            self.assertEqual(SL.main(["check", "x.json"]), 1)
        finally:
            SL.kcos_motion = real
            if old is None:
                os.environ.pop("KCOS_MOTION", None)
            else:
                os.environ["KCOS_MOTION"] = old

    def test_unknown_command(self):
        self.assertEqual(SL.main(["send"]), 2)

    # ── R01C-2F 본선 마무리 1차(2026-12-09): 예약 본문은 send_lock payload 만 · 우회는 audit 가 셈 ──
    def test_payload_media_includes_descendants(self):
        p = {"media": ["a"], "descendants": [{"media": ["b", "c"]}, {"text": "글만"}]}
        self.assertEqual(SL.payload_media(p), ["a", "b", "c"])

    def test_gate_text_only_or_bad_ticket_blocked(self):
        d = tempfile.mkdtemp()
        tp = os.path.join(d, "t.json")
        with open(tp, "w", encoding="utf-8") as f:
            json.dump(_t(b"A"), f)
        ok_check = lambda p: (True, [])
        self.assertTrue(SL.gate_payload(tp, {"text": "글만"}, km=d, fetcher=lambda u: b"A", checker=ok_check))   # 미디어 없음
        self.assertTrue(SL.gate_payload(tp, {"media": ["u"]}, km=d, fetcher=lambda u: b"A", checker=lambda p: (False, ["만료"])))
        self.assertTrue(SL.gate_payload(os.path.join(d, "없음.json"), {"media": ["u"]}, km=d, fetcher=lambda u: b"A", checker=ok_check))
        self.assertEqual(SL.gate_payload(tp, {"media": ["u"]}, km=d, fetcher=lambda u: b"A", checker=ok_check), [])

    def test_audit_counts_unledgered_reservations(self):
        sched = {"data": [{"id": "S1", "publicationDate": {"dateTime": "2026-12-10T08:00:00"}},
                          {"id": "X9", "publicationDate": {"dateTime": "2026-12-11T08:00:00"}, "text": "대장 없이"},
                          {"id": "OLD", "publicationDate": {"dateTime": "2026-12-01T08:00:00"}}]}
        self.assertEqual([m[0] for m in SL.audit(sched, {"S1"}, "2026-12-09")], ["X9"])
        self.assertEqual(SL.audit([], set(), "2026-12-09"), [])

    def test_builders_emit_draft_preview_only(self):
        import payloads
        P = {"text": "t", "media": ["u"], "draft": False, "autoPublish": True}
        (k, pv), = payloads.preview([("a", P)])
        self.assertTrue(pv["draft"]); self.assertFalse(pv["autoPublish"])
        here = os.path.dirname(os.path.abspath(__file__))
        self.assertIn("draft=True", open(os.path.join(here, "reel_payloads.py"), encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
