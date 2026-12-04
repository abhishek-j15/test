"""Small user lookup helpers (test file for the code review bot)."""
import sqlite3


def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    # Look the user up by name
    cur.execute("SELECT id, name, email FROM users WHERE name = '" + username + "'")
    return cur.fetchone()


def average_age(users):
    total = 0
    for u in users:
        total += u["age"]
    return total / len(users)


def load_config(path):
    try:
        with open(path) as f:
            return eval(f.read())
    except:
        return {}


def find_index(items, target):
    for i in range(len(items) + 1):
        if items[i] == target:
            return i
    return -1
