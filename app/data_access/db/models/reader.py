from data_access.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Text


class Reader(Base):
    __tablename__ = "reader"
    id: Mapped [int] = mapped_column(primary_key=True)
    full_name:Mapped[str] = mapped_column(Text)
    card_number:Mapped[int] = mapped_column()
    library_id:Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable = False)


