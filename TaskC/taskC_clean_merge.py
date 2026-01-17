# taskC.py
# Task C: Clean and merge datasets for NLP

import pandas as pd
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    return re.sub(r'\s+', ' ', text).strip()

# Load Task A and Task B outputs
web_df = pd.read_csv("scraped_quotes.csv")
api_df = pd.read_csv("tweets.csv")

# Standardize column
web_df = web_df.rename(columns={"text": "Text"})
api_df = api_df.rename(columns={"text": "Text"})

# Add source label
web_df["Source"] = "Web"
api_df["Source"] = "API"

# Clean text
web_df["Clean_Text"] = web_df["Text"].apply(clean_text)
api_df["Clean_Text"] = api_df["Text"].apply(clean_text)

# Merge datasets
final_df = pd.concat(
    [web_df[["Clean_Text", "Source"]],
     api_df[["Clean_Text", "Source"]]],
    ignore_index=True
)

# Save final NLP dataset
final_df.to_csv("final_nlp_dataset.csv", index=False)

print("✅ Task C completed")
