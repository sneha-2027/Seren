import sqlite3

DB_PATH = "data/user.db"

def get_user_profile(user_id):
    """
    Safe user profile fetch.
    Returns None if table or data does not exist.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("""
            SELECT avg_risk, preferred_cluster
            FROM user_actions
            WHERE user_id = ?
        """, (user_id,))

        row = cur.fetchone()
        conn.close()

        if not row:
            return None

        return {
            "avg_risk_tolerance": row[0],
            "preferred_cluster": row[1]
        }

    except sqlite3.OperationalError:
        # TABLE DOES NOT EXIST → SAFE FALLBACK
        return None
