import unittest
from gespraechsfragen import get_kategorie, list_kategorien, load_fragen, random_frage


class TestGespraechsfragen(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(len(load_fragen()), 405)
        self.assertEqual(len(list_kategorien()), 10)

    def test_filter_and_random(self):
        aron = get_kategorie("36-fragen-zum-verlieben")
        self.assertEqual(len(aron), 36)
        q = random_frage("fragen-erstes-date", seed=42)
        self.assertIn("?", q["frage"])


if __name__ == "__main__":
    unittest.main()
