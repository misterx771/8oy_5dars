from pydantic import BaseModel, Field


class BookResponse(BaseModel):
    title: str
    pages: int
    created_at: int


class BookUpdate(BaseModel):
    title: str = Field(max_length=100, min_length=3)
    pages: int
    author_id: int


class BookRes(BookResponse):
    id: int
    author_id: int
