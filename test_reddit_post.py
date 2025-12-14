import unittest
from reddit_analytics_app import RedditPost

class TestRedditPost(unittest.TestCase):

    def setUp(self):
        # Sample post
        self.post = RedditPost("Test Title", "Test Body", 10, 5, 1700000000)

    def test_engagement_score(self):
        self.assertEqual(self.post.engagement_score(), 15)

    def test_unix_to_readable_date(self):
        readable_date = self.post.get_readable_date()
        self.assertIn("2024", readable_date)  # Adjust expected year

if __name__ == "__main__":
    unittest.main()
