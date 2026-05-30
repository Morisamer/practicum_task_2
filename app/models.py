from .extensions import db


class Book(db.Model):

    __tablename__ = "book"

    book_id = db.Column(db.Integer, primary_key=True)

    goodreads_book_id = db.Column(
        db.Integer,
        unique=True
    )

    isbn = db.Column(db.String(50))

    title = db.Column(db.String(255))

    publication_year = db.Column(db.Integer)

    average_rating = db.Column(db.Float)

    authors = db.relationship(
        "BookAuthor",
        back_populates="book",
        cascade="all, delete-orphan"
    )

    ratings = db.relationship(
        "Rating",
        back_populates="book",
        cascade="all, delete-orphan"
    )

    tags = db.relationship(
        "BookTag",
        back_populates="book",
        cascade="all, delete-orphan"
    )


class Author(db.Model):

    __tablename__ = "author"

    author_id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(db.String(255))

    books = db.relationship(
        "BookAuthor",
        back_populates="author"
    )


class BookAuthor(db.Model):

    __tablename__ = "book_author"

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("book.book_id"),
        primary_key=True
    )

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("author.author_id"),
        primary_key=True
    )

    book = db.relationship(
        "Book",
        back_populates="authors"
    )

    author = db.relationship(
        "Author",
        back_populates="books"
    )


class User(db.Model):

    __tablename__ = "user"

    user_id = db.Column(
        db.Integer,
        primary_key=True
    )

    ratings = db.relationship(
        "Rating",
        back_populates="user"
    )


class Rating(db.Model):

    __tablename__ = "rating"

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.user_id"),
        primary_key=True
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("book.book_id"),
        primary_key=True
    )

    rating = db.Column(db.Integer)

    user = db.relationship(
        "User",
        back_populates="ratings"
    )

    book = db.relationship(
        "Book",
        back_populates="ratings"
    )


class Tag(db.Model):

    __tablename__ = "tag"

    tag_id = db.Column(
        db.Integer,
        primary_key=True
    )

    tag_name = db.Column(db.String(255))

    books = db.relationship(
        "BookTag",
        back_populates="tag"
    )


class BookTag(db.Model):

    __tablename__ = "book_tag"

    goodreads_book_id = db.Column(
        db.Integer,
        db.ForeignKey("book.goodreads_book_id"),
        primary_key=True
    )

    tag_id = db.Column(
        db.Integer,
        db.ForeignKey("tag.tag_id"),
        primary_key=True
    )

    count = db.Column(db.Integer)

    book = db.relationship(
        "Book",
        back_populates="tags"
    )

    tag = db.relationship(
        "Tag",
        back_populates="books"
    )