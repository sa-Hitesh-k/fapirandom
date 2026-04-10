# d={3,4,5,4}
# print(d)
# print(d.clear())
# print(d)
# d.add(4)
# print(d)
# d.add(4)
# print(d)

# # def main():
# #     print("Hello from fapirandom!")


# # if __name__ == "__main__":
# #     main()

# from dotenv import load_dotenv

# from fastapi import FastAPI
# from sqlmodel import Field, SQLModel, create_engine, Session
# import os
# from typing import List
# from sqlalchemy import select
# load_dotenv()

# class User(SQLModel,table=True):
#     id :int | None = Field(default =None, primary_key=True)
#     name: str =Field(default="a")
#     email: str=Field(default="b",unique=True)

# DATABASE_URL=os.getenv("DATABASE_URL","")
# engine=create_engine(DATABASE_URL,echo=True)

# SQLModel.metadata.create_all(engine)
# session=Session(engine)
# app=FastAPI()

# @app.get("/")
# def red_root()-> list[User]:
#     statement = select(User)
#     users = session.exec(statement).all()
#     return users

# @app.post("/")
# def create_user(user: User)-> User:
#     session.add(user)
#     session.commit()
#     session.refresh(user)
#     return user

# from fastapi import FastAPI
# from sqlmodel import Field, Session, SQLModel, create_engine, select
# from typing import Optional
# # from contextlib import asynccontextmanager
# # from sqlalchemy import select
# # import os

# import pandas as pd
# class Hero(SQLModel, table=True):
#     # id: int | None = Field(default=None, primary_key=True)
#     # name: str = Field(index=True)
#     # secret_name: str
#     # age: int | None = Field(default=None, index=True)
#     id: Optional[int] = Field(default=None, primary_key=True)
#     email: str
#     name: str

# data = {
#     'email': ["sam@gmail.com", "jake@gmail.com", "olivia@gmail.com"],
#     'name': ["sam", "jake", "olivia"]
# }
# df = pd.DataFrame(data)
# # sqlite_file_name = "database.db"
# # sqlite_url = f"sqlite:///{sqlite_file_name}"
# # DATABASE_URL=os.getenv("DATABASE_URL")
# DATABASE_URL="postgresql+psycopg2://postgres:hit%40mesciencepython@127.0.0.1:5432/fapirandom"
# # connect_args = {"check_same_thread": False}
# engine = create_engine(DATABASE_URL, echo=True)
# SQLModel.metadata.create_all(engine)

# # def create_db_and_tables():
# #     SQLModel.metadata.create_all(engine)


# app = FastAPI()


# # @app.on_event("startup")
# # def on_startup():
# #     create_db_and_tables()
# # @asynccontextmanager
# # async def lifespan(app: FastAPI):
# #     create_db_and_tables()
# #     # yield



# @app.post("/heroes/")
# def create_hero(hero: Hero):
#     # with Session(engine) as session:
#     #     session.add(hero)
#     #     session.commit()
#     #     session.refresh(hero)
#     #     return hero
#     try:
#         df.to_sql('heros', con=engine, if_exists='append', index=False)
#         print("DataFrame successfully uploaded to the database.")
#     except ValueError as e:
#         print(f"Error uploading DataFrame: {e}")



# @app.get("/heroes/")
# def read_heroes():
#     with Session(engine) as session:
#         heros = session.exec(select(Hero)).all() # Need to import select from sqlmodel
#         print("\nData in the database:")
#         for user in heros:
#             print(user)
# import pandas as pd
# from sqlmodel import create_engine, SQLModel, Field, Session, select
# from typing import Optional
# from fastapi import FastAPI

# # 1. Define your SQLModel table structure
# class User(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)
#     email: str
#     name: str

# # 2. Create the engine
# # sqlite_file_name = "database.db"
# # sqlite_url = f"sqlite:///{sqlite_file_name}"
# # engine = create_engine(sqlite_url)
# DATABASE_URL="postgresql+psycopg2://postgres:hit%40mesciencepython@127.0.0.1:5432/fapirandom"
# engine = create_engine(DATABASE_URL, echo=True)


# # Create the table in the database (if it doesn't exist)
# SQLModel.metadata.create_all(engine)
# app = FastAPI()
# # 3. Create a sample pandas DataFrame
# data = {
#     'email': ["sam@gmail.com", "jake@gmail.com", "olivia@gmail.com"],
#     'name': ["sam", "jake", "olivia"]
# }
# df = pd.DataFrame(data)


# # 4. Upload the DataFrame to the database
# # 'users' is the table name
# # 'con' is the database connection (engine)
# # 'if_exists' determines behavior if the table exists: 'fail', 'replace', or 'append'
# # 'index=False' prevents the pandas index from being written as a column
# try:
#     df.to_sql('users', con=engine, if_exists='append', index=False)
#     print("DataFrame successfully uploaded to the database.")
# except ValueError as e:
#     print(f"Error uploading DataFrame: {e}")

# # Optional: Verify by reading the data back
# @app.post("/users")
# def read_users(user: User):
#     with Session(engine) as session:
#         session.add(user)
#         session.commit()
#         session.refresh(user)
#         # users = session.exec(select(User)).all() # Need to import select from sqlmodel
#         # print("\nData in the database:")
#         # for user in users:
#         #     print(user)
#         return user

# from pathlib import Path
# import sys

# # Ensure parent workspace is on path so sibling project packages can be imported
# sys.path.append(str(Path(__file__).resolve().parents[1]))

# from BestRechargePlanFinder.CreatingTable import df2
# import pandas as pd
# data = {
#     'id':[1,2,3],
#     'email': ["sam@gmail.com", "jake@gmail.com", "olivia@gmail.com"],
#     'name': ["sam", "jake", "olivia"]
# }
# print(data['id'])
# data[9]={'al':'alk','jd':'rtyh'}
# data1=['lak','ajkf']
# for i in data1:
#     print(i)

# print(data)
# df = pd.DataFrame(data)
# print(df)
# df1=df.to_dict(orient="records")
# print(df1)
import requests

# 1. Define base URL and parameters
url = "http://127.0.0.1:8000/filter-plans-by-subscriptions"
query_params = {
    "q" :['BGMI', 'Netflix', 'Prime', 'Hoichoi'] # Spaces will be URL-encoded automatically
}

# 2. Make the GET request
response = requests.get(url, params=query_params)

# 3. Verify the final URL
print(response.json()) 

print("text")
print(response.text)
# Output: https://httpbin.org
