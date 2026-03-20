from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data_access.db.models.reader import Reader

class ReaderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[Reader]: 
        res = await self.db.execute(select(Reader))
        return res.scalars().all()
    
    async def create(self, reader: Reader):
        self.db.add(reader)
        await self.db.commit()
        await self.db.refresh(reader)
        return reader