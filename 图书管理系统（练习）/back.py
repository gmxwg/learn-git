from fastapi import FastAPI, Depends, HTTPException, Path
from sqlalchemy import create_engine
from sqlmodel import SQLModel, Field, Session,select

SQLite_URL = "sqlite:///C:/Users/cxh928/Desktop/learn-streamlit/database/books.db"
engine = create_engine(SQLite_URL, connect_args={"check_same_thread": False})

class Book(SQLModel, table=True): # table会变成一张表
    id : int | None = Field(default=None, primary_key=True)
    title : str
    author: str
    price : float

class User_In(SQLModel, table=True):
    username: str = Field(primary_key=True)
    password: str

def create_table():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

app = FastAPI(title = "图书管理系统")

@app.on_event("startup")
async def startup():
    create_table()

@app.post("/root/add_user", response_model=User_In)
async def add_user(user: User_In, session = Depends(get_session)):
    user_db = session.exec(select(User_In).where(User_In.username == user.username)).first()
    if user_db:
        raise HTTPException(status_code=400, detail="User already exists")
    else:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

@app.get("/root/get_all_users", response_model=list[User_In])
async def get_user(session = Depends(get_session)):
    users = session.exec(select(User_In)).all()
    return users

@app.post("/root/login")
async def login(user : User_In,session = Depends(get_session)):
    user_db = session.get(User_In, user.username)  # ✅ 用 get 绝对不会错
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")
    else:
        if user_db.password == user.password:
            return user
        else:
            raise HTTPException(status_code=404, detail="Incorrect Password")

@app.post("/root/register", response_model=User_In)
async def register_user(user: User_In,session = Depends(get_session)):
    user_db = session.exec(select(User_In).where(User_In.username == user.username)).first()
    if user_db:
        raise HTTPException(status_code=400, detail="User already exists")
    else:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

@app.post("/root/add_book", response_model=Book)
async def add_book(book: Book, session = Depends(get_session)):
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@app.get("/root/get_all_books")
def get_all_books(session = Depends(get_session)):
    books = session.exec(select(Book)).all()
    return books

@app.get("/root/query/{id}", response_model=Book)
async def get_book_by_id(id: int = Path(...), session = Depends(get_session)):
    book = session.exec(select(Book).where(Book.id == id)).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    else:
        return book

@app.put("/root/update/{id}", response_model=Book)
async def update_book(id: int, book: Book, session = Depends(get_session)):
    book_db = session.get(Book,id)
    if not book_db:
        raise HTTPException(status_code=404, detail="Book not found")
    else:
        book_db.title = book.title
        book_db.author = book.author
        book_db.price = book.price
        session.commit()
        session.refresh(book_db)
        return book_db

@app.delete("/root/delete/{id}", response_model=Book)
async def delete_book(id: int, session = Depends(get_session)):
    book = session.exec(select(Book).where(Book.id == id)).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    else:
        session.delete(book)
        session.commit()
        return book

