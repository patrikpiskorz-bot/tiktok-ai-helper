# ocr_extract.py
# Example OCR extractor using pytesseract to pull text from uploaded screenshots.
# Install requirements: pip install pytesseract pillow opencv-python
# Tesseract-OCR must be installed on the system (apt install tesseract-ocr on Ubuntu).
import pytesseract
from PIL import Image
import sys, json, re

def extract_text(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang='eng+sv')  # Swedish + English
    return text

def parse_simple_metrics(extracted_text):
    # Very simple regex-based parser — adapt to your screenshot layout.
    metrics = {}
    # examples: "Views: 12,345" or "Views 12.3K"
    def find_num(pattern):
        m = re.search(pattern, extracted_text, re.IGNORECASE)
        if not m: return None
        s = m.group(1).replace(',', '').replace('.', '').upper()
        # handle K/M
        if 'K' in s:
            return int(float(s.replace('K',''))*1000)
        if 'M' in s:
            return int(float(s.replace('M',''))*1000000)
        try:
            return int(s)
        except:
            try:
                return float(s)
            except:
                return None

    metrics['views'] = find_num(r'Views[:\s]*([0-9,.KMk]+)')
    metrics['likes'] = find_num(r'Likes[:\s]*([0-9,.KMk]+)')
    metrics['comments'] = find_num(r'Comments[:\s]*([0-9,.KMk]+)')
    metrics['shares'] = find_num(r'Shares[:\s]*([0-9,.KMk]+)')
    metrics['avg_watch_time_seconds'] = find_num(r'Avg watch time[:\s]*([0-9:.KMk]+)')
    return metrics

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python ocr_extract.py <image_path>')
        sys.exit(1)
    path = sys.argv[1]
    text = extract_text(path)
    parsed = parse_simple_metrics(text)
    print(json.dumps({'text': text, 'parsed': parsed}, indent=2))
