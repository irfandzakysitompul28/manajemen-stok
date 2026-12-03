
# ==============================
# CLASS BARANG
# Encapsulation
# ==============================

class Barang:
    def __init__(self, stok):
        self.__stok = stok

    @property
    def stok(self):
        return self.__stok

    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari nol.")

        self.__stok += jumlah

    def kurangi_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari nol.")

        if jumlah > self.__stok:
            raise ValueError("Stok tidak mencukupi.")

        self.__stok -= jumlah


# ==============================
# CLASS TRANSAKSI
# Inheritance dan Polymorphism
# ==============================

class Transaksi:
    def __init__(self, barang, jumlah):
        self.barang = barang
        self.jumlah = jumlah

    def proses(self):
        raise NotImplementedError(
            "Metode proses harus diterapkan."
        )


class TransaksiMasuk(Transaksi):
    def proses(self):
        self.barang.tambah_stok(self.jumlah)
        return self.barang.stok


class TransaksiKeluar(Transaksi):
    def proses(self):
        self.barang.kurangi_stok(self.jumlah)
        return self.barang.stok
