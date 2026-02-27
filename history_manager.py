import sqlite3

DB="users.db"

def save_analysis(email, result):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO resume_history(email,analysis) VALUES (?,?)",
              (email,result))
    conn.commit()
    conn.close()

def get_history(email):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT analysis FROM resume_history WHERE email=?",
              (email,))
    data=c.fetchall()
    conn.close()
    return data