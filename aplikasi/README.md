## Aplikasi (folder aplikasi)
Nginx → API Flask → PostgreSQL

Sebelum dijalankan, ganti GANTI_PASSWORD di compose.yaml
dan api/app.py dengan password yang sama.

Buat tabel contoh setelah container berjalan:
CREATE TABLE produk (id SERIAL PRIMARY KEY, nama TEXT);
INSERT INTO produk (nama) VALUES ('Kopi'), ('Teh');
