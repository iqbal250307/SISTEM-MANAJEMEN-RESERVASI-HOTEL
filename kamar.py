class Kamar:
    def __init__(self, id_kamar, tipe, harga, status="Tersedia"):
        self.id_kamar = id_kamar
        self.tipe = tipe
        self.harga = harga
        self.status = status

    def tampilkan_data(self):
        print(f"ID Kamar : {self.id_kamar}")
        print(f"Tipe     : {self.tipe}")
        print(f"Harga    : Rp{self.harga:,}")
        print(f"Status   : {self.status}")


class KelolaKamar:
    def __init__(self):
        self.data_kamar = []

    def tambah_kamar(self, kamar):
        self.data_kamar.append(kamar)
        print("Data kamar berhasil ditambahkan.")

    def tampilkan_semua(self):
        if not self.data_kamar:
            print("Belum ada data kamar.")
            return

        for kamar in self.data_kamar:
            print("--------------------")
            kamar.tampilkan_data()