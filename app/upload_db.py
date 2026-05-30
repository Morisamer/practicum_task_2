import pandas as pd

from .extensions import db

from .models import (
    Book,
    Author,
    BookAuthor,
    User,
    Rating,
    Tag,
    BookTag
)


def upload_books():

    df = pd.read_csv("app/data/books.csv")

    authors_cache = {}

    for _, row in df.iterrows():

        publication_year = None

        if pd.notna(row["original_publication_year"]):
            publication_year = int(row["original_publication_year"])

        isbn = None

        if pd.notna(row["isbn"]):
            isbn = str(row["isbn"])

        book = Book(
            book_id=int(row["book_id"]),
            goodreads_book_id=int(row["best_book_id"]),
            isbn=isbn,
            title=row["title"],
            publication_year=publication_year,
            average_rating=float(row["average_rating"])
        )

        db.session.add(book)

        authors_raw = str(row["authors"]).split(",")

        unique_authors = set()

        for author_name in authors_raw:

            author_name = author_name.strip()

            if not author_name:
                continue

            if author_name in unique_authors:
                continue

            unique_authors.add(author_name)

            if author_name in authors_cache:

                author = authors_cache[author_name]

            else:

                author = Author(
                    name=author_name
                )

                db.session.add(author)

                db.session.flush()

                authors_cache[author_name] = author

            relation = BookAuthor(
                book_id=int(book.book_id),
                author_id=int(author.author_id)
            )

            db.session.add(relation)

    db.session.commit()


def upload_users_and_ratings():

    df = pd.read_csv("app/data/ratings.csv")

    users_cache = set()

    ratings_cache = set()

    for _, row in df.iterrows():

        user_id = int(row["user_id"])
        book_id = int(row["book_id"])
        rating_value = int(row["rating"])

        if user_id not in users_cache:

            user = User(
                user_id=user_id
            )

            db.session.add(user)

            users_cache.add(user_id)

        rating_key = (user_id, book_id)

        if rating_key in ratings_cache:
            continue

        ratings_cache.add(rating_key)

        rating = Rating(
            user_id=user_id,
            book_id=book_id,
            rating=rating_value
        )

        db.session.add(rating)

    db.session.commit()


def upload_tags():

    df = pd.read_csv("app/data/tags.csv")

    for _, row in df.iterrows():

        tag = Tag(
            tag_id=int(row["tag_id"]),
            tag_name=row["tag_name"]
        )

        db.session.add(tag)

    db.session.commit()


def upload_book_tags():
    
    df = pd.read_csv("app/data/book_tags.csv")

    unique_pairs = set()

    for _, row in df.iterrows():

        goodreads_book_id = int(row["goodreads_book_id"])
        tag_id = int(row["tag_id"])

        pair = (goodreads_book_id, tag_id)

        if pair in unique_pairs:
            continue

        unique_pairs.add(pair)

        book_tag = BookTag(
            goodreads_book_id=goodreads_book_id,
            tag_id=tag_id,
            count=int(row["count"])
        )

        db.session.add(book_tag)


    db.session.commit()