import sqlite3

class Storage:
    def __init__(self, path="papers.db"):
        self.path = path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.path)
        c = conn.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS summaries (
            id TEXT PRIMARY KEY,
            title TEXT,
            summary TEXT,
            link TEXT
        )
        """)
        conn.commit()
        conn.close()

    def save(self, record):
        conn = sqlite3.connect(self.path)
        c = conn.cursor()
        c.execute("""
        INSERT OR REPLACE INTO summaries (id, title, summary, link)
        VALUES (?, ?, ?, ?)
        """, (record["id"], record["title"], record["summary"], record["link"]))
        conn.commit()
        conn.close()

    def list(self, limit=20):
        conn = sqlite3.connect(self.path)
        c = conn.cursor()
        c.execute("SELECT id, title, summary, link FROM summaries ORDER BY rowid DESC LIMIT ?", (limit,))
        rows = c.fetchall()
        conn.close()
        return [
            {"id": r[0], "title": r[1], "summary": r[2], "link": r[3]}
            for r in rows
        ]
