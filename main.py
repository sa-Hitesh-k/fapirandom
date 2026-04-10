from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import SQLModel, Field, Session, create_engine, select, col
from typing import Optional, Annotated
from sqlalchemy import text

app = FastAPI()

engine = create_engine("postgresql+psycopg2://postgres:hitpython9526@127.0.0.1/test2",echo=True)
SQLModel.metadata.create_all(engine)

class UserBase(SQLModel):
    name: str
    email: str

class User(UserBase, table=True):
    __tablename__ = "people"
    id: int | None = Field(default=None, primary_key=True)
    name: str
class UserPublic(UserBase):
    id :int

def get_session():
    with Session(engine) as session:
        yield session

@app.get("/people/",response_model=list[User])
def read_customers(session: Session = Depends(get_session)):
    return session.exec(select(User)).all()

@app.get("/people/{people_id}", response_model=UserPublic)
def read_person(people_id : int):
    with Session(engine) as session:
        person=session.get(User, people_id)
        if not person:
            raise HTTPException(status_code=404, detail="Person not found")
        return person
    
@app.get("/people/by-name/peoplename1/{people_name1}/peoplename2/{people_name2}", response_model=list[UserPublic])
def read_person_by_name(people_name1 : str,people_name2: str, session: Session = Depends(get_session)):
    statement1 = select(User).where(col(User.name).like(f"%{people_name1}%"))
    person1 = session.exec(statement1).all()
    statement2 = select(User).where(col(User.name).like(f"%{people_name2}%"))
    person2 = session.exec(statement2).all()
    if (not person1) or (not person2):
        raise HTTPException(status_code=404, detail="Person not found")
    return person1+ person2

@app.get("/peopleanynumber/")
def read_people(q: Annotated[list[str] , Query()]=[]):
    # query_items = {"q": q}
    answer=[]
    for i in q:
        answer.append(i)
    return answer