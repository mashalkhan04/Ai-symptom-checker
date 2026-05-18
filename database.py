import sqlite3
from datetime import datetime

DB_PATH = "sehatbot.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS checks (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            age       INTEGER,
            gender    TEXT,
            duration  TEXT,
            language  TEXT,
            symptoms  TEXT,
            existing  TEXT,
            level     TEXT,
            result    TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_check(age, gender, duration, language, symptoms, existing, level, result):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO checks
        (timestamp, age, gender, duration, language, symptoms, existing, level, result)
        VALUES (?,?,?,?,?,?,?,?,?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        age, gender, duration, language,
        symptoms, existing, level, result
    ))
    conn.commit()
    conn.close()

def get_all_checks():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM checks ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def get_stats():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM checks")
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM checks WHERE level='emergency'")
    emergency = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM checks WHERE level='serious'")
    serious = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM checks WHERE level='minor'")
    minor = c.fetchone()[0]
    conn.close()
    return {"total": total, "emergency": emergency, "serious": serious, "minor": minor}
