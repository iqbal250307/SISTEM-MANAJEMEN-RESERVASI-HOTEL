from tamu import Tamu, KelolaTamu
from kamar import Kamar, KelolaKamar
from reservasi import Reservasi, KelolaReservasi
from linked_list import LinkedListRiwayat
from stack import StackAktivitas
from antrean import QueueCheckIn
from bst import BinarySearchTree
from hash_table import HashTableTamu
from graph import GraphHotel


data_tamu = KelolaTamu()
data_kamar = KelolaKamar()
data_reservasi = KelolaReservasi()

riwayat = LinkedListRiwayat()
aktivitas = StackAktivitas()
antrean = QueueCheckIn()
pohon_kamar = BinarySearchTree()
hash_tamu = HashTableTamu()
hotel = GraphHotel()


def menu_tamu():
    print("\n=== KELOLA DATA TAMU ===")
    print("1. Tambah tamu")
    print("2. Tampilkan tamu")
    print("3. Cari tamu")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        id_tamu = input("ID Tamu: ")
        nama = input("Nama: ")
        kontak = input("Kontak: ")

        tamu = Tamu(id_tamu, nama, kontak)
        data_tamu.tambah_tamu(tamu)
        hash_tamu.tambah(id_tamu, tamu)

    elif pilihan == "2":
        data_tamu.tampilkan_semua()

    elif pilihan == "3":
        id_tamu = input("Masukkan ID Tamu: ")
        hasil = hash_tamu.cari(id_tamu)

        if hasil:
            hasil.tampilkan_data()
        else:
            print("Tamu tidak ditemukan.")


def menu_kamar():
    print("\n=== KELOLA DATA KAMAR ===")
    print("1. Tambah kamar")
    print("2. Tampilkan kamar")
    print("3. Cari kamar")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        id_kamar = int(input("ID Kamar: "))
        tipe = input("Tipe kamar: ")
        harga = int(input("Harga: "))

        kamar = Kamar(id_kamar, tipe, harga)
        data_kamar.tambah_kamar(kamar)
        pohon_kamar.tambah(id_kamar, kamar)

    elif pilihan == "2":
        data_kamar.tampilkan_semua()

    elif pilihan == "3":
        id_kamar = int(input("ID Kamar: "))
        hasil = pohon_kamar.cari(id_kamar)

        if hasil:
            hasil.tampilkan_data()
        else:
            print("Kamar tidak ditemukan.")


def menu_reservasi():
    print("\n=== KELOLA RESERVASI ===")

    id_reservasi = input("ID Reservasi: ")
    id_tamu = input("ID Tamu: ")
    id_kamar = input("ID Kamar: ")
    check_in = input("Tanggal check-in: ")
    check_out = input("Tanggal check-out: ")

    reservasi = Reservasi(
        id_reservasi, id_tamu, id_kamar,
        check_in, check_out
    )

    data_reservasi.tambah_reservasi(reservasi)
    riwayat.tambah_riwayat(id_reservasi)
    aktivitas.push("Reservasi dibuat: " + id_reservasi)


def menu_antrean():
    print("\n=== ANTREAN CHECK-IN ===")
    print("1. Tambah antrean")
    print("2. Proses antrean")
    print("3. Tampilkan antrean")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        nama = input("Nama tamu: ")
        antrean.enqueue(nama)

    elif pilihan == "2":
        antrean.dequeue()

    elif pilihan == "3":
        antrean.tampilkan_antrean()


def menu_aktivitas():
    print("\n=== RIWAYAT AKTIVITAS ===")
    print("1. Tampilkan riwayat")
    print("2. Lihat aktivitas terbaru")
    print("3. Hapus aktivitas terbaru")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        aktivitas.tampilkan()
    elif pilihan == "2":
        aktivitas.peek()
    elif pilihan == "3":
        aktivitas.pop()


def menu_graph():
    print("\n=== AREA HOTEL ===")
    print("1. Tambah jalur")
    print("2. Tampilkan area")
    print("3. BFS")
    print("4. DFS")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        area1 = input("Area pertama: ")
        area2 = input("Area kedua: ")
        hotel.tambah_jalur(area1, area2)
    elif pilihan == "2":
        hotel.tampilkan_graph()
    elif pilihan == "3":
        hotel.bfs(input("Mulai dari area: "))
    elif pilihan == "4":
        hotel.dfs(input("Mulai dari area: "))


def main():
    while True:
        print("\n" + "=" * 45)
        print(" SISTEM MANAJEMEN RESERVASI HOTEL")
        print("=" * 45)
        print("1. Data Tamu")
        print("2. Data Kamar")
        print("3. Reservasi")
        print("4. Antrean Check-in")
        print("5. Riwayat Aktivitas")
        print("6. Riwayat Reservasi")
        print("7. Area Hotel")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            menu_tamu()
        elif pilihan == "2":
            menu_kamar()
        elif pilihan == "3":
            menu_reservasi()
        elif pilihan == "4":
            menu_antrean()
        elif pilihan == "5":
            menu_aktivitas()
        elif pilihan == "6":
            riwayat.tampilkan_riwayat()
        elif pilihan == "7":
            menu_graph()
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()