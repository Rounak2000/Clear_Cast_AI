from PIL import Image, ImageEnhance, ImageFilter
import pytesseract

image_path = "uploads/test_news.jpg"

# --------------------------------------
# 1. Load image
# --------------------------------------

image = Image.open(image_path)

print("Original image size:", image.size)

# --------------------------------------
# 2. Rotate newspaper
# --------------------------------------

image = image.rotate(90, expand=True)

# --------------------------------------
# 3. Convert to grayscale
# --------------------------------------

gray = image.convert("L")

# --------------------------------------
# 4. Improve contrast
# --------------------------------------

contrast = ImageEnhance.Contrast(gray)
gray = contrast.enhance(2)

# --------------------------------------
# 5. Sharpen image
# --------------------------------------

gray = gray.filter(ImageFilter.SHARPEN)

# --------------------------------------
# 6. OCR
# --------------------------------------

text = pytesseract.image_to_string(
    gray,
    config="--psm 6"
)

# --------------------------------------
# 7. Display extracted text
# --------------------------------------

print("\n======================================")
print("IMPROVED OCR EXTRACTED TEXT")
print("======================================")

print(text)

print("======================================")
print("OCR COMPLETE")
print("======================================")