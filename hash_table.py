class HashTableTamu:
    def __init__(self, ukuran=10):
        self.ukuran = ukuran
        self.tabel = [[] for _ in range(ukuran)]

    def fungsi_hash(self, id_tamu):
        return hash(id_tamu) % self.ukuran

    def tambah(self, id_tamu, data):
        indeks = self.fungsi_hash(id_tamu)

        for item in self.tabel[indeks]:
            if item[0] == id_tamu:
                print("ID tamu sudah terdaftar.")
                return

        self.tabel[indeks].append((id_tamu, data))
        print("Data tamu berhasil disimpan.")

    def cari(self, id_tamu):
        indeks = self.fungsi_hash(id_tamu)

        for item in self.tabel[indeks]:
            if item[0] == id_tamu:
                return item[1]

        return None