from pydantic import BaseModel, Field


class AuthorResponse(BaseModel):
    name: str
    is_active: str


class AuthorUpdate(BaseModel):
    name: str = Field(max_length=100, min_length=3)
    is_active: str


class AuthorRes(AuthorResponse):
    id: int
