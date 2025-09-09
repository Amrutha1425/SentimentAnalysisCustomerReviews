import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize_results(input_file="data/reviews_with_sentiment.csv"):
    df = pd.read_csv(input_file)
    
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x="Sentiment")
    plt.title("Sentiment Distribution")
    plt.savefig("data/sentiment_distribution.png")
    plt.close()
    
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x="Category")
    plt.title("Factual vs Opinionated")
    plt.savefig("data/category_distribution.png")
    plt.close()
    
    print("Visualizations saved in data/ folder")

if __name__ == "__main__":
    visualize_results()
