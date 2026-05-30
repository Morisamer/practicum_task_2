from marshmallow import fields

from app.extensions import ma
from app.models import Book

from app.schemas.author import AuthorSchema


class BookAuthorSchema(ma.Schema):

    author = fields.Nested(
        AuthorSchema
    )


class BookSchema(ma.SQLAlchemyAutoSchema):

    authors = fields.Nested(
        BookAuthorSchema,
        many=True
    )

    class Meta:
        model = Book
        load_instance = True


book_schema = BookSchema()

books_schema = BookSchema(many=True)