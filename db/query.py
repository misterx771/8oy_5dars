from .database import Author, Book, engine
from sqlalchemy.orm import Session


def get_all_authors():
    with Session(engine) as db:
        data = db.query(Author).all()
        return data


def get_all_books():
    with Session(engine) as db:
        data = db.query(Book).all()
        return data


def create_author(name=None, is_active=None):
    with Session(engine) as db:
        author = Author(
            name=name,
            is_active=is_active
        )
        db.add(author)
        db.commit()
        db.refresh(author)
        return author


def create_book(title=None, pages=None, author_id=None, is_active=None):
    with Session(engine) as db:
        book = Book(
            title=title,
            pages=pages,
            author_id=author_id,
            is_active=is_active
        )
        db.add(book)
        db.commit()
        db.refresh(book)
        return book


def get_single_author(id=None):
    with Session(engine) as db:
        author = db.query(Author).get(ident=id)
        return author


def get_single_book(id=None):
    with Session(engine) as db:
        book = db.query(Book).get(ident=id)
        return book


def update_author(id=None, name=None, is_active=None):
    with Session(engine) as db:
        author = db.query(Author).get(ident=id)

        if not author:
            return None

        if name is not None:
            author.name = name

        if is_active is not None:
            author.is_active = is_active

        db.commit()
        db.refresh(author)
        return author


def update_book(id=None, title=None, pages=None, author_id=None, is_active=None):
    with Session(engine) as db:
        book = db.query(Book).get(ident=id)

        if not book:
            return None

        if title is not None:
            book.title = title

        if pages is not None:
            book.pages = pages

        if author_id is not None:
            book.author_id = author_id

        if is_active is not None:
            book.is_active = is_active

        db.commit()
        db.refresh(book)
        return book


def delete_author(id=None):
    with Session(engine) as db:
        author = db.query(Author).get(ident=id)

        if not author:
            return None

        db.delete(author)
        db.commit()
        return True


def delete_book(id=None):
    with Session(engine) as db:
        book = db.query(Book).get(ident=id)

        if not book:
            return None

        db.delete(book)
        db.commit()
        return True
