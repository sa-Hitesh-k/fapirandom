import pandas as pd
from sqlmodel import create_engine, SQLModel, Field, Session, select
from typing import Optional

# 1. Define your SQLModel table structure
class UserBase(SQLModel):
    name: str
    email: str

class User(UserBase, table=True):
    __tablename__ = "people"
    id: int | None = Field(default=None, primary_key=True)

class UserPublic(UserBase):
    id :int

# 2. Create the engine
# sqlite_file_name = "database.db"
# sqlite_url = f"sqlite:///{sqlite_file_name}"
# engine = create_engine(sqlite_url)
engine = create_engine("postgresql+psycopg2://postgres:hitpython9526@127.0.0.1/test2")


# Create the table in the database (if it doesn't exist)
SQLModel.metadata.create_all(engine)

# 3. Create a sample pandas DataFrame
data = {
    'id':[1,2,3],
    'email': ["sam@gmail.com", "jake@gmail.com", "olivia@gmail.com"],
    'name': ["sam", "jake", "olivia"]
}
df = pd.DataFrame(data)


# 4. Upload the DataFrame to the database
# 'users' is the table name
# 'con' is the database connection (engine)
# 'if_exists' determines behavior if the table exists: 'fail', 'replace', or 'append'
# 'index=False' prevents the pandas index from being written as a column
try:
    df.to_sql('people', con=engine, if_exists='replace', index=False)
    print("DataFrame successfully uploaded to the database.")
except ValueError as e:
    print(f"Error uploading DataFrame: {e}")

# Optional: Verify by reading the data back
# with Session(engine) as session:
#     users = session.exec(select(People)).all() # Need to import select from sqlmodel
#     print("\nData in the database:")
#     for user in users:
#         print(user)
