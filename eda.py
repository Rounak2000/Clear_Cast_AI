import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. LOAD CLEAN DATASET
# ==========================================

df = pd.read_csv("dataset/clean_news.csv")

print("Dataset loaded successfully!")

print("\nDataset shape:")
print(df.shape)


# ==========================================
# 2. CATEGORY INFORMATION
# ==========================================

print("\n======================================")
print("CATEGORY INFORMATION")
print("======================================")

category_counts = df["category"].value_counts()

print(category_counts)

print("\nNumber of categories:")
print(df["category"].nunique())


# ==========================================
# 3. ARTICLE LENGTH
# ==========================================

df["text_length"] = df["text"].str.len()

print("\n======================================")
print("ARTICLE LENGTH")
print("======================================")

print("Minimum length:", df["text_length"].min())
print("Maximum length:", df["text_length"].max())
print("Average length:", round(df["text_length"].mean(), 2))
print("Median length:", df["text_length"].median())


# ==========================================
# 4. WORD COUNT
# ==========================================

df["word_count"] = df["text"].str.split().str.len()

print("\n======================================")
print("WORD COUNT")
print("======================================")

print("Minimum words:", df["word_count"].min())
print("Maximum words:", df["word_count"].max())
print("Average words:", round(df["word_count"].mean(), 2))
print("Median words:", df["word_count"].median())


# ==========================================
# 5. CATEGORY DISTRIBUTION GRAPH
# ==========================================

plt.figure(figsize=(12, 6))

category_counts.plot(kind="bar")

plt.title("News Article Category Distribution")
plt.xlabel("Category")
plt.ylabel("Number of Articles")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()


# ==========================================
# 6. ARTICLE WORD COUNT DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 6))

plt.hist(df["word_count"], bins=50)

plt.title("Distribution of Article Word Count")
plt.xlabel("Number of Words")
plt.ylabel("Number of Articles")

plt.tight_layout()

plt.show()