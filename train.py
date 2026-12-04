import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv("dataset/clean_news.csv")

df["title"] = df["title"].fillna("").str.strip()
df["body"] = df["body"].fillna("").str.strip()
df["category"] = df["category"].str.strip()

print("Dataset loaded successfully!")
print("Total articles:", len(df))


# ============================================================
# CREATE MODEL TEXT
#
# Repeat the title so that headline words have more influence.
# ============================================================

df["model_text"] = (
    df["title"] + " "
    + df["title"] + " "
    + df["title"] + " "
    + df["body"]
)

X = df["model_text"]
y = df["category"]


# ============================================================
# TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining articles:", len(X_train))
print("Testing articles:", len(X_test))


# ============================================================
# FEATURES
# ============================================================

features = FeatureUnion([

    # --------------------------------------------------------
    # WORD FEATURES
    # --------------------------------------------------------

    (
        "word_tfidf",

        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.98,
            max_features=200000,
            sublinear_tf=True
        )
    ),

    # --------------------------------------------------------
    # CHARACTER FEATURES
    # --------------------------------------------------------

    (
        "char_tfidf",

        TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            min_df=2,
            max_features=200000,
            sublinear_tf=True
        )
    )
])


# ============================================================
# MODEL
# ============================================================

model = Pipeline([

    ("features", features),

    (
        "classifier",

        LinearSVC(
            C=2.0,
            class_weight="balanced"
        )
    )
])


# ============================================================
# TRAIN
# ============================================================

print("\n======================================")
print("TRAINING TITLE-WEIGHTED MODEL")
print("======================================")

model.fit(X_train, y_train)


# ============================================================
# EVALUATION
# ============================================================

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\n======================================")
print("MODEL ACCURACY")
print("======================================")

print(
    f"Accuracy: {accuracy * 100:.2f}%"
)


print("\n======================================")
print("CLASSIFICATION REPORT")
print("======================================")

print(
    classification_report(
        y_test,
        predictions
    )
)


# ============================================================
# SAVE
# ============================================================

joblib.dump(
    model,
    "model/news_category_model.pkl"
)

print("\n======================================")
print("MODEL SAVED")
print("======================================")

print("model/news_category_model.pkl")
