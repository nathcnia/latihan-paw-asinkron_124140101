from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)
@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 6):
    hasil = DATA

    if sks is not None:
        hasil = [matkul for matkul in hasil if matkul["sks"] == sks]

    return hasil[:batas]

# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for matkul in DATA:
        if matkul["kode"] == kode:
            return matkul

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)

class MatkulIn(BaseModel):
    kode: str = Field(min_length=3, max_length=20) # DIUBAH: Hanya min_length yang disesuaikan agar kode pendek bisa diuji
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(matkul: MatkulIn):
    for data in DATA:
        if data["kode"] == matkul.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah ada"
            )

    data_baru = matkul.model_dump()
    DATA.append(data_baru)

    return data_baru


# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)

@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, matkul: MatkulIn):
    for i, data in enumerate(DATA):
        if data["kode"] == kode:
            if matkul.kode != kode and any(
                item["kode"] == matkul.kode for item in DATA
            ):
                raise HTTPException(
                    status_code=409,
                    detail="Kode mata kuliah sudah ada"
                )

            DATA[i] = matkul.model_dump()
            return DATA[i]

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, data in enumerate(DATA):
        if data["kode"] == kode:
            DATA.pop(i)
            return

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
# Konfigurasi CORS sudah dipasang di bagian atas file.