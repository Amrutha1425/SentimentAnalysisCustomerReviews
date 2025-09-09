# Sentiment Analysis for Customer Reviews

## Overview
This project performs sentiment analysis on customer reviews by scraping, classifying, and visualizing text data.

### Features
- Scrapes customer reviews using **httpx** and **Parsel**
- Classifies reviews into **Positive**, **Neutral**, or **Negative**
- Labels reviews as **Factual** or **Opinionated**
- Visualizes results using **Matplotlib** and **Seaborn**

### Project Structure
```
SentimentAnalysisCustomerReviews/
│── data/
│   └── sample_reviews.csv
│── src/
│   ├── scrape_reviews.py
│   ├── sentiment_analysis.py
│   └── visualize_results.py
│── requirements.txt
│── README.md
```

### Usage
1. Clone the repo or unzip the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run scraping script (replace URL with actual site):
   ```bash
   python src/scrape_reviews.py
   ```
4. Run sentiment analysis:
   ```bash
   python src/sentiment_analysis.py
   ```
5. Generate visualizations:
   ```bash
   python src/visualize_results.py
   ```

### Example Output
- `reviews_with_sentiment.csv`: Reviews with sentiment labels
- `sentiment_distribution.png`: Sentiment bar chart
- `category_distribution.png`: Category bar chart
