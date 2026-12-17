import unittest

from fetcher.report import report


class ReportTest(unittest.TestCase):
    def test_lists_jobs(self):
        text = report([{"title": "Analyst", "company": "Acme"}])
        self.assertEqual(text, "1 new jobs\n- Analyst at Acme")

    def test_no_jobs(self):
        self.assertEqual(report([]), "0 new jobs")


if __name__ == "__main__":
    unittest.main()
