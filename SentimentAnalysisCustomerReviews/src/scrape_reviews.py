import httpx
from parsel import Selector
import csv

def scrape_reviews(url, output_file="data/sample_reviews.csv"):
    response = httpx.get(url)
    selector = Selector(response.text)
    
    # Example: scraping <div class="review-text"> elements (adjust as per site)
    reviews = selector.css("div.review-text::text").getall()
    
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["review"])
        for r in reviews:
            writer.writerow([r.strip()])

if __name__ == "__main__":
    # Example usage (replace with real URL)
    scrape_reviews("https://example.com/reviews")
