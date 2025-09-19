from flask import Flask
from flask_cors import CORS
from database.db import init_db
from routes.papers import papers_bp
import os

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Create an uploads folder if it doesn't exist
    if not os.path.exists('uploads'):
        os.makedirs('uploads')

    # Initialize the database
    with app.app_context():
        init_db()

    # Register blueprints
    app.register_blueprint(papers_bp, url_prefix='/api/papers')

    @app.route("/")
    def index():
        return "Welcome to the LLM Paper Analyzer API!"

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
