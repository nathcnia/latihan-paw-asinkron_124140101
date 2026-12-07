
-- ============================================
-- TUGAS HANDS-ON PERTEMUAN 12
-- Nama : Nathania Calista Hutapea
-- NIM  : 124140101
-- A    : 1
-- B    : 3
-- ============================================


-- SOAL 1.1
-- Memperbarui data diri mahasiswa

UPDATE mahasiswa
SET nama = 'Nathania Calista Hutapea'
WHERE nim = '124140101';

-- Memeriksa hasil perubahan
SELECT * FROM mahasiswa
WHERE nim = '124140101';

-- Menambahkan mata kuliah keempat
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES (1, 5, 3)
ON CONFLICT DO NOTHING;

-- Memeriksa seluruh KRS semester 3
SELECT *
FROM krs
WHERE mahasiswa_id = 1
AND semester = 3;


-- SOAL 1.2
-- Menampilkan mata kuliah dengan SKS 3

SELECT *
FROM matkul
WHERE sks = 3
ORDER BY nama ASC;

-- Melihat SKS sebelum diubah
SELECT *
FROM matkul
WHERE kode = 'IF25-21099';

-- Mengubah SKS Kerja Praktik menjadi 4
UPDATE matkul
SET sks = 4
WHERE kode = 'IF25-21099';

-- Melihat SKS setelah diubah
SELECT *
FROM matkul
WHERE kode = 'IF25-21099';


-- SOAL 2.1
-- Menampilkan KRS lengkap semester 3

SELECT
    mahasiswa.nama AS nama_mahasiswa,
    matkul.nama AS nama_matkul,
    matkul.sks
FROM mahasiswa
JOIN krs
    ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul
    ON krs.matkul_id = matkul.id
WHERE krs.semester = 3
ORDER BY mahasiswa.nama ASC;


-- SOAL 2.2
-- Rekap total SKS setiap mahasiswa

SELECT
    mahasiswa.nama AS nama_mahasiswa,
    SUM(matkul.sks) AS total_sks
FROM mahasiswa
JOIN krs
    ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul
    ON krs.matkul_id = matkul.id
GROUP BY mahasiswa.id, mahasiswa.nama
HAVING SUM(matkul.sks) > 9
ORDER BY total_sks DESC;
