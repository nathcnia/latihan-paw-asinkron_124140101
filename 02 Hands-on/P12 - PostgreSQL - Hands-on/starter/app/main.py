
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul


app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Schema untuk menerima data mata kuliah
class MatkulCreate(BaseModel):
    kode: str = Field(min_length=1, max_length=12)
    nama: str
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


# Schema untuk memperbarui data mata kuliah
class MatkulUpdate(BaseModel):
    kode: str = Field(min_length=1, max_length=12)
    nama: str
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


# Schema untuk menampilkan data mata kuliah
class MatkulResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


# GET: Menampilkan seluruh mata kuliah dari PostgreSQL
@app.get("/matkul", response_model=list[MatkulResponse])
def get_matkul(db: Session = Depends(get_db)):
    statement = select(Matkul).order_by(Matkul.nama.asc())
    hasil = db.scalars(statement).all()
    return hasil


# POST: Menambahkan mata kuliah ke PostgreSQL
@app.post(
    "/matkul",
    response_model=MatkulResponse,
    status_code=status.HTTP_201_CREATED
)
def create_matkul(data: MatkulCreate, db: Session = Depends(get_db)):
    existing = db.scalar(
        select(Matkul).where(Matkul.kode == data.kode)
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Kode mata kuliah sudah terdaftar"
        )

    matkul = Matkul(
        kode=data.kode,
        nama=data.nama,
        sks=data.sks,
        deskripsi=data.deskripsi
    )

    db.add(matkul)
    db.commit()
    db.refresh(matkul)

    return matkul


# PUT: Memperbarui mata kuliah berdasarkan ID
@app.put("/matkul/{matkul_id}", response_model=MatkulResponse)
def update_matkul(
    matkul_id: int,
    data: MatkulUpdate,
    db: Session = Depends(get_db)
):
    matkul = db.get(Matkul, matkul_id)

    if matkul is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mata kuliah tidak ditemukan"
        )

    existing = db.scalar(
        select(Matkul).where(
            Matkul.kode == data.kode,
            Matkul.id != matkul_id
        )
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Kode mata kuliah sudah digunakan"
        )

    matkul.kode = data.kode
    matkul.nama = data.nama
    matkul.sks = data.sks
    matkul.deskripsi = data.deskripsi

    db.commit()
    db.refresh(matkul)

    return matkul


# DELETE: Menghapus mata kuliah berdasarkan ID
@app.delete("/matkul/{matkul_id}")
def delete_matkul(
    matkul_id: int,
    db: Session = Depends(get_db)
):
    matkul = db.get(Matkul, matkul_id)

    if matkul is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mata kuliah tidak ditemukan"
        )

    db.delete(matkul)
    db.commit()

    return {"message": "Mata kuliah berhasil dihapus"}
