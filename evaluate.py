import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from sklearn.feature_extraction.text import TfidfVectorizer


# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/clean_news.csv")

X = df["text"]
y = df["category"]


# ==========================================
# 2. SAME TRAIN / TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# 3. LOAD SAVED MODEL
# ==========================================

model = joblib.load(
    "model/news_category_model.pkl"
)


# ==========================================
# 4. PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)


# ==========================================
# 5. CONFUSION MATRIX
# ==========================================

labels = sorted(y.unique())

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)


plt.figure(figsize=(12, 10))

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot(
    xticks_rotation=45
)

plt.title("News Category Classification - Confusion Matrix")

plt.tight_layout()

plt.savefig(
    "model/confusion_matrix.png",
    dpi=300
)

plt.show()


print("\nConfusion matrix saved!")

print(
    "model/confusion_matrix.png"
)