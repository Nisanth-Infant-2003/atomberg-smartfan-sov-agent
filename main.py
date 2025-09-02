from config import *
from google_scraper import fetch_google_results
from youtube_scraper import fetch_youtube_results
from sentiment_analyzer import analyze_sentiment
from sov_calculator import calculate_sov

def extract_mentions(texts, keywords):
    return sum(any(k in t.lower() for k in keywords) for t in texts)

def main():
    all_mentions, atomberg_mentions, competitor_mentions, sentiments = 0, 0, 0, []
    
    # Google
    for query in SEARCH_QUERIES:
        results = fetch_google_results(query, GOOGLE_API_KEY, GOOGLE_CSE_ID, N_RESULTS)
        all_mentions += len(results)
        atomberg_mentions += extract_mentions(results, ATOMBERG_KEYWORDS)
        competitor_mentions += extract_mentions(results, COMPETITOR_KEYWORDS)
        sentiments += [analyze_sentiment(r) for r in results if any(k in r.lower() for k in ATOMBERG_KEYWORDS)]
    
    # YouTube
    for query in SEARCH_QUERIES:
        yt_results = fetch_youtube_results(query, YOUTUBE_API_KEY, N_RESULTS)
        all_mentions += len(yt_results)
        atomberg_mentions += extract_mentions([v["title"] for v in yt_results], ATOMBERG_KEYWORDS)
        competitor_mentions += extract_mentions([v["title"] for v in yt_results], COMPETITOR_KEYWORDS)
        # For a full implementation, gather comments per video and analyze sentiment

    atomberg_share, competitor_share = calculate_sov(all_mentions, atomberg_mentions, competitor_mentions)
    avg_sentiment = sum(sentiments) / len(sentiments) if sentiments else 0

    print(f"Atomberg Share of Voice: {atomberg_share:.2f}")
    print(f"Competitor Share of Voice: {competitor_share:.2f}")
    print(f"Average Atomberg Sentiment: {avg_sentiment:.2f}")

if __name__ == "__main__":
    main()
import matplotlib.pyplot as plt

# Example values (replace these with your calculated ones)
atomberg_sov = 0.56
competitor_sov = 0.16
others = 1 - (atomberg_sov + competitor_sov)  # Remaining share

labels = ['Atomberg', 'Competitors', 'Others']
sizes = [atomberg_sov, competitor_sov, others]
colors = ['#4CAF50', '#FF5722', '#9E9E9E']

# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors)
plt.title("Share of Voice (SoV)")
plt.show()

# Bar Chart
plt.figure(figsize=(6,4))
plt.bar(labels, sizes, color=colors)
plt.ylabel("Share")
plt.title("Share of Voice (SoV)")
plt.show()
