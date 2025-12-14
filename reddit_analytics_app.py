# reddit_analytics_app.py
import pandas as pd # type: ignore
from datetime import datetime
from pathlib import Path
from collections import Counter

# -------------------------
# REDDIT POST CLASS
# -------------------------
class RedditPost:
    def __init__(self, title, body, score, num_comments, created_utc):
        self.title = title
        self.body = body
        self.score = score
        self.num_comments = num_comments
        self.created_utc = created_utc

    def __repr__(self):
        return (f"RedditPost(title={self.title}, score={self.score}, "
                f"comments={self.num_comments}, created_utc={self.created_utc})")


# -------------------------
# CSV & UNIX TIMESTAMP FUNCTIONS
# -------------------------
def convert_csv_dates_to_unix(input_csv_path: str, date_column: str = "created_utc") -> pd.DataFrame:
    """
    Converts a CSV column with date strings to Unix timestamps and returns a DataFrame.
    """
    input_path = Path(input_csv_path)
    if not input_path.exists():
        raise FileNotFoundError(f"{input_csv_path} not found.")

    df = pd.read_csv(input_csv_path)

    if date_column not in df.columns:
        raise ValueError(f"Column '{date_column}' not found in CSV.")

    # Convert to Unix timestamp
    df[date_column] = df[date_column].apply(
        lambda x: int(datetime.strptime(str(x), "%Y-%m-%d").timestamp())
    )
    return df


def load_reddit_posts_from_csv(csv_path: str) -> list:
    """
    Loads RedditPost objects from a CSV file after converting dates to Unix timestamps.
    """
    df = convert_csv_dates_to_unix(csv_path)
    posts = [
        RedditPost(
            title=row["title"],
            body=row.get("body", ""),
            score=int(row.get("score", 0)),
            num_comments=int(row.get("num_comments", 0)),
            created_utc=int(row["created_utc"])
        )
        for _, row in df.iterrows()
    ]
    return posts


# -------------------------
# ANALYTICS FUNCTIONS
# -------------------------
def top_posts_by_score(posts: list, top_n: int = 5):
    """
    Returns the top N posts sorted by score.
    """
    return sorted(posts, key=lambda x: x.score, reverse=True)[:top_n]


def average_comments(posts: list):
    """
    Returns the average number of comments per post.
    """
    if not posts:
        return 0
    return sum(p.num_comments for p in posts) / len(posts)


def posts_per_month(posts: list):
    """
    Returns a dictionary with the number of posts per month.
    """
    months = [datetime.fromtimestamp(p.created_utc).strftime("%Y-%m") for p in posts]
    return dict(Counter(months))


# -------------------------
# DISPLAY FUNCTIONS
# -------------------------
def display_top_posts(posts: list, top_n: int = 5):
    print(f"Top {top_n} Posts by Score:")
    for post in top_posts_by_score(posts, top_n):
        print(f"- {post.title} (Score: {post.score}, Comments: {post.num_comments})")
    print()


def display_average_comments(posts: list):
    avg = average_comments(posts)
    print(f"Average Comments: {avg:.2f}\n")


def display_posts_per_month(posts: list):
    print("Posts per Month:")
    for month, count in posts_per_month(posts).items():
        print(f"{month}: {count}")
    print()


# -------------------------
# MAIN EXECUTION
# -------------------------
if __name__ == "__main__":
    csv_file = "sample_posts.csv"  # Make sure this CSV exists
    try:
        reddit_posts = load_reddit_posts_from_csv(csv_file)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        exit(1)
    
    print(f"Total posts loaded: {len(reddit_posts)}\n")

    # Display analytics
    display_top_posts(reddit_posts, top_n=5)
    display_average_comments(reddit_posts)
    display_posts_per_month(reddit_posts)
