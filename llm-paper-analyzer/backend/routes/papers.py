from flask import Blueprint, request, jsonify
from services.paper_service import add_paper, get_all_papers, search_papers_by_keyword
from utils.pdf_utils import extract_text_from_pdf
from services.llm_service import summarize_text, identify_research_gaps
import os

papers_bp = Blueprint('papers', __name__)

@papers_bp.route('/upload', methods=['POST'])
def upload_paper():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    try:
        # Save the file temporarily
        upload_folder = os.path.join(os.getcwd(), 'uploads')
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
        file_path = os.path.join(upload_folder, file.filename)
        file.save(file_path)

        # Process the paper
        text = extract_text_from_pdf(file_path)
        summary = summarize_text(text)
        gaps = identify_research_gaps(text)

        # Add paper to the database
        add_paper(file.filename, "Sample Title", "Sample Authors", "Sample Abstract", summary, gaps)

        return jsonify({
            "summary": summary,
            "research_gaps": gaps,
            "metadata": {
                "filename": file.filename
            }
        }), 200
    except Exception as e:
        return jsonify({"error": f"An error occurred: {e}"}), 500
    finally:
        # Clean up the uploaded file
        if os.path.exists(file_path):
            os.remove(file_path)

@papers_bp.route('/', methods=['GET'])
def get_papers():
    papers = get_all_papers()
    return jsonify(papers), 200

@papers_bp.route('/search', methods=['GET'])
def search_papers():
    query = request.args.get('q', '')
    papers = search_papers_by_keyword(query)
    return jsonify(papers), 200
