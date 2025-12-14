import unittest
from reddit_analytics_app import categorize_post

class TestCategorizer(unittest.TestCase):

    def test_categorize_post(self):
        post_title = "Check out this cool Python trick"
        category = categorize_post(post_title)
        self.assertEqual(category, "Technology")

if __name__ == "__main__":
    unittest.main()



#running test suit: python -m unittest discover tests
