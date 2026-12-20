from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Book(BaseModel):
    title: str | None = Field(..., min_length=3, max_length=50)
    description: str | None = Field(None, min_length=3, max_length=250)

books: list[Book] = []

@app.get("/")
def get_book():
    return books

@app.get("/{book_id}")
def get_book(book_id: int):
    return f"Любимая книга: {books[book_id].title}"

@app.post("/books")
def create_book(payload: Book) -> Book:
    books.append(payload)
    return payload