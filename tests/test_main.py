import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import main


class TestFormula(unittest.TestCase):
    def test_full_fits_gate(self):
        text = main.render("full")
        self.assertTrue(text.strip())
        self.assertLessEqual(len(text), 1000, "full formula over 1000 chars: %d" % len(text))

    def test_short_fits_gate(self):
        text = main.render("short")
        self.assertTrue(text.strip())
        self.assertLessEqual(len(text), 1000)
        self.assertLess(len(text), len(main.render("full")))

    def test_placeholders_present_by_default(self):
        text = main.render("full")
        for ph in ("[APP]", "[FEATURES]", "[STACK]"):
            self.assertIn(ph, text)

    def test_instantiation_replaces_placeholders(self):
        text = main.render("full", app="Todo API", features="CRUD + auth",
                           stack="Node 22 + Fastify")
        self.assertNotIn("[APP]", text)
        self.assertIn("Todo API", text)
        self.assertIn("CRUD + auth", text)
        self.assertIn("Node 22 + Fastify", text)
        self.assertLessEqual(len(text), 1000)

    def test_judge_criterion_2_constraints_named(self):
        text = main.render("full")
        for phrase in ("strict mode", "no any", "no as-casts",
                       "@ts-ignore", "@ts-expect-error", "eslint-disable",
                       "typed errors", "no empty catch", "no floating promises",
                       "tsc --noEmit", "eslint --max-warnings 0", "npm test",
                       "zero errors, zero warnings", "non-negotiable"):
            self.assertIn(phrase, text, "missing constraint phrase: %s" % phrase)

    def test_judge_criterion_3_verification_loop(self):
        text = main.render("full")
        for phrase in ("PROOF BEFORE 'DONE'", "rerun the gate",
                       "clean checkout", "paste the full passing output",
                       "list the tests run", "state anything unmet",
                       "Never claim shipped without that proof"):
            self.assertIn(phrase, text, "missing proof phrase: %s" % phrase)

    def test_judge_criterion_1_and_5(self):
        text = main.render("full")
        self.assertIn("senior TypeScript engineer", text)
        self.assertIn("in one pass", text)
        # every line earns its place: no filler adverbs, no marketing fluff
        for filler in ("revolutionary", "cutting-edge", "world-class",
                       "delightful", "seamless", "leverage", "synergy"):
            self.assertNotIn(filler, text.lower())

    def test_write_entry_enforces_gate(self):
        with self.assertRaises(SystemExit):
            main.write_entry("x" * 1001, Path("output/entry.txt"))

    def test_write_entry_roundtrip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            written = main.write_entry(main.render("full"), out)
            back = written.read_text(encoding="utf-8")
            self.assertEqual(back, main.render("full"))
            self.assertEqual(len(back), len(main.render("full")))


if __name__ == "__main__":
    unittest.main()
