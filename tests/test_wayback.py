import unittest
from services import wayback
from server.orchestrator import run_query

class TestWayback(unittest.TestCase):

    def test_direct_search(self):
        """Test the Wayback service directly."""
        query = "example.com"
        result = wayback.search(query)
        self.assertIn("service", result)
        self.assertEqual(result["service"], "wayback")
        self.assertEqual(result["query"], query)
        # Either snapshots or an error message should be present
        self.assertTrue("result" in result or "error" in result)

    def test_orchestrator_search(self):
        """Test Wayback via orchestrator dispatch."""
        query = "openai.com"
        result = run_query("wayback", query)
        self.assertIn("service", result)
        self.assertEqual(result["service"], "wayback")
        self.assertEqual(result["query"], query)
        self.assertTrue("result" in result or "error" in result)

    def test_invalid_url(self):
        """Test Wayback with an invalid URL string."""
        query = "not_a_real_url"
        result = wayback.search(query)
        self.assertIn("service", result)
        self.assertEqual(result["service"], "wayback")
        self.assertEqual(result["query"], query)
        self.assertTrue("result" in result or "error" in result)

if __name__ == "__main__":
    unittest.main()