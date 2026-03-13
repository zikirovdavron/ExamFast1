from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship
from sqlalchemy import Column,String,Integer,Table, ForeignKey,UUID,DateTime,DATE,Date
import uuid 
from datetime import datetime,time


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,index=True)
    username:Mapped[str]=mapped_column(String,unique=True)
    email:Mapped[str]=mapped_column(String)
    password:Mapped[str]=mapped_column(String)
    role:Mapped[str]=mapped_column(String,default="user")

    notes:Mapped["Note"]=relationship("Note",back_populates="user")
    sessions:Mapped["Sessionlocal"]=relationship("Sessionlocal",back_populates="user_sesion")

    def __repr__(self):
        return f"user:{self.username}"

class Note(Base):
    __tablename__="notes"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,index=True)
    title:Mapped[str]=mapped_column(String,unique=True)
    content:Mapped[str]=mapped_column(String)
    user_id:Mapped[int]=mapped_column(Integer,ForeignKey("users.id"))
    data=mapped_column(DateTime,default=datetime.now())

    user:Mapped[User]=relationship(User,back_populates="notes")
  


class Sessionlocal(Base):
    __tablename__="sesion"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,index=True)
    token:Mapped[str]=mapped_column(String,default=uuid.uuid4())
    user_id:Mapped[int]=mapped_column(Integer,ForeignKey("users.id"))
   

    user_sesion:Mapped[User]=relationship(User,back_populates="sessions")
  

