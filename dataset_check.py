import pandas as pd


# Load dataset
df = pd.read_csv("dataset/news-article-categories.csv")


print("====================================")
print("NEWS CATEGORY DATASET")
print("====================================")

print("\nDataset shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nCategories:")
print(df["category"].unique())

print("\nNumber of categories:")
print(df["category"].nunique())

print("\nCategory distribution:")
print(df["category"].value_counts())