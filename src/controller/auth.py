from fastapi import Depends,HTTPException
from pydantic import BaseModel,EmailStr
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.database import get_db
from models.user import User
from core.security import hashed_password,verify_password,create_access_token



class SignupRequest(BaseModel):
    email:EmailStr
    name:str
    password:str
    
class LoginRequest(BaseModel):
    email:EmailStr
    password:str

async def signup(data:SignupRequest,db:AsyncSession=Depends(get_db)):
    result=await db.execute(select(User).where(User.email ==data.email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400,detail="Email already registered")
    
    new_user=User(name=data.name,email=data.email,hashed_password=hashed_password(data.password))
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return {"id":new_user.id,"email":new_user.email,"name":new_user.name}

async def login(data:LoginRequest, db:AsyncSession=Depends(get_db)):
    result =await db.execute(select(User).where(User.email==data.email))
    user=result.scalar_one_or_none()
    
    if not user or not verify_password(data.password,user.hashed_password):
        raise HTTPException(status_code=401,detail="Invalid credentials")
    
    token=create_access_token(subject=str(user.id))
    return {"access_token":token,"token_type":"bearer"}


async def getme():
    result=await db.