# Daily Trends Digest Agent (Gemini)

A Python script that reads 5 live Tech RSS feeds and uses Google Gemini (`gemini-3.5-flash-lite`) to turn the latest headlines into a daily 5-bullet digest with source links and social media post ideas for a brand.

I built this to practice combining real-world data fetching (`feedparser`) with an LLM pipeline that outputs structured, ready-to-use content saved to a file.

## How the digest pipeline works

1. **Fetch feeds.** The script loops through 5 RSS URLs (TechCrunch, The Verge, Ars Technica, Wired, and Hacker News) using `feedparser` and grabs the latest headlines and links.
2. **Format the input.** It collects the titles, source names, and exact URLs into one clean list.
3. **Prompt Gemini.** The script sends that list to Gemini along with today's date and instructions to pick the 5 most interesting stories.
4. **Generate the digest.** Gemini writes exactly 5 bullet points—each with a 1-sentence summary, the exact source link, and a concrete social media post idea a tech brand could publish.
5. **Save the output.** The script prints the digest in the terminal and saves a copy to `daily_digest.md`.

## Sources Used

* TechCrunch (`https://techcrunch.com/feed/`)
* The Verge (`https://www.theverge.com/rss/index.xml`)
* Ars Technica (`https://feeds.arstechnica.com/arstechnica/index`)
* Wired (`https://www.wired.com/feed/rss`)
* Hacker News (`https://hnrss.org/frontpage`)

## Setup

1. Get a free API key at https://aistudio.google.com/apikey (no credit card needed).
2. Run:

```bash
git clone [https://github.com/rohitramana02-ui/daily-trends-digest-agent](https://github.com/rohitramana02-ui/daily-trends-digest-agent)
cd daily-trends-digest-agent
pip install -r requirements.txt

# Windows PowerShell:
$env:GEMINI_API_KEY="your-key-here"
```

## Run

```bash
python main.py
```

Example output (wording will differ):

```text
=== Quest 2: Daily Trends Digest Agent ===

Fetching from TechCrunch...
Fetching from The Verge...
Fetching from Ars Technica...
Fetching from Wired...
Fetching from Hacker News...

Fetched 10 articles from 5 feeds.

--- Daily 5-Bullet Digest ---

* *Summary:* Ars Technica reminds readers that just like household smoke alarms, holiday-acquired tech needs proper maintenance to avoid unexpected expiration or failure.
* *Link:* [https://arstechnica.com/gadgets/2026/12/my-smoke-alarm-expired-like-a-carton-of-milk-your-holiday-gadgets-dont-have-to/](https://arstechnica.com/gadgets/2026/12/my-smoke-alarm-expired-like-a-carton-of-milk-your-holiday-gadgets-dont-have-to/)
* *Social Post Idea:* "Got some cool new gadgets this week? Don't let them go stale! Check out our quick checklist on how to properly maintain, update, and protect your tech investments."

Saved digest to daily_digest.md
```

## Files

* `main.py` : fetches the 5 RSS feeds, calls Gemini, and saves the digest
* `requirements.txt` : Python dependencies (`google-genai`, `feedparser`)
* `daily_digest.md` : the saved Markdown output from the latest run

## What I learned

* Pairing live RSS feeds with an LLM keeps outputs grounded in real, current links instead of guesses.
* Giving the model a strict output structure (summary + exact link + post idea) makes the result immediately usable.
* When the steps and sources are already fixed, a simple step-by-step script is faster and more reliable than an autonomous agent.

