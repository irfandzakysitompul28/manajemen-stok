
import unittest
from models import Barang, TransaksiMasuk, TransaksiKeluar


class TestTransaksiBarang(unittest.TestCase):

    def test_transaksi_masuk(self):
        barang = Barang(20)
        transaksi = TransaksiMasuk(barang, 10)

        self.assertEqual(transaksi.proses(), 30)

    def test_transaksi_keluar(self):
        barang = Barang(20)
        transaksi = TransaksiKeluar(barang, 5)

        self.assertEqual(transaksi.proses(), 15)

    def test_stok_tidak_mencukupi(self):
        barang = Barang(5)
        transaksi = TransaksiKeluar(barang, 10)

        with self.assertRaises(ValueError):
            transaksi.proses()

    def test_jumlah_nol_ditolak(self):
        barang = Barang(20)
        transaksi = TransaksiMasuk(barang, 0)

        with self.assertRaises(ValueError):
            transaksi.proses()


if __name__ == "__main__":
    unittest.main()
