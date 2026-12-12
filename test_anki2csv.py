import unittest
from anki2csv import convert_lines

class TestAnki2Csv(unittest.TestCase):
    def test_convert(self):
        rows = convert_lines(["OSI Layer 7 | Application", "invalid line", "TCP | Reliable"])
        self.assertEqual(rows, [("OSI Layer 7", "Application"), ("TCP", "Reliable")])

if __name__ == "__main__":
    unittest.main()
