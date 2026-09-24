from flask import Flask, request, jsonify, render_template
import joblib
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
import pytesseract
import os
import re


app = Flask(__name__)

model = joblib.load("model/news_category_model.pkl")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


# ============================================================
# CATEGORY KEYWORDS
# ============================================================

CATEGORY_KEYWORDS = {
    "WOMEN": {
    "women empowerment": 5,
    "women's rights": 5,
    "gender equality": 5,
    "violence against women": 5,
    "women safety": 5,
    "gender discrimination": 5,
    "women leadership": 4,
    "women entrepreneurs": 4,
    "maternal health": 4,
    "maternal mortality": 4,
    "women's health": 4,
    "sexual harassment": 4,
    "domestic violence": 4,
    "pregnancy": 3,
    "pregnant": 3,
    "maternity": 3,
    "breastfeeding": 3,
    "menstruation": 3,
    "women": 1,
    "woman": 1,
    "female": 1,
    "girl": 1,
    "girls": 1
},

    "BUSINESS": {
        "business": 5,
        "businesses": 5,
        "company": 4,
        "companies": 4,
        "corporate": 5,
        "industry": 4,
        "industries": 4,
        "enterprise": 4,
        "enterprises": 4,
        "ceo": 6,
        "chief executive": 6,
        "revenue": 6,
        "profit": 6,
        "profits": 6,
        "market": 3,
        "markets": 3,
        "investment": 5,
        "investments": 5,
        "investor": 5,
        "investors": 5,
        "finance": 5,
        "financial": 4,
        "bank": 4,
        "banks": 4,
        "economy": 4,
        "economic": 3,
        "customers": 3,
        "customer": 3,
        "cost": 3,
        "costs": 3,
        "adoption": 3,
        "adopt": 2,
        "startup": 5,
        "startups": 5,
        "acquire": 6,
        "acquisition": 6,
        "merger": 6,
        "investment": 5,
        "stock": 5,
        "stocks": 5,
        "shareholders": 5,
        "trade": 3,
        "sales": 4,
        "productivity": 3,
        "executive": 4
    },

    "POLITICS": {
        "politics": 7,
        "political": 6,
        "government": 7,
        "governments": 7,
        "minister": 7,
        "ministers": 7,
        "president": 6,
        "presidential": 5,
        "prime minister": 8,
        "parliament": 7,
        "assembly": 6,
        "election": 7,
        "elections": 7,
        "vote": 5,
        "voting": 5,
        "opposition": 6,
        "party": 5,
        "parties": 5,
        "bjp": 8,
        "congress": 6,
        "senate": 6,
        "politician": 7,
        "politicians": 7,
        "policy": 5,
        "policies": 5,
        "legislation": 6,
        "lawmakers": 6,
        "mla": 6,
        "mp": 5,
        "chief minister": 8,
        "cabinet": 6,
        "state assembly": 8
    },

    "EDUCATION": {
        "education": 8,
        "educational": 7,
        "school": 7,
        "schools": 7,
        "university": 8,
        "universities": 8,
        "college": 7,
        "colleges": 7,
        "student": 7,
        "students": 7,
        "teacher": 7,
        "teachers": 7,
        "teaching": 7,
        "learning": 7,
        "classroom": 7,
        "classes": 5,
        "academic": 6,
        "academics": 6,
        "campus": 5,
        "curriculum": 7,
        "scholarship": 7,
        "scholarships": 7,
        "degree": 6,
        "degrees": 6,
        "higher education": 10
    },

    "SPORTS": {
        "sports": 8,
        "sport": 7,
        "match": 6,
        "matches": 6,
        "player": 6,
        "players": 6,
        "team": 6,
        "teams": 6,
        "tournament": 7,
        "tournaments": 7,
        "championship": 7,
        "cricket": 9,
        "football": 9,
        "soccer": 9,
        "tennis": 9,
        "basketball": 9,
        "goal": 5,
        "goals": 5,
        "coach": 6,
        "coaches": 6,
        "league": 7,
        "athlete": 7,
        "athletes": 7
    },

    "SCIENCE": {
        "science": 8,
        "scientific": 7,
        "scientist": 7,
        "scientists": 7,
        "research": 6,
        "researchers": 6,
        "experiment": 6,
        "experiments": 6,
        "laboratory": 7,
        "physics": 8,
        "chemistry": 8,
        "biology": 8,
        "genetics": 8,
        "space": 6,
        "nasa": 8,
        "planet": 7,
        "planets": 7
    },

    "TECH": {
        "technology": 7,
        "technologies": 7,
        "tech": 6,
        "software": 7,
        "hardware": 7,
        "computer": 6,
        "computers": 6,
        "artificial intelligence": 7,
        "machine learning": 7,
        "algorithm": 7,
        "algorithms": 7,
        "internet": 6,
        "cyber": 7,
        "cybersecurity": 8,
        "smartphone": 6,
        "smartphones": 6,
        "app": 5,
        "apps": 5,
        "robot": 6,
        "robots": 6,
        "digital": 4
    },

    "ENVIRONMENT": {
        "environment": 8,
        "environmental": 8,
        "climate": 8,
        "climate change": 10,
        "global warming": 10,
        "carbon": 7,
        "pollution": 8,
        "forest": 7,
        "forests": 7,
        "wildlife": 8,
        "animal": 5,
        "animals": 5,
        "nature": 7,
        "natural": 5,
        "ecosystem": 8,
        "ecosystems": 8,
        "earthquake": 7,
        "flood": 7,
        "floods": 7,
        "landslide": 8,
        "landslides": 8,
        "drought": 8,
        "global warming": 10
    }
}


