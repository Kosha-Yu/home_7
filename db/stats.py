from db.database import get_db
from db.queries import GET_HISTORY, GET_HARDEST_QUESTION, GET_TOP_USERS


def get_history(telegram_id: int):
    conn = get_db()
    try:
        rows = conn.execute(GET_HISTORY, (telegram_id,)).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_hardest_question():
    conn = get_db()
    try:
        row = conn.execute(GET_HARDEST_QUESTION).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_top_users():
    conn = get_db()
    try:
        rows = conn.execute(GET_TOP_USERS).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()