class Tamu:
    def __init__(self, id_tamu, nama, kontak):
        self.id_tamu = id_tamu
        self.nama = nama
        self.kontak = kontak

    def tampilkan_data(self):
        print(f"ID Tamu : {self.id_tamu}")
        print(f"Nama    : {self.nama}")
        print(f"Kontak  : {self.kontak}")


class KelolaTamu:
    def __init__(self):
        self.data_tamu = []

    def tambah_tamu(self, tamu):
        self.data_tamu.append(tamu)
        print("Data tamu berhasil ditambahkan.")

    def tampilkan_semua(self):
        if not self.data_tamu:
            print("Belum ada data tamu.")
            return

        for tamu in self.data_tamu:
            print("--------------------")
            tamu.tampilkan_data()