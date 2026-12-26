# Quest 2: Daily Trends Digest Agent

A Python agent that reads 5 live Tech RSS feeds and uses Gemini (`gemini-3.5-flash-lite`) to generate a daily 5-bullet industry digest with source links and brand social media post ideas.

## Sources Used
- TechCrunch (`https://techcrunch.com/feed/`)
- The Verge (`https://www.theverge.com/rss/index.xml`)
- Ars Technica (`https://feeds.arstechnica.com/arstechnica/index`)
- Wired (`https://www.wired.com/feed/rss`)
- Hacker News (`https://hnrss.org/frontpage`)

## How It Works
1. Fetches the latest articles (title + link) from all 5 RSS feeds using `feedparser`.
2. Sends the collected headlines and URLs to Gemini.
3. Outputs a 5-bullet digest containing a summary, exact source link, and a post idea for a tech brand.
4. Saves the result to `daily_digest.md`.

## Run Locally
```bash
pip install -r requirements.txt
# Windows PowerShell:
$env:GEMINI_API_KEY="your_api_key_here"
python main.py
