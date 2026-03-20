from dotenv import load_dotenv
from pydantic_settings import BaseSettings
import os

load_dotenv()

class Settings(BaseSettings):
    DB_HOST:str = os.getenv("DB_HOST")
    DB_USER:str = os.getenv("DB_USER")
    DB_PAST:str = os.getenv("DB_PAST")
    DB_NAME:str = os.getenv("DB_NAME")
    DB_PORT:str = os.getenv("DB_PORT")

    def reload_env(self):
        load_dotenv(override=True)

    @property
    def database_url_asyncpg(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PAST}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
settings = Settings()