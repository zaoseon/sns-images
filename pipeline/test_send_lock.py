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


if __name__ == "__main__":
    unittest.main()
