from fastapi import FastAPI, Depends, Path, HTTPException
from sqlmodel import SQLModel, create_engine, Field, Session, select

SQLITE_URL = "sqlite:///books.db"
engine = create_engine(SQLITE_URL, connect_args={"check_same_thread": False})

class Book(SQLModel, table=True): # SQLModel继承自Pydantic，只要是Pydantic就能自动转json和由json转
    id: int | None = Field(default = None, primary_key=True)
    title: str
    author: str
    price: float
    is_available: bool

def create_table():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session: # 相当于session = Session(engine)... session.close()，只是这样能自动管理资源，with相当于小房间，给出独立的空间
        yield session

app = FastAPI(title = "图书管理系统")

# 程序启动时执行：创建表
@app.on_event("startup")
def startup():
    create_table()

@app.post("/root/add_book",status_code=201,response_model=Book) # post新增
def add_book(book : Book,session = Depends(get_session)): # yield函数直接调用只能得到生成器对象，得用next，Deoends等才会调用
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.get("/root/get_books")
def get_book(session = Depends(get_session)):
    books = session.exec(select(Book)).all()
    return books

@app.get("/root/get_books/{id}",response_model=Book)
def get_book_by_id(id: int = Path(..., gt=0),session = Depends(get_session)):
    book = session.exec(select(Book).where(Book.id == id)).first()
    # print(book)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/root/update_book/{id}",response_model=Book) # put更新
def update_book(book : Book,id: int = Path(..., gt = 0),session = Depends(get_session)):
    book_db = session.exec(select(Book).where(Book.id == id)).first()
    if not book_db:
        raise HTTPException(status_code=404, detail="Book not found")
    book_db.title = book.title
    book_db.author = book.author
    book_db.price = book.price
    book_db.is_available = book.is_available
    session.commit()
    session.refresh(book_db)
    return book_db

@app.delete("/root/delete_book/{id}")
def delete_book(id: int = Path(..., gt=0),session = Depends(get_session)):
    book_db = session.exec(select(Book).where(Book.id == id)).first()
    if not book_db:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book_db)
    session.commit()