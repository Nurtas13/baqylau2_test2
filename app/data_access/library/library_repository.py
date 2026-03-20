from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data_access.db.models.library import Library

class LibraryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[Library]: 
        res = await self.db.execute(select(Library))
        return res.scalars().all()
    
    async def create(self, library: Library):
        self.db.add(library)
        await self.db.commit()
        await self.db.refresh(library)
        return library