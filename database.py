import sqlite3

def init_db():
    conn = sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(entry_type, amount, description, date):
    conn = sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('INSERT INTO transactions (type, amount, description, date) VALUES (?, ?, ?, ?)',
              (entry_type, amount, description, date))
    conn.commit()
    conn.close()

def get_all_transactions():
    conn = sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('SELECT * FROM transactions ORDER BY date DESC')
    rows = c.fetchall()
    conn.close()
    return rows


def delete_transaction(txn_id: int) -> None:
    conn = sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('DELETE FROM transactions WHERE id = ?', (txn_id,))
    conn.commit()
    conn.close()