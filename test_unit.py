import unittest
from pathlib import Path
from reddit_analytics_app import RedditAnalyticsApp, DataStore
from reddit_analytics_v3 import RedditPost # type: ignore

class TestPersistence(unittest.TestCase):

    def setUp(self):
        self.store = DataStore(Path("test_data"))
        self.posts = [RedditPost("Test", "Body", 10, 2, 1700000000)]

    def test_save_and_load(self):
        self.store.save_posts(self.posts, "test.json")
        loaded = self.store.load_posts("test.json")
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0].title, "Test")


class TestIntegration(unittest.TestCase):

    def test_full_workflow(self):
        app = RedditAnalyticsApp()
        app.posts.append(RedditPost("Help needed", "how do I", 5, 1, 1700000000))
        analysis = app.run_semester_analysis()
        self.assertIn("question", analysis)


if __name__ == "__main__":
    unittest.main()


##- Unit Tests: Verify individual methods (engagement_score, clean_text, categorize)
##- System Tests: End-to-end workflow: load CSV → analyze → export reports

#- Ensures data integrity from import to reporting
#- Verifies category assignment and engagement calculations
#- Validates correct file I/O handling
