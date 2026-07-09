# Library API

A RESTful Library Management API built using **FastAPI**, **SQLModel**, and **PostgreSQL**. This project demonstrates CRUD operations, database integration, and API development using modern Python frameworks.

## Student Information

- **Student ID:** C027-01-0859/2024
- **Course:** BBIT
- **Project:** Library API
- **Version:** 1.0.0

---

## Features

- Create book categories
- Add new books
- Retrieve all books with pagination
- Search books by title or author
- Retrieve a book by ID
- Update book details
- PostgreSQL database integration
- Automatic API documentation with Swagger UI

---

## Technologies Used

- Python 3.11+
- FastAPI
- SQLModel
- PostgreSQL
- SQLAlchemy
- Uvicorn
- Alembic
- python-dotenv

---

## Project Structure

```
library-API/
│
├── database/
│   ├── __init__.py
│   └── session.py
│
├── models/
│   ├── __init__.py
│   ├── book.py
│   └── category.py
│
├── main.py
├── .env
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/library-api.git
cd library-api
```

### 2. Create a virtual environment

Windows

```bash
python -m venv teaching-2026
teaching-2026\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv teaching-2026
source teaching-2026/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary alembic python-dotenv
```

---

## Configure PostgreSQL

Create a PostgreSQL database.

Example:

```
Database Name: library_db
Username: postgres
Password: 123456qwerty
Port: 5433
```

Create a `.env` file:

```
DATABASE_URL=postgresql://postgres:123456qwerty@localhost:5433/library_db
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

### Root

| Method | Endpoint | Description     |
| ------ | -------- | --------------- |
| GET    | `/`      | Welcome message |

### Categories

| Method | Endpoint      | Description           |
| ------ | ------------- | --------------------- |
| POST   | `/categories` | Create a new category |

Example Request

```
POST /categories?name=Science
```

---

### Books

#### Create Book

```
POST /books
```

Example JSON

```json
{
  "title": "Python Programming",
  "author": "John Doe",
  "published_year": 2024,
  "category_id": 1
}
```

---

#### List Books

```
GET /books
```

Optional parameters

```
skip=0
limit=10
```

Example

```
GET /books?skip=0&limit=10
```

---

#### Search Books

```
GET /books/search
```

Search by author

```
GET /books/search?author=John
```

Search by title

```
GET /books/search?title=Python
```

Search by both

```
GET /books/search?author=John&title=Python
```

---

#### Get Book by ID

```
GET /books/{book_id}
```

Example

```
GET /books/1
```

---

#### Update Book

```
PATCH /books/{book_id}
```

Example JSON

```json
{
  "title": "Advanced Python"
}
```

---

## Example Response

```json
{
  "id": 1,
  "title": "Python Programming",
  "author": "John Doe",
  "published_year": 2024,
  "created_at": "2026-07-09T12:00:00",
  "updated_at": "2026-07-09T12:00:00"
}
```

---

## Error Responses

### Book Not Found

```json
{
  "detail": "Book not found"
}
```

Status Code

```
404 Not Found
```

---

## Future Improvements

- Delete book endpoint
- Delete category endpoint
- User authentication
- Book borrowing system
- Book return management
- Pagination improvements
- Unit testing
- Docker deployment

---

## Author

**Emmanuel Mwega**

Student ID: **C027-01-0859/2024**

---

## License

This project is for educational purposes.
