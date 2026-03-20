from fastapi import APIRouter, Depends
from app.data_access.db.models import library
from business_logic.library.library_service import LibraryService
from data_access.library.library_repository import LibraryRepository
from data_access.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from api.library.library_schemas import LibraryCreate

router = APIRouter()

def get_library_service(db: AsyncSession = Depends(get_db)) -> LibraryService:
    print("FFFFFFFF")
    repo = LibraryRepository(db)
    return LibraryService(repo)


@router.get(
    "/library"
)
async def get_library(service: LibraryService = Depends(get_library_service)):
    return await service.get_library()
    

@router.post(
    "/library"
)
async def create_new_library(
    library: LibraryCreate,
    service: LibraryService = Depends(get_library_service)
):

    try:
        return await service.create_library(library)
    except ValueError as e:
        print(e)
