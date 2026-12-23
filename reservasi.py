class Reservasi:
    def __init__(self, id_reservasi, id_tamu, id_kamar,
                 check_in, check_out):
        self.id_reservasi = id_reservasi
        self.id_tamu = id_tamu
        self.id_kamar = id_kamar
        self.check_in = check_in
        self.check_out = check_out
        self.status = "Aktif"

    def tampilkan_data(self):
        print(f"ID Reservasi : {self.id_reservasi}")
        print(f"ID Tamu      : {self.id_tamu}")
        print(f"ID Kamar     : {self.id_kamar}")
        print(f"Check-in     : {self.check_in}")
        print(f"Check-out    : {self.check_out}")
        print(f"Status       : {self.status}")


class KelolaReservasi:
    def __init__(self):
        self.data_reservasi = []

    def tambah_reservasi(self, reservasi):
        self.data_reservasi.append(reservasi)
        print("Reservasi berhasil ditambahkan.")

    def tampilkan_semua(self):
        if not self.data_reservasi:
            print("Belum ada data reservasi.")
            return

        for reservasi in self.data_reservasi:
            print("------------------------")
            reservasi.tampilkan_data()