# 📰 News Category Detector

An AI-powered **News Category Detection System** that automatically identifies the category of a news article from a screenshot or image.

The system uses **Tesseract OCR** to extract text from the uploaded news image, followed by **TF-IDF feature extraction** and a machine-learning text classification model to predict the appropriate news category.

## 🚀 Features

* 📷 Upload a news article screenshot/image
* 🔍 Extract text automatically using Tesseract OCR
* 🧹 Image preprocessing for better OCR accuracy
* 📝 Convert extracted text into numerical features using TF-IDF
* 🤖 Predict the news category using a machine-learning classifier
* 🌐 Flask-based web application
* 📊 Model evaluation using accuracy, classification report and confusion matrix
* 🔄 Supports multiple news categories

## 🧠 System Architecture

```text
News Screenshot / Image
          ↓
    Image Preprocessing
          ↓
      Tesseract OCR
          ↓
     Extracted Text
          ↓
        TF-IDF
          ↓
 Machine Learning Classifier
          ↓
   Predicted Category
```

## 📂 Project Structure

```text
news_category_detector/
│
├── app.py
├── evaluate.py
├── README.md
├── .gitignore
│
├── dataset/
│   ├── news-article-categories.csv
│   └── clean_news.csv
│
├── model/
│   └── confusion_matrix.png
│
├── templates/
│   └── ...
│
├── static/
│   └── ...
│
└── uploads/
```

## 📊 Dataset

The project uses a news article dataset containing **6,877 original articles**.

After cleaning and preprocessing, approximately **6,849 articles** were retained.

The dataset contains **14 news categories**, including:

* ARTS & CULTURE
* BUSINESS
* POLITICS
* RELIGION
* SPORTS
* TECH
* WOMEN
* ENTERTAINMENT
* EDUCATION
* ENVIRONMENT
* COMEDY
* SCIENCE
* MEDIA
* CRIME

The cleaned dataset contains the following main columns:

```text
category
title
body
text
```

## 🛠️ Technologies Used

| Technology          | Purpose                     |
| ------------------- | --------------------------- |
| Python              | Core programming            |
| Flask               | Web application             |
| Tesseract OCR       | Text extraction from images |
| OpenCV / PIL        | Image preprocessing         |
| Scikit-learn        | Machine learning            |
| TF-IDF              | Text feature extraction     |
| Pandas              | Dataset processing          |
| NumPy               | Numerical operations        |
| Matplotlib          | Visualization               |
| HTML/CSS/JavaScript | Frontend                    |

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/news-category-detector.git
cd news-category-detector
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Tesseract OCR

Ubuntu/Linux Mint:

```bash
sudo apt update
sudo apt install tesseract-ocr
```

Check the installation:

```bash
tesseract --version
```

## ▶️ Run the Application

Activate the virtual environment:

```bash
source venv/bin/activate
```

Then start Flask:

```bash
python app.py
```

The application should be available at:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

## 🔬 Model Evaluation

The model was evaluated using:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix

The current evaluation achieved approximately 83.80% accuracy on the evaluation dataset.

A confusion matrix is generated during evaluation:

```text
model/confusion_matrix.png
```

## 🔍 OCR Pipeline

Before classification, the uploaded image goes through preprocessing to improve text extraction.

The preprocessing pipeline includes:

```text
Input Image
     ↓
EXIF Orientation Correction
     ↓
Image Scaling
     ↓
Grayscale Conversion
     ↓
Contrast Enhancement
     ↓
Sharpening
     ↓
Tesseract OCR
     ↓
Extracted News Text
```

Multiple Tesseract page segmentation modes are used to improve OCR performance for different news layouts.

## 📈 Machine Learning Pipeline

The extracted text is transformed using **TF-IDF (Term Frequency-Inverse Document Frequency)**.

The resulting feature representation is then passed to the trained classification model.

```text
OCR Text
   ↓
Text Cleaning
   ↓
TF-IDF Vectorization
   ↓
Classifier
   ↓
News Category
```

## 🎯 Example

An uploaded news screenshot containing an article about technology may produce:

```text
Extracted Text:
"Artificial intelligence is transforming modern software..."

Predicted Category:
TECH
```

Similarly, articles about sports, business, politics, education, science, etc. can be classified into their corresponding categories.

## 🔮 Future Improvements

* Improve OCR accuracy for low-quality screenshots
* Add more training data
* Improve classification accuracy
* Experiment with deep-learning NLP models
* Add multilingual news classification
* Add confidence scores for predictions
* Support PDF news articles
* Improve frontend UI/UX
* Deploy the application using a cloud platform
* Add real-time news article classification

## 👨‍💻 Author

1. Rounak Singha
2. Subroto Debnath


B.Tech Student | Machine Learning & Software Development Enthusiast

### Interests

* Machine Learning
* Artificial Intelligence
* Data Science
* Competitive Programming
* Software Development

## 📜 License

This project is intended for educational and research purposes.
