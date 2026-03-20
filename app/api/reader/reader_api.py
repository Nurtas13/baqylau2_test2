from fastapi import APIRouter, Depends
from app.data_access.db.models import reader
from business_logic.reader.reader_service import ReaderService
from data_access.reader.reader_repository import ReaderRepository
from data_access.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from api.reader.reader_schemas import ReaderCreate

router = APIRouter()

def get_reader_service(db: AsyncSession = Depends(get_db)) -> ReaderService:
    print("FFFFFFFF")
    repo = ReaderRepository(db)
    return ReaderService(repo)


@router.get(
    "/reader"
)
async def get_reader(service: ReaderService = Depends(get_reader_service)):
    return await service.get_reader()
    

@router.post(
    "/reader"
)
async def create_new_reader(
    library: ReaderCreate,
    service: ReaderService = Depends(get_reader_service)
):

    try:
        return await service.create_reader(reader)
    except ValueError as e:
        print(e)
