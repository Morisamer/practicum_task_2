from app.extensions import ma
from app.models import Author


class AuthorSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Author
        load_instance = True


author_schema = AuthorSchema()

authors_schema = AuthorSchema(many=True)