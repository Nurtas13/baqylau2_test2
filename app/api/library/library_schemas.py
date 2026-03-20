from pydantic import BaseModel


class LibraryCreate(BaseModel):
    name:str
    city:str
    estabilished_year:int