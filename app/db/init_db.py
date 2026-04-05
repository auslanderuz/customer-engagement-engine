from pathlib import Path
from app.core.database import get_connection

def init_db():
    schema_path = Path("app/db/schema.sql")
    schema_sql = schema_path.read_text()

    conn = get_connection()
    try:
        conn.executescript(schema_sql)
        conn.commit()
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
