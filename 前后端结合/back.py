# 导入库
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import SQLModel, Session, create_engine, select, Field
from typing import List, Optional

# 1. 数据库配置（SQLite本地数据库，文件叫heroes.db）
SQLITE_URL = "sqlite:///heroes.db"
engine = create_engine(SQLITE_URL, connect_args={"check_same_thread": False})

# 2. 定义数据模型（和你之前写的一致，table=True映射数据库表）
class Hero(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str  # 英雄名
    age: Optional[int] = None  # 年龄
    power: str  # 能力（比如“飞行”“力大无穷”）

# 3. 创建数据库表（程序启动时自动创建，不存在就新建）
def create_tables():
    SQLModel.metadata.create_all(engine)

# 4. 依赖项：获取数据库会话（和你之前的代码一致）
def get_session():
    with Session(engine) as session:
        yield session

# 5. 初始化FastAPI应用
app = FastAPI(title="英雄管理API")

# 程序启动时执行：创建表
@app.on_event("startup")
def startup():
    create_tables()

# 6. 写接口（增、查、删）
# 接口1：创建英雄（POST）
@app.post("/heroes/", response_model=Hero)
def create_hero(hero: Hero, session: Session = Depends(get_session)):
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero

# 接口2：查询所有英雄（GET）
@app.get("/heroes/", response_model=List[Hero])
def get_heroes(session: Session = Depends(get_session)):
    heroes = session.exec(select(Hero)).all()
    return heroes

# 接口3：删除英雄（DELETE）
@app.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int, session: Session = Depends(get_session)):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="英雄不存在")
    session.delete(hero)
    session.commit()
    return {"message": "删除成功"}