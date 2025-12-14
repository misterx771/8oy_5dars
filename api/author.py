from fastapi import APIRouter, HTTPException
from db import get_all_authors, get_single_author, create_author, update_author, delete_author
from schemas import AuthorRes, AuthorUpdate

router = APIRouter()

@router.get("/all_authors", response_model=list[AuthorRes])
def all_authors():
    return get_all_authors()

@router.get("/author/{id}", response_model=AuthorRes)
def single_author(id: int):
    author = get_single_author(id=id)
    if not author:
        raise HTTPException(404, "Author yoq")
    return author

@router.post("/author", response_model=AuthorRes)
def create_author_api(data: AuthorUpdate):
    return create_author(name=data.name, is_active=data.is_active)

@router.put("/author/{id}", response_model=AuthorRes)
def update_author_api(id: int, data: AuthorUpdate):
    author = update_author(id=id, name=data.name, is_active=data.is_active)
    if not author:
        raise HTTPException(404, "Author yoq")
    return author

@router.delete("/author/{id}")
def delete_author_api(id: int):
    result = delete_author(id=id)
    if not result:
        raise HTTPException(404, "Author yoq")
    return {"message": "Author ochirildi"}
