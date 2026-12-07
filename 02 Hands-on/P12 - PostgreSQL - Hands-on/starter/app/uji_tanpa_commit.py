
from sqlalchemy import select

from .database import Session, engine
from .models import Matkul


kode_matkul = "IF25-21101"

# Menambahkan data tanpa db.commit()
with Session(engine) as db:
    matkul = Matkul(
        kode=kode_matkul,
        nama="Pemrograman Database Lanjut",
        sks=3
    )

    db.add(matkul)
    db.flush()

    print("Data ditambahkan dalam session:")
    print(matkul.kode, "-", matkul.nama)

# Memeriksa apakah data tersimpan setelah session ditutup
with Session(engine) as db:
    hasil = db.scalar(
        select(Matkul).where(Matkul.kode == kode_matkul)
    )

    if hasil:
        print("Data ditemukan di database.")
    else:
        print("Data tidak ditemukan di database.")
