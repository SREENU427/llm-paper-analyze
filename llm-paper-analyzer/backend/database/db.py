import sqlite3
import os

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    db_path = os.path.join(os.path.dirname(__file__), 'papers.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database and creates the papers table if it doesn't exist."""
    conn = get_db_connection()
    with open(os.path.join(os.path.dirname(__file__), 'schema.sql'), 'r') as f:
        conn.executescript(f.read())
    conn.close()
