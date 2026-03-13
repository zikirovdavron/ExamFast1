import uvicorn
from fastapi import FastAPI,HTTPException,status,Request,Response,Cookie,Depends
from models import *
from services import hash_password
from schemas import UserRegister,Login
from db_config import get_connection
app=FastAPI()




@app.get("/say")
async def say():
    return "Hello world"




@app.post("/register")
async def register(nuser:UserRegister):
    if nuser.password!=nuser.confirm:
        raise HTTPException(detail="Passwords arent same",status_code=status.HTTP_400_BAD_REQUEST)
    with get_connection() as db:
        exist=db.query(User).filter(User.username==nuser.username).first()
        if exist:
            raise HTTPException(detail="User already exists",status_code=status.HTTP_409_CONFLICT)
        haspassword=hash_password(password=nuser.password)
        new_user=User(username=nuser.username,email=nuser.email,password=haspassword)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    return new_user

@app.post("/login")
async def login(user:Login):
    with get_connection() as db:
        exist=db.query(User).filter(User.username==user.username).first()
        if not exist:
            raise HTTPException(detail="User Not Found",status_code=status.HTTP_404_NOT_FOUND)
        















if __name__=="__main__":
    uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)

