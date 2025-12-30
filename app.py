

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

from rag import ingest_files, rag_answer, load_vectorstore
from memory import new_session, get_history, add_message

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

SESSION_ID = new_session()
load_vectorstore()


@app.get("/", response_class=HTMLResponse)
def home():
    return open("static/index.html", encoding="utf-8").read()


@app.post("/upload")
async def upload(files: list[UploadFile] = File(...)):
    try:
        os.makedirs("uploads", exist_ok=True)
        paths = []

        for file in files:
            path = f"uploads/{file.filename}"
            with open(path, "wb") as f:
                f.write(await file.read())
            paths.append(path)

        ingest_files(paths)
        return {"message": "Files uploaded and indexed successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask")
async def ask(data: dict):
    question = data["question"]
    history = get_history(SESSION_ID)

    answer = rag_answer(question, history)

    add_message(SESSION_ID, "user", question)
    add_message(SESSION_ID, "assistant", answer)

    return {"answer": answer}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000)