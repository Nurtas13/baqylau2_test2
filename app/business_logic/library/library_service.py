from api.library.library_schemas import LibraryCreate
from app.data_access.db.models import library
from data_access.library.library_repository import LibraryRepository
from data_access.db.models.library import Library

class LibraryService:
    def __init__(self,repo: LibraryRepository):
        self.repo = repo


    async def create_order(self, data: LibraryCreate):
        order = Library(
            name = data.name
            )
        return await self.repo.create(library)
    
    