import uvicorn
from fastapi import FastAPI
from api import author, book

app = FastAPI()

app.include_router(author.router)
app.include_router(book.router)

if __name__ == "__main__":
    uvicorn.run(app=app, host="127.0.0.1", port=8000)
