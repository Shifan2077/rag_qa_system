import sqlite3

DB_NAME = "logs.db"

def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS query_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        answer_found INTEGER,
        latency REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def log_query(
    question,
    answer_found,
    latency
):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO query_logs
        (
            question,
            answer_found,
            latency
        )
        VALUES (?, ?, ?)
        """,
        (
            question,
            answer_found,
            latency
        )
    )

    conn.commit()
    conn.close()

def get_analytics():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM query_logs
        """
    )

    total_queries = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT AVG(latency)
        FROM query_logs
        """
    )

    avg_latency = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM query_logs
        WHERE answer_found = 0
        """
    )

    failed_queries = cursor.fetchone()[0]

    conn.close()

    return {
    "total_queries": total_queries,
    "avg_latency": round(avg_latency or 0, 3),
    "failed_queries": failed_queries,
    "top_questions": get_top_questions()
}

def get_top_questions(limit=5):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            question,
            COUNT(*) as count
        FROM query_logs
        GROUP BY question
        ORDER BY count DESC
        LIMIT ?
        """,
        (limit,)
    )

    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "question": row[0],
            "count": row[1]
        }
        for row in rows
    ]    