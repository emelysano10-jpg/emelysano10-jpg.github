import sqlite3
import random

DB_NAME = "participants.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Create tables if they don't exist
    c.execute('''CREATE TABLE IF NOT EXISTS participants
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, city TEXT)''')
    
    # Check if empty, if so seed some data
    c.execute('SELECT count(*) FROM participants')
    if c.fetchone()[0] == 0:
        seed_data(c)
        
    conn.commit()
    conn.close()

def seed_data(cursor):
    # Dummy data
    santo_domingo = [("Juan Perez", "Santo Domingo"), ("Maria Sanchez", "Santo Domingo"), ("Pedro Diaz", "Santo Domingo")]
    san_cristobal = [("Ana Polanco", "San Cristobal"), ("Luis Nova", "San Cristobal"), ("Carmen Brito", "San Cristobal")]
    
    cursor.executemany("INSERT INTO participants (name, city) VALUES (?, ?)", santo_domingo + san_cristobal)

def add_participant(name, city):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO participants (name, city) VALUES (?, ?)", (name, city))
    conn.commit()
    conn.close()

def get_winner(city):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT name FROM participants WHERE city = ?", (city,))
    participants = [row[0] for row in c.fetchall()]
    conn.close()
    
    if participants:
        return random.choice(participants)
    return None

if __name__ == "__main__":
    init_db()
    print("Database initialized and seeded.")
