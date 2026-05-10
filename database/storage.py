import sqlite3
import json
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "reports.db"


def _get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS reports (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol    TEXT NOT NULL,
            price     REAL NOT NULL,
            signal    TEXT NOT NULL,
            sentiment TEXT NOT NULL,
            score     REAL NOT NULL,
            summary   TEXT NOT NULL,
            message   TEXT NOT NULL,
            sent_at   TEXT NOT NULL
        )"""
    )
    conn.commit()
    return conn


def save_report(
    symbol: str,
    price: float,
    signal: str,
    sentiment_result: dict,
    message: str,
) -> None:
    conn = _get_conn()
    conn.execute(
        """INSERT INTO reports
           (symbol, price, signal, sentiment, score, summary, message, sent_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            symbol,
            price,
            signal,
            sentiment_result["overall"],
            sentiment_result["score"],
            sentiment_result["summary"],
            message,
            datetime.now(timezone.utc).isoformat(),
        ),
    )
    conn.commit()
    conn.close()


def get_recent_reports(limit: int = 10) -> list[dict]:
    conn = _get_conn()
    cursor = conn.execute(
        "SELECT * FROM reports ORDER BY sent_at DESC LIMIT ?", (limit,)
    )
    cols = [d[0] for d in cursor.description]
    rows = [dict(zip(cols, row)) for row in cursor.fetchall()]
    conn.close()
    return rows
