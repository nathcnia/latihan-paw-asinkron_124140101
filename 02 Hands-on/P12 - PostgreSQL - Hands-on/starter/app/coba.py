
from sqlalchemy import select

from .database import Session, engine
from .models import Matkul


with Session(engine) as db:
    statement = (
        select(Matkul)
        .where(Matkul.sks == 3)
        .order_by(Matkul.nama.asc())
    )

    hasil = db.scalars(statement).all()

    print("Daftar Mata Kuliah dengan 3 SKS:")
    for matkul in hasil:
        print(f"{matkul.kode} - {matkul.nama} ({matkul.sks} SKS)")
