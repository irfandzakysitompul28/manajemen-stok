from models import Barang, TransaksiMasuk, TransaksiKeluar
from flask import Flask, render_template, request, redirect, url_for, jsonify
from database import koneksi_database, buat_tabel
import sqlite3

app = Flask(__name__)

# Membuat database dan tabel saat aplikasi dijalankan
buat_tabel()


# ==============================
# HALAMAN UTAMA
# ==============================

@app.route("/")
def index():
    koneksi = koneksi_database()
    cursor = koneksi.cursor()

    total_barang = cursor.execute(
        "SELECT COUNT(*) FROM barang"
    ).fetchone()[0]

    total_stok = cursor.execute(
        "SELECT COALESCE(SUM(stok), 0) FROM barang"
    ).fetchone()[0]

    stok_menipis = cursor.execute(
        "SELECT COUNT(*) FROM barang WHERE stok <= stok_minimum"
    ).fetchone()[0]

    transaksi = cursor.execute("""
        SELECT transaksi.*, barang.nama_barang
        FROM transaksi
        JOIN barang ON transaksi.barang_id = barang.id
        ORDER BY transaksi.tanggal DESC
        LIMIT 5
    """).fetchall()

    koneksi.close()

    return render_template(
        "index.html",
        total_barang=total_barang,
        total_stok=total_stok,
        stok_menipis=stok_menipis,
        transaksi=transaksi
    )


# ==============================
# HALAMAN DATA BARANG
# ==============================

@app.route("/barang")
def barang():
    koneksi = koneksi_database()
    data_barang = koneksi.execute(
        "SELECT * FROM barang ORDER BY id DESC"
    ).fetchall()
    koneksi.close()

    return render_template("barang.html", barang=data_barang)


# ==============================
# TAMBAH BARANG
# ==============================

@app.route("/barang/tambah", methods=["POST"])
def tambah_barang():
    kode = request.form.get("kode_barang", "").strip()
    nama = request.form.get("nama_barang", "").strip()
    kategori = request.form.get("kategori", "").strip()

    try:
        stok = int(request.form.get("stok", 0))
        stok_minimum = int(request.form.get("stok_minimum", 5))
        harga = float(request.form.get("harga", 0))

        if not kode or not nama or not kategori:
            raise ValueError("Data barang wajib diisi.")

        if stok < 0 or stok_minimum < 0 or harga < 0:
            raise ValueError("Stok dan harga tidak boleh negatif.")

        koneksi = koneksi_database()
        koneksi.execute("""
            INSERT INTO barang
            (kode_barang, nama_barang, kategori, stok, stok_minimum, harga)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (kode, nama, kategori, stok, stok_minimum, harga))
        koneksi.commit()
        koneksi.close()

        return redirect(url_for("barang"))

    except ValueError as error:
        return str(error), 400

    except sqlite3.IntegrityError:
        return "Kode barang sudah digunakan.", 400


# ==============================
# REST API - MELIHAT DATA BARANG
# ==============================

@app.route("/api/barang", methods=["GET"])
def api_daftar_barang():
    koneksi = koneksi_database()
    data = koneksi.execute(
        "SELECT * FROM barang ORDER BY id DESC"
    ).fetchall()
    koneksi.close()

    return jsonify([dict(item) for item in data]), 200


# ==============================
# REST API - MENAMBAH DATA BARANG
# ==============================

@app.route("/api/barang", methods=["POST"])
def api_tambah_barang():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Data JSON tidak valid."
        }), 400

    kode = str(data.get("kode_barang", "")).strip()
    nama = str(data.get("nama_barang", "")).strip()
    kategori = str(data.get("kategori", "")).strip()

    if not kode or not nama or not kategori:
        return jsonify({
            "error": "Kode, nama, dan kategori barang wajib diisi."
        }), 400

    try:
        stok = int(data.get("stok", 0))
        stok_minimum = int(data.get("stok_minimum", 5))
        harga = float(data.get("harga", 0))

        if stok < 0 or stok_minimum < 0 or harga < 0:
            return jsonify({
                "error": "Stok dan harga tidak boleh negatif."
            }), 400

        koneksi = koneksi_database()
        cursor = koneksi.execute("""
            INSERT INTO barang
            (kode_barang, nama_barang, kategori, stok, stok_minimum, harga)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (kode, nama, kategori, stok, stok_minimum, harga))

        koneksi.commit()
        barang_id = cursor.lastrowid
        koneksi.close()

        return jsonify({
            "pesan": "Barang berhasil ditambahkan.",
            "id": barang_id
        }), 201

    except (ValueError, TypeError):
        return jsonify({
            "error": "Stok, stok minimum, dan harga harus berupa angka yang valid."
        }), 400

    except sqlite3.IntegrityError:
        return jsonify({
            "error": "Kode barang sudah digunakan."
        }), 400

    except sqlite3.Error:
        return jsonify({
            "error": "Terjadi kesalahan pada database."
        }), 500


