import unittest
from core_engine import analyze_typing_session

class TestSpyKlavier(unittest.TestCase):
    def test_wpm(self):
        keys = [{"char": "a", "is_backspace": False}] * 250
        res = analyze_typing_session(keys, 60.0)
        self.assertEqual(res["wpm"], 50.0)
        self.assertEqual(res["accuracy"], 100.0)

if __name__ == "__main__":
    unittest.main()
