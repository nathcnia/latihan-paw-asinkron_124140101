
from sqlalchemy import Integer, Text, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)
