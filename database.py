
import sqlite3

DATABASE_NAME = "stok_barang.db"


def koneksi_database():
    """Membuka koneksi ke database."""
    koneksi = sqlite3.connect(DATABASE_NAME)
    koneksi.row_factory = sqlite3.Row
    return koneksi


def buat_tabel():
    """Membuat tabel barang dan transaksi jika belum tersedia."""
    koneksi = koneksi_database()
    cursor = koneksi.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kode_barang TEXT NOT NULL UNIQUE,
            nama_barang TEXT NOT NULL,
            kategori TEXT NOT NULL,
            stok INTEGER NOT NULL DEFAULT 0,
            stok_minimum INTEGER NOT NULL DEFAULT 5,
            harga REAL NOT NULL DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            barang_id INTEGER NOT NULL,
            jenis TEXT NOT NULL,
            jumlah INTEGER NOT NULL,
            tanggal DATETIME DEFAULT CURRENT_TIMESTAMP,
            keterangan TEXT,
            FOREIGN KEY (barang_id) REFERENCES barang(id)
        )
    """)

    koneksi.commit()
    koneksi.close()


if __name__ == "__main__":
    buat_tabel()
    print("Database berhasil dibuat!")
