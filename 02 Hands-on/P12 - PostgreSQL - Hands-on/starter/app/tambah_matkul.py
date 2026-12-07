
from sqlalchemy import select

from .database import Session, engine
from .models import Matkul


with Session(engine) as db:
    kode_matkul = "IF25-21100"

    existing = db.scalar(
        select(Matkul).where(Matkul.kode == kode_matkul)
    )

    if existing:
        print("Mata kuliah sudah tersimpan di database.")
    else:
        matkul = Matkul(
            kode=kode_matkul,
            nama="Pemrograman Python Lanjut",
            sks=3
        )

        db.add(matkul)
        db.commit()

        print("Mata kuliah berhasil ditambahkan.")

    hasil = db.scalar(
        select(Matkul).where(Matkul.kode == kode_matkul)
    )

    print(hasil.kode, "-", hasil.nama, "-", hasil.sks, "SKS")
