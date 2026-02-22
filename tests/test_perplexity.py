import unittest
from services import perplexity
from server.orchestrator import run_query

class TestPerplexity(unittest.TestCase):

    def test_direct_search(self):
        """Test the Perplexity service directly."""
        query = "AI history"
        result = perplexity.search(query)
        self.assertIn("service", result)
        self.assertEqual(result["service"], "perplexity")
        self.assertEqual(result["query"], query)
        self.assertIn("result", result)

    def test_orchestrator_search(self):
        """Test Perplexity via orchestrator dispatch."""
        query = "machine learning basics"
        result = run_query("perplexity", query)
        self.assertIn("service", result)
        self.assertEqual(result["service"], "perplexity")
        self.assertEqual(result["query"], query)
        self.assertIn("result", result)

if __name__ == "__main__":
    unittest.main()