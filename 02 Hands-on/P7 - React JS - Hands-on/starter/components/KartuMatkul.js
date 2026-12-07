export default function KartuMatkul({ kode, nama, sks }) {
  return (
    <article style={{ border: "1px solid #000", padding: "10px", borderRadius: "8px", width: "200px" }}>
      <h4 style={{ margin: "0 0 10px 0" }}>{nama}</h4>
      <p style={{ margin: "0" }}>Kode: {kode}</p>
      <p style={{ margin: "0" }}>SKS: {sks}</p>
    </article>
  );
}