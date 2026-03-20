from data_access.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Text


class Library(Base):
    __tablename__ = "library"
    id: Mapped [int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(Text)
    city:Mapped[str] = mapped_column(Text)
    estabilished_year:Mapped[int] = mapped_column()


