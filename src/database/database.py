import asyncio
import os
from sqlalchemy import text
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession

load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")

engine=create_async_engine(DATABASE_URL,echo=True)
AsyncSessionLocal=async_sessionmaker(engine,class_=AsyncSession,expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
        
        
async def test_connection():
    async with engine.begin() as conn:
        result=await conn.execute(text("SELECT current_database(), version();"))
        print("Connected: ",result.fetchone())
    await engine.dispose()
    
    
if __name__=="__main__":
    asyncio.run(test_connection())
    