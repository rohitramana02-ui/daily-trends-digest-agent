import os
from datetime import datetime
import feedparser
from google import genai

MODEL_NAME = "gemini-3.5-flash-lite"

# 5 Tech RSS feeds (you can swap these for fashion, food, or fitness feeds)
RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Wired": "https://www.wired.com/feed/rss",
    "Hacker News": "https://hnrss.org/frontpage",
}


def fetch_latest_articles(feeds: dict, limit_per_feed: int = 2) -> list[dict]:
    """Read the latest headlines and links from each RSS feed."""
    articles = []
    for source_name, url in feeds.items():
        print(f"Fetching from {source_name}...")
        parsed = feedparser.parse(url)
        for entry in parsed.entries[:limit_per_feed]:
            title = getattr(entry, "title", "").strip()
            link = getattr(entry, "link", "").strip()
            if title and link:
                articles.append(
                    {
                        "source": source_name,
                        "title": title,
                        "link": link,
                    }
                )
    return articles


def generate_digest(articles: list[dict], industry: str = "Tech") -> str:
    """Use Gemini to turn raw RSS headlines into a 5-bullet brand digest."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Set GEMINI_API_KEY in your environment before running.")

    client = genai.Client(api_key=api_key)

    formatted_items = "\n".join(
        f"- [{a['source']}] {a['title']} ({a['link']})" for a in articles
    )

    today = datetime.now().strftime("%Y-%m-%d")
    prompt = f"""
You are a social media strategist for a {industry} brand.
Today's date is {today}.

Below are the latest headlines fetched from 5 RSS news feeds:
{formatted_items}

Create a daily digest with EXACTLY 5 bullet points picking the 5 most interesting stories.
For each bullet point, include:
1. A short 1-sentence summary of the trend/news.
2. The exact source link provided above.
3. One concrete social media post idea a {industry} brand could publish about it today.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response.text or ""


if __name__ == "__main__":
    print("=== Quest 2: Daily Trends Digest Agent ===\n")
    news_items = fetch_latest_articles(RSS_FEEDS, limit_per_feed=2)
    print(f"\nFetched {len(news_items)} articles from {len(RSS_FEEDS)} feeds.")

    digest = generate_digest(news_items, industry="Tech")

    print("\n--- Daily 5-Bullet Digest ---\n")
    print(digest)

    # Save a copy to daily_digest.md so it's easy to view or attach
    with open("daily_digest.md", "w", encoding="utf-8") as f:
        f.write(f"# Daily Tech Trends Digest ({datetime.now().strftime('%Y-%m-%d')})\n\n")
        f.write(digest)
    print("\nSaved digest to daily_digest.md")
