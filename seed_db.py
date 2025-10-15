import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent
DB_PATH = ROOT / 'templates.db'
DATA_PATH = ROOT / 'data' / 'templates.json'

def seed():
    if not DATA_PATH.exists():
        raise SystemExit(f"Missing data file: {DATA_PATH}")
    conn = sqlite3.connect(str(DB_PATH))
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS templates (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            courseCode TEXT NOT NULL,
            professor TEXT NOT NULL,
            tags TEXT NOT NULL,
            link TEXT NOT NULL,
            delivery TEXT,
            policyRelated INTEGER DEFAULT 0,
            lastUpdated TEXT
        )
        """
    )
    cur.execute("DELETE FROM templates")
    items = json.loads(DATA_PATH.read_text())
    for t in items:
        cur.execute(
            """
            INSERT INTO templates
            (id, title, description, courseCode, professor, tags, link, delivery, policyRelated, lastUpdated)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                t.get('id'),
                t.get('title'),
                t.get('description'),
                t.get('courseCode'),
                t.get('professor'),
                ",".join(t.get('tags', [])),
                t.get('link'),
                t.get('delivery'),
                1 if t.get('policyRelated') else 0,
                t.get('lastUpdated'),
            ),
        )
    conn.commit()
    conn.close()
    print(f"Seeded {len(items)} templates into {DB_PATH}")

if __name__ == '__main__':
    seed()

