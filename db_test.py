import sqlite3

conn = sqlite3.connect("memo.db")


cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS memos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT
    )
""")

cursor.execute(
    "UPDATE memos SET content = ? WHERE id = ?",
    ("우유랑 빵 사기", 1)
)

cursor.execute(
    "DELETE FROM memos WHERE id = ?",
    (4,)
)
cursor.execute("SELECT * FROM memos")


rows = cursor.fetchall()

for row in rows:
    print(row)

conn.commit()
conn.close()

print("memos 표 만들기 완료!")