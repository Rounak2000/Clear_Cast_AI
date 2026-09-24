import pandas as pd

df = pd.read_csv("dataset/clean_news.csv")

for category in ["BUSINESS", "ENVIRONMENT", "POLITICS", "EDUCATION"]:

    print("\n" + "=" * 70)
    print(category)
    print("=" * 70)

    data = df[df["category"] == category]

    for i, title in enumerate(data["title"].head(15), 1):
        print(f"{i}. {title}")
