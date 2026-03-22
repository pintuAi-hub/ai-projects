import feedparser
from datetime import datetime

def get_latest_ai_news(limit=10):
    """
    Fetches the latest AI news using Google News RSS.
    Returns a list of dictionaries with title, link, and published date.
    """
    print(f"[{datetime.now()}] Fetching the latest AI news from Google News...")
    # 'ceid=US:en' targets US English news, 'q' is our search query
    url = 'https://news.google.com/rss/search?q=Artificial+Intelligence&hl=en-US&gl=US&ceid=US:en'
    
    feed = feedparser.parse(url)
    
    if feed.bozo:
        print("Warning: Issue parsing the RSS Feed which may mean network or format issues.")
        
    articles = []
    for entry in feed.entries[:limit]:
        articles.append({
            'title': entry.get('title', 'No Title'),
            'link': entry.get('link', '#'),
            'published': entry.get('published', 'Unknown Date')
        })
        
    print(f"[{datetime.now()}] Successfully retrieved {len(articles)} articles.")
    return articles
