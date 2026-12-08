"""자오선 검정 정본 시험(K-392, 대표 2026-12-08) — 정본 = assets/palettes/color_combos.json '자오선_검정'.  python3 pipeline/test_black_canon.py"""
import json, os, re, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
DEAD_RGB = re.compile(r"\(\s*26\s*,\s*24\s*,\s*23\s*\)|(?i:1A1817)")


def canon():
    c = json.load(open(os.path.join(REPO, "assets", "palettes", "color_combos.json"), encoding="utf-8"))["자오선_검정"]
    return c["값"].upper(), [h.upper() for h in c["폐기"]]


class T(unittest.TestCase):
    def test_canon(self):
        v, dead = canon()
        self.assertEqual(v, "#111111")
        self.assertIn("#1A1817", dead)

    def test_carousel_reads_canon(self):
        import carousel as C
        v, _ = canon()
        self.assertEqual("#%02X%02X%02X" % C.BG, v)
        self.assertIn("_canon_black()", open(os.path.join(HERE, "carousel.py"), encoding="utf-8").read())

    def test_no_dead_black_hardcoded(self):
        files = subprocess.run(["git", "ls-files", "pipeline/*.py", "HANDOFF.md", "assets/palettes/*.json", "pipeline/brands/*.json"],
                               cwd=REPO, capture_output=True, text=True, encoding="utf-8").stdout.split()
        self.assertTrue(files)
        hits = []
        for rel in files:
            if rel.endswith("test_black_canon.py"):
                continue
            for i, ln in enumerate(open(os.path.join(REPO, rel), encoding="utf-8", errors="replace"), 1):
                if DEAD_RGB.search(ln) and "폐기" not in ln:
                    hits.append(f"{rel}:{i}")
        self.assertEqual(hits, [], "폐기된 차콜 #1A1817 을 손으로 적은 줄")


if __name__ == "__main__":
    unittest.main()
