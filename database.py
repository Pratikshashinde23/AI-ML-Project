import sqlite3
import os

DB_PATH = "amazon_sentiment.db"

def create_db():
    """Create SQLite database if it doesn't exist"""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                review TEXT,
                sentiment TEXT
            )
        """)
        conn.commit()
        conn.close()

def insert_review(review, sentiment):
    """Insert a review and its sentiment into DB"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO reviews (review, sentiment) VALUES (?, ?)", (review, sentiment))
    conn.commit()
    conn.close()

def fetch_reviews(n=5):
    """Fetch last n reviews from DB"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(f"SELECT * FROM reviews ORDER BY id DESC LIMIT {n}")
    rows = c.fetchall()
    conn.close()
    return rows