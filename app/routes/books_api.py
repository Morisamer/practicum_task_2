from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models import Book
from app.schemas.book import book_schema, books_schema


books_api = Blueprint("books_api", __name__)


@books_api.route("/books", methods=["GET"])
def get_books():

    books = Book.query.limit(100).all()

    return jsonify({
        "success": True,
        "books": books_schema.dump(books)
    }), 200


@books_api.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):

    book = Book.query.get(book_id)

    if not book:
        return jsonify({
            "success": False,
            "error": "Book not found"
        }), 404

    return jsonify({
        "success": True,
        "book": book_schema.dump(book)
    }), 200


@books_api.route("/books", methods=["POST"])
def create_book():

    data = request.get_json()

    book = Book(
        goodreads_book_id=data.get("goodreads_book_id"),
        isbn=data.get("isbn"),
        title=data.get("title"),
        publication_year=data.get("publication_year"),
        average_rating=data.get("average_rating")
    )

    db.session.add(book)
    db.session.commit()

    return jsonify({
        "success": True,
        "book": book_schema.dump(book)
    }), 201


@books_api.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):

    book = Book.query.get(book_id)

    if not book:
        return jsonify({
            "success": False,
            "error": "Book not found"
        }), 404

    data = request.get_json()

    book.goodreads_book_id = data.get(
        "goodreads_book_id",
        book.goodreads_book_id
    )

    book.isbn = data.get(
        "isbn",
        book.isbn
    )

    book.title = data.get(
        "title",
        book.title
    )

    book.publication_year = data.get(
        "publication_year",
        book.publication_year
    )

    book.average_rating = data.get(
        "average_rating",
        book.average_rating
    )

    db.session.commit()

    return jsonify({
        "success": True,
        "book": book_schema.dump(book)
    }), 200


@books_api.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):

    book = Book.query.get(book_id)

    if not book:
        return jsonify({
            "success": False,
            "error": "Book not found"
        }), 404

    db.session.delete(book)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Book deleted"
    }), 200

@books_api.route("/books/max-rating", methods=["GET"])
def max_rating():

    max_rating = db.session.query(
        db.func.max(Book.average_rating)
    ).scalar()

    return jsonify({
        "success": True,
        "max_rating": max_rating
    }), 200

@books_api.route("/books/min-rating", methods=["GET"])
def min_rating():

    min_rating = db.session.query(
        db.func.min(Book.average_rating)
    ).scalar()

    return jsonify({
        "success": True,
        "min_rating": min_rating
    }), 200

@books_api.route("/books/avg-rating-by-year", methods=["GET"])
def avg_rating_by_year():

    year = request.args.get("year", type=int)

    query = (
        db.session.query(
            Book.publication_year,
            db.func.avg(Book.average_rating)
        )
        .filter(Book.publication_year.isnot(None))
    )

    if year is not None:
        query = query.filter(Book.publication_year == year)

    result = (
        query
        .group_by(Book.publication_year)
        .order_by(Book.publication_year)
        .all()
    )

    return jsonify({
        "success": True,
        "data": [
            {
                "publication_year": publication_year,
                "average_rating": round(avg_rating, 2)
            }
            for publication_year, avg_rating in result
        ]
    }), 200