# ============================================================
# KEYWORD CLASSIFIER
# ============================================================

def keyword_scores(text):

    text = text.lower()

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():

        score = 0

        for keyword, weight in keywords.items():

            if " " in keyword:

                if keyword in text:
                    score += weight

            else:

                pattern = r"\b" + re.escape(keyword) + r"\b"

                matches = re.findall(pattern, text)

                score += len(matches) * weight

        scores[category] = score

    return scores


# ============================================================
# HYBRID PREDICTION
# ============================================================

def predict_category(text):

    ml_prediction = model.predict([text])[0]

    scores = keyword_scores(text)

    keyword_prediction = max(
        scores,
        key=scores.get
    )

    keyword_score = scores[keyword_prediction]

    print("\n======================================")
    print("CLASSIFICATION")
    print("======================================")

    print("ML prediction:", ml_prediction)
    print("Keyword prediction:", keyword_prediction)
    print("Keyword score:", keyword_score)

    print("\nKeyword scores:")

    for category, score in sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    ):

        if score > 0:
            print(
                f"{category}: {score}"
            )

    # --------------------------------------------------------
    # Strong category evidence overrides ML
    # --------------------------------------------------------

    if keyword_score >= 8:

        final_prediction = keyword_prediction

    else:

        final_prediction = ml_prediction

    print("\nFINAL PREDICTION:", final_prediction)

    return final_prediction


# ============================================================
# OCR CLEANING
# ============================================================

def clean_ocr_text(text):

    text = re.sub(
        r"[^\x20-\x7E\n]",
        " ",
        text
    )

    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    text = re.sub(
        r"\n\s*\n+",
        "\n\n",
        text
    )

    return text.strip()


# ============================================================
# OCR
# ============================================================

def extract_text(image):

    image = ImageOps.exif_transpose(image)

    width, height = image.size

    print("\n======================================")
    print("IMAGE PROCESSING")
    print("======================================")

    print(
        "Original image size:",
        image.size
    )

    # Upscale
    scale = 3

    image = image.resize(
        (
            width * scale,
            height * scale
        ),
        Image.Resampling.LANCZOS
    )

    print(
        "Upscaled image size:",
        image.size
    )

    # Convert to grayscale
    gray = image.convert("L")

    # Improve contrast
    gray = ImageEnhance.Contrast(
        gray
    ).enhance(2.5)

    # Sharpen
    gray = gray.filter(
        ImageFilter.SHARPEN
    )

    print("\nRunning OCR...")

    # Single OCR pass
    text = pytesseract.image_to_string(
        gray,
        config="--psm 3"
    )

    # Clean OCR text
    text = clean_ocr_text(text)

    print("\nOCR completed.")
    print("OCR length:", len(text))

    if len(text) < 30:
        print("Warning: Very little text was extracted.")

    return text.strip()


# ============================================================
# IMAGE PREDICTION
# ============================================================

@app.route("/predict-image", methods=["POST"])
def predict_image():

    if "image" not in request.files:

        return jsonify({
            "error": "No image uploaded"
        }), 400

    image_file = request.files["image"]

    if image_file.filename == "":

        return jsonify({
            "error": "No image selected"
        }), 400

    image_path = os.path.join(
        UPLOAD_FOLDER,
        image_file.filename
    )

    image_file.save(image_path)

    try:

        image = Image.open(image_path)

    except Exception:

        return jsonify({
            "error": "Could not open image"
        }), 400

    text = extract_text(image)

    print("\n======================================")
    print("OCR TEXT")
    print("======================================")

    print(text[:5000])

    if len(text) < 30:

        return jsonify({
            "error": "Not enough readable text found in image",
            "extracted_text": text
        }), 400

    prediction = predict_category(text)

    return jsonify({
        "category": prediction,
        "extracted_text": text
    })


# ============================================================
# START SERVER
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )