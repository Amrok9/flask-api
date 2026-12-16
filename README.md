# Books API using Flask

A simple REST API built with Flask to manage a list of books (CRUD).

## How to run
```
pip install -r requirements.txt
python app.py
```
The API runs on `http://127.0.0.1:5000`

## Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/books` | Get all books |
| GET | `/books/<id>` | Get one book |
| POST | `/books` | Add a new book |
| PUT | `/books/<id>` | Update a book |
| DELETE | `/books/<id>` | Delete a book |

### Example POST body
```json
{
    "title": "The Alchemist",
    "author": "Paulo Coelho"
}
```

## Testing with Postman
Import `flask_api.postman_collection.json` into Postman.