
# STOCKIFY – Sistem Manajemen Stok Barang

STOCKIFY merupakan aplikasi manajemen stok barang berbasis web yang dibuat menggunakan Python dan Flask. Aplikasi ini membantu pengguna dalam mengelola data barang, mencatat transaksi barang masuk dan keluar, serta memantau kondisi stok.

## Fitur Utama

- Dashboard informasi stok barang.
- Menambahkan dan melihat data barang.
- Mencatat transaksi barang masuk.
- Mencatat transaksi barang keluar.
- Memperbarui stok secara otomatis.
- Peringatan stok menipis.
- REST API dengan format JSON.

## Teknologi yang Digunakan

- Python 3.12
- Flask
- SQLite
- HTML dan CSS
- Bootstrap
- REST API
- Docker
- Git dan GitHub

## Menjalankan Aplikasi Secara Lokal

1. Buat virtual environment.
2. Aktifkan virtual environment.
3. Instal dependensi:

   pip install -r requirements.txt

4. Jalankan aplikasi:

   python app.py

5. Buka browser:

   http://127.0.0.1:5000

## Menjalankan dengan Docker

Membuat Docker image:

    docker build -t manajemen-stok .

Menjalankan container:

    docker run -d --name stok-app -p 5000:5000 manajemen-stok

Akses aplikasi melalui:

    http://127.0.0.1:5000

## REST API

Endpoint:

    GET  /api/barang
    POST /api/barang

API menggunakan format JSON untuk pertukaran data.

## Pengembang

Nama: M. Irfan Nur Dzaky

Program: Sistem Informasi