# ==============================
# HALAMAN TRANSAKSI
# ==============================

@app.route("/transaksi")
def halaman_transaksi():
    koneksi = koneksi_database()

    daftar_barang = koneksi.execute(
        "SELECT * FROM barang ORDER BY nama_barang"
    ).fetchall()

    riwayat = koneksi.execute("""
        SELECT transaksi.*, barang.nama_barang, barang.kode_barang
        FROM transaksi
        JOIN barang ON transaksi.barang_id = barang.id
        ORDER BY transaksi.tanggal DESC
    """).fetchall()

    koneksi.close()

    return render_template(
        "transaksi.html",
        barang=daftar_barang,
        transaksi=riwayat
    )


# ==============================
# MENAMBAH TRANSAKSI
# ==============================


@app.route("/transaksi/tambah", methods=["POST"])
def tambah_transaksi():
    koneksi = None

    try:
        barang_id = int(request.form.get("barang_id", 0))
        jenis = request.form.get("jenis", "").strip()
        jumlah = int(request.form.get("jumlah", 0))
        keterangan = request.form.get("keterangan", "").strip()

        if jenis not in ["masuk", "keluar"]:
            return "Jenis transaksi tidak valid.", 400

        if jumlah <= 0:
            return "Jumlah transaksi harus lebih dari nol.", 400

        koneksi = koneksi_database()

        barang = koneksi.execute(
            "SELECT * FROM barang WHERE id = ?",
            (barang_id,)
        ).fetchone()

        if barang is None:
            return "Barang tidak ditemukan.", 404

        # Menggunakan konsep OOP
        stok_sekarang = barang["stok"]
        objek_barang = Barang(stok_sekarang)

        if jenis == "masuk":
            transaksi = TransaksiMasuk(objek_barang, jumlah)
        else:
            transaksi = TransaksiKeluar(objek_barang, jumlah)

        stok_baru = transaksi.proses()

        # Memperbarui stok barang
        koneksi.execute(
            "UPDATE barang SET stok = ? WHERE id = ?",
            (stok_baru, barang_id)
        )

        # Menyimpan riwayat transaksi
        koneksi.execute("""
            INSERT INTO transaksi
            (barang_id, jenis, jumlah, keterangan)
            VALUES (?, ?, ?, ?)
        """, (barang_id, jenis, jumlah, keterangan))

        koneksi.commit()

        return redirect(url_for("halaman_transaksi"))

    except (ValueError, TypeError) as error:
        return str(error), 400

    except sqlite3.Error:
        return "Terjadi kesalahan pada database.", 500

    finally:
        if koneksi is not None:
            koneksi.close()

# ==============================
# PENANGANAN ERROR
# ==============================

@app.errorhandler(404)
def halaman_tidak_ditemukan(error):
    return jsonify({
        "error": "Halaman atau data tidak ditemukan."
    }), 404


@app.errorhandler(500)
def kesalahan_server(error):
    return jsonify({
        "error": "Terjadi kesalahan pada server."
    }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
