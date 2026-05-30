from flask import Blueprint, render_template

from .models import (
    Book,
    Author,
    BookAuthor,
    Rating
)

from .extensions import db
from sqlalchemy import func

main = Blueprint("main", __name__)


@main.route("/")
def index():

    return render_template("index.html")


@main.route("/books")
def books():

    books_list = Book.query.limit(50).all()

    return render_template(
        "books.html",
        books=books_list
    )

@main.route("/queries")
def queries():

    query1 = (
        db.session.query(
            Book.title,
            Author.name,
            Book.average_rating
        )
        .join(BookAuthor.book)
        .join(Author, Author.author_id == BookAuthor.author_id)
        .filter(Book.average_rating > 4.5)
        .order_by(Book.average_rating.desc())
        .limit(10)
        .all()
    )

    query2 = (
        db.session.query(
            Book.title,
            Rating.rating,
            Book.average_rating,
            (Rating.rating - Book.average_rating).label("difference")
        )
        .join(Rating)
        .filter(Rating.rating != Book.average_rating)
        .order_by(
            db.func.abs(
                Rating.rating - Book.average_rating
            ).desc()
        )
        .limit(10)
        .all()
    )
    
    query3 = (
        db.session.query(
            Author.name,
            func.count(BookAuthor.book_id).label("books_count")
        )
        .join(BookAuthor, Author.author_id == BookAuthor.author_id)
        .group_by(Author.author_id)
        .order_by(func.count(BookAuthor.book_id).desc())
        .limit(10)
        .all()
    )

    query4 = (
        db.session.query(
            Author.name,
            func.count(BookAuthor.book_id).label("books_count")
        )
        .join(BookAuthor, Author.author_id == BookAuthor.author_id)
        .group_by(Author.author_id)
        .having(func.count(BookAuthor.book_id) > 10)
        .limit(10)
        .all()
    )

    average_rating_subquery = (
        db.session.query(
            func.avg(Book.average_rating)
        ).scalar_subquery()
    )

    query5 = (
        db.session.query(
            Book.title,
            Book.average_rating
        )
        .filter(Book.average_rating > average_rating_subquery)
        .order_by(Book.average_rating.desc())
        .limit(10)
        .all()
    )

    return render_template(
        "queries.html",
        query1=query1,
        query2=query2,
        query3=query3,
        query4=query4,
        query5=query5
    )

@main.route("/authors")
def authors():

    authors_list = Author.query.limit(50).all()

    return render_template(
        "authors.html",
        authors=authors_list
    )