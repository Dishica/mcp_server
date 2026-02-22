import unittest
from server.orchestrator import run_query

class TestOrchestrator(unittest.TestCase):

    def test_wayback(self):
        result = run_query("wayback", "example.com")
        self.assertIn("service", result)
        self.assertEqual(result["service"], "wayback")

    def test_perplexity(self):
        result = run_query("perplexity", "AI history")
        self.assertIn("service", result)
        self.assertEqual(result["service"], "perplexity")

    def test_omnisearch(self):
        result = run_query("omnisearch", "hackathon projects")
        self.assertIn("service", result)
        self.assertEqual(result["service"], "omnisearch")

    def test_pinterest(self):
        result = run_query("pinterest", "UI dashboard design")
        self.assertIn("service", result)
        self.assertEqual(result["service"], "pinterest")

    def test_invalid_service(self):
        result = run_query("unknown", "test")
        self.assertIn("error", result)

if __name__ == "__main__":
    unittest.main()