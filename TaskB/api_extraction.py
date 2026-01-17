# Step 1: Import necessary libraries
import requests
import json
import time
import pandas as pd
import os

# Step 2: API key (BEST PRACTICE: environment variable)
# export RAPIDAPI_KEY="your_key_here"  (Linux/Mac)
# setx RAPIDAPI_KEY "your_key_here"    (Windows)

RAPIDAPI_KEY = "5cedd5d037msh1bddf4690c2cc4ap1317a1jsn46023731d553"

headers = {
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "twitter-api45.p.rapidapi.com"
}

# Step 3: Function to fetch tweets from a user timeline
def fetch_tweets(username, max_pages=3):
    """
    Fetch tweets from a Twitter user timeline.
    Returns a list of tweet dictionaries.
    """
    all_tweets = []

    for page in range(1, max_pages + 1):
        print(f"Fetching page {page} for @{username}")

        url = "https://twitter-api45.p.rapidapi.com/timeline.php"
        params = {
            "screenname": username,
            "cursor": page
        }

        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            print(f"Failed on page {page}: {response.status_code}")
            break

        data = response.json()

        if "timeline" not in data:
            break

        for tweet in data["timeline"]:
            tweet_data = {
                "username": username,
                "tweet_id": tweet.get("tweet_id"),
                "text": tweet.get("text"),
                "created_at": tweet.get("created_at"),
                "likes": tweet.get("favorite_count"),
                "retweets": tweet.get("retweet_count"),
                "replies": tweet.get("reply_count")
            }
            all_tweets.append(tweet_data)

        time.sleep(1)  # polite delay

    return all_tweets

# Step 4: Collect tweets
USERNAME = "elonmusk"   # change to any public account
tweets_data = fetch_tweets(USERNAME, max_pages=5)

print(f"Total tweets collected: {len(tweets_data)}")

# Step 5: Save to JSON
with open("tweets.json", "w", encoding="utf-8") as f:
    json.dump(tweets_data, f, ensure_ascii=False, indent=4)

# Step 6: Save to CSV
df = pd.DataFrame(tweets_data)
df.to_csv("tweets.csv", index=False, encoding="utf-8")

print("Data saved to tweets.json and tweets.csv")
