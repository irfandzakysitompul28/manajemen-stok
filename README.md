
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

## Contoh Penggunaan REST API

API STOCKIFY menggunakan format JSON untuk pertukaran data.

### 1. Melihat Data Barang

Endpoint:

    GET /api/barang

Contoh respons:

    [
      {
        "id": 1,
        "kode_barang": "BRG001",
        "nama_barang": "Beras",
        "kategori": "Sembako",
        "stok": 20,
        "stok_minimum": 5,
        "harga": 15000
      }
    ]

### 2. Menambahkan Barang

Endpoint:

    POST /api/barang

Header:

    Content-Type: application/json

Contoh data yang dikirim:

    {
      "kode_barang": "BRG002",
      "nama_barang": "Minyak Goreng",
      "kategori": "Sembako",
      "stok": 10,
      "stok_minimum": 3,
      "harga": 18000
    }

### 3. Status Kode Respons

- 201: Data berhasil dibuat.
- 400: Data atau input tidak valid.
- 404: Halaman atau data tidak ditemukan.
- 500: Terjadi kesalahan pada server.

