from fastapi import APIRouter, HTTPException
from db import get_all_books, get_single_book, create_book, update_book, delete_book
from schemas import BookRes, BookUpdate

router = APIRouter()


@router.get("/all_books", response_model=list[BookRes])
def all_books():
    return get_all_books()

@router.get("/book/{id}", response_model=BookRes)
def single_book(id: int):
    book = get_single_book(id=id)
    if not book:
        raise HTTPException(404, "Book yoq")
    return book


@router.post("/book", response_model=BookRes)
def create_book_api(data: BookUpdate):
    return create_book(
        title=data.title,
        pages=data.pages,
        author_id=data.author_id
    )


@router.put("/book/{id}", response_model=BookRes)
def update_book_api(id: int, data: BookUpdate):
    book = update_book(
        id=id,
        title=data.title,
        pages=data.pages,
        author_id=data.author_id
    )
    if not book:
        raise HTTPException(404, "Book yoq")
    return book


@router.delete("/book/{id}")
def delete_book_api(id: int):
    result = delete_book(id=id)
    if not result:
        raise HTTPException(404, "Book yoq")
    return {"message": "Book ochirild"}
