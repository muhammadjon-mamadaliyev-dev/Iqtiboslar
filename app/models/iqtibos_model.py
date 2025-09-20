from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column


from app.db.base import Base


class Iqtiboslar(Base):
    __tablename__ = "iqtiboslar"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[str] = mapped_column(String, unique=True)
    author: Mapped[str] = mapped_column(String)



