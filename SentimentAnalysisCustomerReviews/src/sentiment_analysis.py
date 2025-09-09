import pandas as pd
from textblob import TextBlob

def analyze_sentiment(input_file="data/sample_reviews.csv", output_file="data/reviews_with_sentiment.csv"):
    df = pd.read_csv(input_file)
    
    sentiments = []
    categories = []
    
    for review in df["review"]:
        blob = TextBlob(str(review))
        polarity = blob.sentiment.polarity
        
        # classify sentiment
        if polarity > 0.1:
            sentiment = "Positive"
        elif polarity < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        # factual or opinionated
        if "I" in review or "we" in review or "my" in review:
            category = "Opinionated"
        else:
            category = "Factual"
        
        sentiments.append(sentiment)
        categories.append(category)
    
    df["Sentiment"] = sentiments
    df["Category"] = categories
    df.to_csv(output_file, index=False)
    print(f"Sentiment analysis completed. Saved to {output_file}")

if __name__ == "__main__":
    analyze_sentiment()
