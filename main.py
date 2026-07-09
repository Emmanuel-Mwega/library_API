from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session, select, SQLModel
from typing import List, Optional
from datetime import datetime
from database.session import get_session, engine
from models.book import Book, BookCreate, BookUpdate
from models.category import Category

# Initialize tables
SQLModel.metadata.create_all(engine)

app = FastAPI(title="Library API - C027-01-0859/2024", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Welcome to the Library API"}

# --- Category Endpoints ---

@app.post("/categories", response_model=Category)
def create_category(name: str, session: Session = Depends(get_session)):
    category = Category(name=name)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category

# --- Book Endpoints ---

@app.post("/books", response_model=Book)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    db_book = Book.model_validate(book.model_dump())
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@app.get("/books", response_model=List[Book])
def list_books(skip: int = 0, limit: int = 10, session: Session = Depends(get_session)):
    return session.exec(select(Book).offset(skip).limit(limit)).all()

# Exercise 2: Search by Author and Title
@app.get("/books/search", response_model=List[Book])
def search_books(
    author: Optional[str] = None,
    title: Optional[str] = None,
    session: Session = Depends(get_session)
):
    """Search for books by author or title"""
    query = select(Book)
    
    if author:
        query = query.where(Book.author.contains(author))
    
    if title:
        query = query.where(Book.title.contains(title))
        
    return session.exec(query).all()

# Exercise 3: Update a Book (PATCH)
@app.patch("/books/{book_id}", response_model=Book)
def update_book(
    book_id: int,
    book_update: BookUpdate,
    session: Session = Depends(get_session)
):
    """Update a book"""
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Update only fields provided by the user
    update_data = book_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(book, field, value)
    
    book.updated_at = datetime.utcnow()
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int, session: Session = Depends(get_session)):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book