import feedparser

url = "https://news.google.com/rss"

feed = feedparser.parse(url)

print("Latest News:\n")

for entry in feed.entries[:10]:
    print("Title:", entry.title)
    print("Link:", entry.link)
    print()