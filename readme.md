GET
http://127.0.0.1:5000/api/books
http://127.0.0.1:5000/api/books/{bookId}

POST
http://127.0.0.1:5000/api/books
для теста:
{
    "goodreads_book_id": 999999,
    "isbn": "123456789",
    "title": "Test Book",
    "publication_year": 2026,
    "average_rating": 5
}

PUT
http://127.0.0.1:5000/api/books/{bookId}
{
    "average_rating": 7
}

DELETE
http://127.0.0.1:5000/api/books/{bookId}

agreg

http://127.0.0.1:5000/api/books/avg-rating-by-year?year=1594
http://127.0.0.1:5000/api/books/max-rating-by-year
http://127.0.0.1:5000/api/books/min-rating-by-year