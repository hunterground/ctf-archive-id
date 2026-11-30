import sqlite3

conn = sqlite3.connect('notes.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, body TEXT)')
c.execute("DELETE FROM users")
c.execute("DELETE FROM notes")
c.execute("INSERT INTO users (username, password) VALUES ('admin','QuooFeequ9Sh')")
notes = [
    ('Ai Haibara','Humans live behind masks.'),
    ('Ran Mouri','When people make a mistake, it is nice to give them advice, but… if they don’t listen, just leave them alone. Otherwise you’ll do yourself a disservice by wasting your time and effort.'),
    ('Edogawa Conan','That guy is nothing but a thief who masks the truth... And I am the one who can’t wait to rip the mask off his face... I’m just a... Just a detective!'),
]
c.executemany('INSERT INTO notes (title, body) VALUES (?, ?)', notes)
conn.commit()
conn.close()
print("DB initialized")
