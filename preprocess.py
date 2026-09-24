import pandas as pd


# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/news-article-categories.csv")

print("Dataset loaded successfully!")
print("Original shape:", df.shape)


# ==========================================
# 2. REMOVE DUPLICATES
# ==========================================

print("\nDuplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# ==========================================
# 3. HANDLE MISSING VALUES
# ==========================================

print("\nMissing values before cleaning:")
print(df.isnull().sum())

df["title"] = df["title"].fillna("")
df["body"] = df["body"].fillna("")


# ==========================================
# 4. REMOVE EXTRA SPACES
# ==========================================

df["title"] = df["title"].str.strip()
df["body"] = df["body"].str.strip()
df["category"] = df["category"].str.strip()


# ==========================================
# 5. COMBINE TITLE + BODY
# ==========================================

df["text"] = df["title"] + " " + df["body"]


# ==========================================
# 6. REMOVE EMPTY ARTICLES
# ==========================================

df = df[df["text"].str.strip() != ""]


# ==========================================
# 7. SHOW FINAL INFORMATION
# ==========================================

print("\n======================================")
print("FINAL DATASET")
print("======================================")

print("Final shape:", df.shape)

print("\nMissing values:")
print(df[["category", "title", "body", "text"]].isnull().sum())

print("\nCategories:")
print(df["category"].unique())

print("\nNumber of categories:")
print(df["category"].nunique())

print("\nCategory distribution:")
print(df["category"].value_counts())


# ==========================================
# 8. SAVE CLEAN DATASET
# ==========================================

df.to_csv(
    "dataset/clean_news.csv",
    index=False
)

print("\n======================================")
print("CLEAN DATASET SAVED")
print("======================================")

print("dataset/clean_news.csv")