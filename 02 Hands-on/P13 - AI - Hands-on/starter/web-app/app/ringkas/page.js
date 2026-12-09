"use client";
import { useRef, useState } from "react";

const API = "http://localhost:8000";

// gaya bersama untuk kolom isian dan tombol (hanya tampilan)
const garis = { border: "1px solid #888", borderRadius: 6, padding: 8 };
const tombol = { ...garis, padding: "6px 14px", cursor: "pointer" };

export default function RingkasPage() {
  const [teks, setTeks] = useState("");
  const [status, setStatus] = useState("idle"); // idle | loading | done | error
  const [poin, setPoin] = useState([]);
  const [kategori, setKategori] = useState("");
  const [pesan, setPesan] = useState("");
  const controllerRef = useRef(null);

  async function ringkas() {
    const controller = new AbortController();
    controllerRef.current = controller;
    setStatus("loading");
    setPesan("");
    try {
      const res = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });
      if (res.status === 422) throw new Error("Teks harus 50 sampai 4100 karakter.");
      if (res.status === 502) throw new Error("Layanan AI sedang bermasalah. Coba lagi nanti.");
      if (!res.ok) throw new Error(`Terjadi kesalahan (${res.status}).`);
      const data = await res.json();
      setPoin(data.poin);
      setKategori(data.kategori);
      setStatus("done");
    } catch (err) {
      if (err.name === "AbortError") {
        setStatus("idle");
        setPesan("Permintaan dibatalkan.");
        return;
      }
      setStatus("error");
      setPesan(
        err instanceof TypeError
          ? "Tidak dapat terhubung ke server. Pastikan server menyala, lalu coba lagi."
          : err.message
      );
    } finally {
      controllerRef.current = null;
    }
  }

  function batal() {
    controllerRef.current?.abort();
  }

  function ubahPoin(i, nilai) {
    setPoin((lama) => lama.map((p, idx) => (idx === i ? nilai : p)));
  }

  return (
    <main style={{ width: "100%", maxWidth: 640, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>Ringkas Pengumuman</h1>
      <textarea
        rows={8}
        style={{ ...garis, width: "100%" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Tempel teks pengumuman (minimal 50 karakter)"
        disabled={status === "loading"}
      />
      <div style={{ marginTop: 8 }}>
        <button onClick={ringkas} disabled={status === "loading"} style={tombol}>
          Ringkas
        </button>
        {status === "loading" && (
          <button onClick={batal} style={{ ...tombol, marginLeft: 8 }}>
            Batal
          </button>
        )}
      </div>

      {status === "loading" && <p>Sedang meringkas...</p>}
      {pesan && <p role="alert">{pesan}</p>}

      {status === "done" && (
        <section>
          <p><em>Dibuat oleh AI, periksa dan sunting sebelum dipakai.</em></p>
          <p>Kategori: <strong>{kategori}</strong></p>
          {poin.map((p, i) => (
            <input
              key={i}
              style={{ ...garis, display: "block", width: "100%", marginBottom: 8 }}
              value={p}
              onChange={(e) => ubahPoin(i, e.target.value)}
            />
          ))}
        </section>
      )}
    </main>
  );
}