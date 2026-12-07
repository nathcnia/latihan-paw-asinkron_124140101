"use client"; // WAJIB ditambahkan di paling atas untuk useState/useEffect

// TODO 1.2: tampilkan 3 + (A mod 3) KartuMatkul dengan map dan key
// TODO 2: tombol Ambil mata kuliah, total SKS di atas, batas 20 + B SKS (butuh "use client")
// TODO 3: ganti array tetap dengan data dari /matkul.json (useEffect, teks memuat, pesan gagal)
import { useState, useEffect } from "react";
import KartuMatkul from "../components/KartuMatkul";

// Saya biarkan array asli milikmu di sini
const matkul = [
  { kode: "IF25-22014", nama: "Pengembangan Aplikasi Web", sks: 3 },
];

export default function Beranda() {
  // --- TAMBAHAN UNTUK BAGIAN 4 ---
  const [daftarMatkul, setDaftarMatkul] = useState([]);
  const [formData, setFormData] = useState({ kode: "", nama: "", sks: "" });
  const [errorValidasi, setErrorValidasi] = useState({});

  // Ambil data dari FastAPI
  const ambilData = async () => {
    try {
      // UBAH KE localhost AGAR TIDAK ERROR FAILED TO FETCH
      const response = await fetch("http://localhost:8000/matkul");
      const data = await response.json();
      setDaftarMatkul(data);
    } catch (error) {
      console.error("Gagal memuat data:", error);
    }
  };

  useEffect(() => {
    ambilData();
  }, []);

  // Fungsi POST + Tangkap Error 422
  const handleTambah = async (e) => {
    e.preventDefault();
    setErrorValidasi({});

    const payload = { ...formData, sks: parseInt(formData.sks) };

    // UBAH KE localhost
    const response = await fetch("http://localhost:8000/matkul", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (response.status === 201) {
      setFormData({ kode: "", nama: "", sks: "" });
      ambilData(); // Refresh data
    } else if (response.status === 422) {
      const data = await response.json();
      const errors = {};
      data.detail.forEach((err) => {
        const fieldName = err.loc[1];
        errors[fieldName] = err.msg;
      });
      setErrorValidasi(errors);
    } else if (response.status === 409) {
      alert("Kode mata kuliah sudah ada!");
    }
  };

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };
  // -------------------------------

  return (
    <main style={{ padding: "20px" }}>
      <h1>Mata kuliah</h1>

      {/* --- TAMBAHAN FORM BAGIAN 4 --- */}
      <div style={{ border: "1px solid #ccc", padding: "15px", marginBottom: "20px", maxWidth: "400px" }}>
        <h3>Tambah Mata Kuliah</h3>
        <form onSubmit={handleTambah} style={{ display: "flex", flexDirection: "column", gap: "10px" }}>
          
          <div>
            <label>Kode Matkul:</label>
            <input 
              type="text" name="kode" value={formData.kode} onChange={handleChange} 
              style={{ width: "100%", padding: "5px" }}
            />
            {/* Menampilkan Pesan Error 422 */}
            {errorValidasi.kode && <p style={{ color: "red", fontSize: "12px", margin: "5px 0 0 0" }}>{errorValidasi.kode}</p>}
          </div>

          <div>
            <label>Nama Matkul:</label>
            <input 
              type="text" name="nama" value={formData.nama} onChange={handleChange} 
              style={{ width: "100%", padding: "5px" }}
            />
            {errorValidasi.nama && <p style={{ color: "red", fontSize: "12px", margin: "5px 0 0 0" }}>{errorValidasi.nama}</p>}
          </div>

          <div>
            <label>SKS:</label>
            <input 
              type="number" name="sks" value={formData.sks} onChange={handleChange} 
              style={{ width: "100%", padding: "5px" }}
            />
            {errorValidasi.sks && <p style={{ color: "red", fontSize: "12px", margin: "5px 0 0 0" }}>{errorValidasi.sks}</p>}
          </div>

          <button type="submit" style={{ padding: "8px", backgroundColor: "blue", color: "white", border: "none", cursor: "pointer" }}>
            Simpan Data
          </button>
        </form>
      </div>

      {/* --- TAMPILAN DATA DARI FASTAPI --- */}
      <div style={{ display: "flex", flexWrap: "wrap", gap: "10px" }}>
        {daftarMatkul.length > 0 ? (
          daftarMatkul.map((item, index) => (
            <KartuMatkul key={index} kode={item.kode} nama={item.nama} sks={item.sks} />
          ))
        ) : (
          <p>Belum ada data mata kuliah.</p>
        )}
      </div>
    </main>
  );
}