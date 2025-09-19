CREATE TABLE IF NOT EXISTS papers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT NOT NULL,
    title TEXT,
    authors TEXT,
    abstract TEXT,
    summary TEXT,
    research_gaps TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
