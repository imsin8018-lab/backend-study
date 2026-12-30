from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

memos = []
next_id = 1

class Memo(BaseModel):
    title: str
    content: str


@app.post("/memos")
def create_memo(memo: Memo):
    global next_id
    new_memo = {"id": next_id, "title": memo.title, "content": memo.content}
    memos.append(new_memo)
    next_id += 1
    return new_memo

@app.get("/memos")
def get_memos():
    return memos

@app.get("/memos/{memo_id}")
def get_memo(memo_id: int):
    for memo in memos:
        if memo["id"] == memo_id:
            return memo
    raise HTTPException(status_code=404, detail="그런 메모는 없어요")


@app.delete("/memos/{memo_id}")
def delete_memo(memo_id: int):
    for memo in memos:
        if memo["id"] == memo_id:
            memos.remove(memo)
            return {"message":f"{memo_id}번 메모를 지웠어요"}
    raise HTTPException(status_code=404, detail="그런 메모는 없어요")


@app.put("/memos/{memo_id}")
def update_memo(memo_id: int, data: Memo):

    for memo in memos:
        if memo["id"] == memo_id:
            memo["title"] = data.title
            memo["content"] = data.content
            return memo
    raise HTTPException(status_code=404, detail="그런 메모는 없어요")