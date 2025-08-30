import sqlite3

def init_db():
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def get_notes():
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("SELECT id, text FROM notes")
    rows = c.fetchall()
    conn.close()
    return [{"id": row[0], "text": row[1]} for row in rows]

def insert_note(text):
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("INSERT INTO notes (text) VALUES (?)", (text,))
    conn.commit()
    note_id = c.lastrowid  # get the id of the inserted note
    conn.close()
    return {"id": note_id, "text": text}   # return new note directly

def delete_note(note_id):
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()
    conn.close()

def update_note(note_id, new_text):
    conn = sqlite3.connect("notes.db")
    c = conn.cursor()
    c.execute("UPDATE notes SET text=? WHERE id=?", (new_text, note_id))
    conn.commit()
    conn.close()
