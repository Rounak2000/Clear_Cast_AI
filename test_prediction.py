import joblib

model = joblib.load("model/news_category_model.pkl")

texts = [
    """
    Accelerated AI adoption is revolutionizing India industries.
    Businesses across India are adopting artificial intelligence.
    Technology companies and industry leaders are investing in AI.
    Companies are using AI to improve productivity, efficiency,
    automation, digital transformation and business growth.
    """,

    """
    Maharashtra government political leaders BJP ministers
    opposition parties state assembly elections political decisions
    and government formation.
    """,

    """
    The university introduced new teaching and learning programs
    for higher education students and teachers.
    """
]

names = [
    "BUSINESS TEST",
    "POLITICS TEST",
    "EDUCATION TEST"
]

for name, text in zip(names, texts):

    prediction = model.predict([text])[0]

    print("--------------------------------------")
    print(name)
    print("Prediction:", prediction)
