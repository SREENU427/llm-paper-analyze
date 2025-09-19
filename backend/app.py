import os
import tempfile
import pdfplumber
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# NOTE: Replace with your actual LLM API integration.
# This is a placeholder for your LLM calls.
def llm_analyze(text):
    """
    Simulates LLM analysis. In a real application, you would
    call your LLM API here to generate a summary and research gaps.
    """
    mock_summary = "This paper presents a novel approach to analyzing academic papers using LLMs. It discusses methods for text extraction and content summarization. The key finding is that LLM-based analysis can significantly accelerate research."
    mock_gaps = [
        "Further research is needed to validate the model's accuracy on a wider range of academic disciplines.",
        "The current system lacks a real-time collaboration feature for multiple researchers.",
        "Future work could explore multilingual paper analysis and support for image and table data extraction."
    ]
    return mock_summary, mock_gaps

@app.route('/upload-paper', methods=['POST'])
def upload_paper():
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and file.filename.endswith('.pdf'):
        temp_path = ""
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
                file.save(temp_pdf.name)
                temp_path = temp_pdf.name
            
            # Use pdfplumber to extract text
            full_text = ""
            with pdfplumber.open(temp_path) as pdf:
                for page in pdf.pages:
                    full_text += page.extract_text() or ""
            
            # Perform LLM analysis on the extracted text
            summary, gaps = llm_analyze(full_text)
            
            return jsonify({
                "title": file.filename.split('.')[0],
                "summary": summary,
                "research_gaps": gaps
            }), 200

        except Exception as e:
            return jsonify({"error": f"An error occurred: {str(e)}"}), 500
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    return jsonify({"error": "Unsupported file format"}), 400

if __name__ == '__main__':
    app.run(debug=True)
