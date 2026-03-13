from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "postgresql+psycopg2://postgres:160606@localhost/test_db2"

engine=create_engine(DATABASE_URL,echo=True)

Sessionlocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)
    

def get_connection():
    db=Sessionlocal()
    return db