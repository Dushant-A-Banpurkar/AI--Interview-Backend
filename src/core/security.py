from datetime import datetime,timedelta,timezone
import jwt
import os
from pwdlib import PasswordHash
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

ALGORITHM="HS256"

password_hash=PasswordHash.recommended()

def hashed_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password:str, hashed_password:str) -> bool:
    return password_hash.verify(plain_password,hashed_password)

def create_access_token(subject:str,expires_minutes: int=60) -> str:
    expire=datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    payload={"sub":subject,"exp":expire}
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)