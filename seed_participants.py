import sqlite3

participants = [
    "yohannaguzmanr", "ro.ssy8835", "violetacarmonareyes", "ilsamordan",
    "la_hija.de.maria", "ricky_lara_s", "licjhonsanchez", "yohanny_dlcruz"
]

DB_NAME = "participants.db"

def seed_new_participants():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Prepend '@' and format tuple for insertion
    # Using 'San Cristobal' as the city
    data_to_insert = [("@" + name.strip(), "San Cristobal") for name in participants]
    
    c.executemany("INSERT INTO participants (name, city) VALUES (?, ?)", data_to_insert)
    
    conn.commit()
    print(f"Successfully inserted {len(data_to_insert)} participants into San Cristobal.")
    conn.close()

if __name__ == "__main__":
    seed_new_participants()
