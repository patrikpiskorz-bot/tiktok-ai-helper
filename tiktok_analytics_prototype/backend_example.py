# backend_example.py
# Simple Flask backend to accept image uploads and return OCR + sample GPT prompt payload.
# Install requirements: pip install flask pillow pytesseract requests
# Run: python backend_example.py
from flask import Flask, request, jsonify
import os, uuid, json, subprocess

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def run_ocr(image_path):
    # call the ocr_extract.py script shipped with the package
    out = subprocess.check_output(['python', 'ocr_extract.py', image_path], universal_newlines=True)
    return json.loads(out)

@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return jsonify({'error': 'no image uploaded'}), 400
    f = request.files['image']
    fname = os.path.join(UPLOAD_FOLDER, str(uuid.uuid4()) + '_' + f.filename)
    f.save(fname)
    ocr_result = run_ocr(fname)
    # Prepare payload for GPT-5 (you will replace with your API call later)
    payload = {
        'source_image': f.filename,
        'ocr_text': ocr_result.get('text', ''),
        'parsed_metrics': ocr_result.get('parsed', {}),
        'prompt': 'Analyze these parsed metrics and return 1-page action plan for TikTok faceless account.'
    }
    return jsonify(payload)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
