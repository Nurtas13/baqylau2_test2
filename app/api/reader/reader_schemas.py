from pydantic import BaseModel


class ReaderCreate(BaseModel):
    full_name:str
    card_number:int