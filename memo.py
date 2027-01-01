import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


def get_conn():
    conn = sqlite3.connect("memo.db")
    conn.row_factory = sqlite3.Row
    return conn


conn = get_conn()
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS memos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT
    )
""")
conn.commit()
conn.close()

class Memo(BaseModel):
    title: str
    content: str


@app.post("/memos")
def create_memo(memo: Memo):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO memos (title, content) VALUES (?, ?)",
        (memo.title, memo.content)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"id": new_id, "title": memo.title, "content": memo.content}

@app.get("/memos")
def get_memos():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM memos")
    rows = cursor.fetchall()
    conn.close()

    result = []
    for row in rows:
        result.append(dict(row))
    return result

@app.get("/memos/{memo_id}")
def get_memo(memo_id: int):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM memos WHERE id = ?", (memo_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="그런 메모는 없어요")
    return dict(row)

@app.delete("/memos/{memo_id}")
def delete_memo(memo_id: int):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM memos WHERE id = ?", (memo_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        raise HTTPException(status_code=404, detail="그런 메모는 없어요")
    return {"message":f"{memo_id}번 메모를 지웠어요"}

@app.put("/memos/{memo_id}")
def update_memo(memo_id: int, data: Memo):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE memos SET title = ?, content = ? WHERE id = ?",
        (data.title, data.content, memo_id)
    )
    conn.commit()
    changed = cursor.rowcount
    conn.close()

    if changed == 0:
        raise HTTPException(status_code=404, detail="그런 메모는 없어요")
    return {"id": memo_id, "title": data.title, "content": data.content}
