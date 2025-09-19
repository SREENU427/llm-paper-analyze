from database.db import get_db_connection

def add_paper(filename, title, authors, abstract, summary, research_gaps):
    """Adds a new paper to the database."""
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO papers (filename, title, authors, abstract, summary, research_gaps) VALUES (?, ?, ?, ?, ?, ?)',
        (filename, title, authors, abstract, summary, research_gaps)
    )
    conn.commit()
    conn.close()

def get_all_papers():
    """Retrieves all papers from the database."""
    conn = get_db_connection()
    papers = conn.execute('SELECT * FROM papers').fetchall()
    conn.close()
    return [dict(paper) for paper in papers]

def search_papers_by_keyword(keyword):
    """Searches for papers by a keyword in the title, summary, or gaps."""
    conn = get_db_connection()
    papers = conn.execute(
        "SELECT * FROM papers WHERE title LIKE ? OR summary LIKE ? OR research_gaps LIKE ?",
        (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%')
    ).fetchall()
    conn.close()
    return [dict(paper) for paper in papers]
