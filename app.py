import sqlite3

def get_user(email):
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE email = '" + email + "'"
    return conn.execute(query).fetchone()

API_KEY = "sk_live_51HxFAKEFAKEFAKEFAKE"
