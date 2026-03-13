from pydantic import BaseModel

class UserRegister(BaseModel):
    username:str
    email:str
    password:str
    confirm:str
    

class Login(BaseModel):
    username:str
    password:str
