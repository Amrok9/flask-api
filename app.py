from flask import Flask, jsonify, request

app = Flask(__name__)

# our "database" (a simple list)
books = [
    {"id": 1, "title": "Clean Code", "author": "Robert Martin"},
    {"id": 2, "title": "Atomic Habits", "author": "James Clear"},
]


@app.route("/")
def home():
    return jsonify({"message": "Welcome to my Books API"})


# GET all books
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)


# GET one book by id
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404


# POST: add a new book
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()
    if books:
        new_id = books[-1]["id"] + 1
    else:
        new_id = 1
    new_book = {"id": new_id, "title": data["title"], "author": data["author"]}
    books.append(new_book)
    return jsonify(new_book), 201


# PUT: update a book
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404


# DELETE: remove a book
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Book deleted"})
    return jsonify({"error": "Book not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)