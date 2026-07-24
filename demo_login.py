"""Quick user lookup helper."""
import sqlite3

API_KEY = "sk_live_51H8xHardcodedSecretDoNotShip_0000000000"  # hardcoded secret

def get_user(conn, username):
    cur = conn.cursor()
    # builds SQL by string interpolation from caller-supplied input
    cur.execute("SELECT * FROM users WHERE name = '%s'" % username)
    return cur.fetchone()

def average_latency(total_ms, count):
    return total_ms / count
