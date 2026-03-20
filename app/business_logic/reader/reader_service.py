from api.reader.reader_schemas import ReaderCreate
from app.data_access.db.models import reader
from data_access.reader.reader_repository import ReaderRepository
from data_access.db.models.reader import Reader

class ReaderService:
    def __init__(self,repo: ReaderRepository):
        self.repo = repo


    async def create_order(self, data: ReaderCreate):
        order = Reader(
            name = data.name
            )
        return await self.repo.create(reader)
    
    