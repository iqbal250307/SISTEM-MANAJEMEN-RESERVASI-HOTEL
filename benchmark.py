import time
import statistics
import contextlib
import io

from tamu import Tamu
from kamar import Kamar
from linked_list import LinkedListRiwayat
from stack import StackAktivitas
from antrean import QueueCheckIn
from bst import BinarySearchTree
from hash_table import HashTableTamu
from graph import GraphHotel


UKURAN_DATA = [100, 1000, 10000]
ULANGAN = 3


def ukur_median(fungsi):
    hasil = []
    for _ in range(ULANGAN):
        awal = time.perf_counter()
        fungsi()
        akhir = time.perf_counter()
        hasil.append((akhir - awal) * 1000)
    return statistics.median(hasil)


def urutan_seimbang(n):
    
    hasil = []

    def bagi(kiri, kanan):
        if kiri > kanan:
            return
        tengah = (kiri + kanan) // 2
        hasil.append(tengah)
        bagi(kiri, tengah - 1)
        bagi(tengah + 1, kanan)

    bagi(1, n)
    return hasil


def buat_data_tamu(n):
    return [Tamu(str(i), f"Tamu {i}", f"08{i:09d}") for i in range(n)]


def tes_array(n):
    def proses():
        data = []
        for i in range(n):
            data.append(i)
    return ukur_median(proses)


def tes_linked_list(n):
    def proses():
        struktur = LinkedListRiwayat()
        for i in range(n):
            struktur.tambah_riwayat(i)
    return ukur_median(proses)


def tes_stack(n):
    def proses():
        struktur = StackAktivitas()
        with contextlib.redirect_stdout(io.StringIO()):
            for i in range(n):
                struktur.push(i)
    return ukur_median(proses)


def tes_queue(n):
    def proses():
        struktur = QueueCheckIn()
        with contextlib.redirect_stdout(io.StringIO()):
            for i in range(n):
                struktur.enqueue(i)
    return ukur_median(proses)


def tes_bst(n):
    urutan = urutan_seimbang(n)

    def proses():
        struktur = BinarySearchTree()
        for nomor in urutan:
            struktur.tambah(nomor, f"Kamar {nomor}")
    return ukur_median(proses)


def tes_hash(n):
    def proses():
        struktur = HashTableTamu(ukuran=max(10, n * 2))
        for i in range(n):
            struktur.tambah(str(i), f"Tamu {i}")
    # Menekan keluaran print dari metode tambah().
    def proses_senyap():
        with contextlib.redirect_stdout(io.StringIO()):
            proses()
    return ukur_median(proses_senyap)


def tes_graph(n, metode):
    def proses():
        struktur = GraphHotel()
        for i in range(n - 1):
            struktur.tambah_jalur(f"A{i}", f"A{i+1}")
        with contextlib.redirect_stdout(io.StringIO()):
            if metode == "BFS":
                struktur.bfs("A0")
            else:
                struktur.dfs("A0")
    return ukur_median(proses)


def tes_cari_bst(n):
    struktur = BinarySearchTree()
    for nomor in urutan_seimbang(n):
        struktur.tambah(nomor, f"Kamar {nomor}")
    return ukur_median(lambda: struktur.cari(n))


def tes_cari_hash(n):
    struktur = HashTableTamu(ukuran=max(10, n * 2))
    with contextlib.redirect_stdout(io.StringIO()):
        for i in range(n):
            struktur.tambah(str(i), f"Tamu {i}")
    return ukur_median(lambda: struktur.cari(str(n - 1)))


def main():
    print("=" * 94)
    print("BENCHMARK SISTEM MANAJEMEN RESERVASI HOTEL")
    print("Median dari", ULANGAN, "kali pengujian | Satuan: milidetik (ms)")
    print("=" * 94)
    print(
        f"{'Data':>7} | {'Array':>10} | {'LinkedList':>12} | "
        f"{'Stack':>10} | {'Queue':>10} | {'BST':>10} | {'Hash':>10} | "
        f"{'Graph BFS':>10} | {'Graph DFS':>10}"
    )
    print("-" * 112)

    for n in UKURAN_DATA:
        nilai = [
            tes_array(n),
            tes_linked_list(n),
            tes_stack(n),
            tes_queue(n),
            tes_bst(n),
            tes_hash(n),
            tes_graph(n, "BFS"),
            tes_graph(n, "DFS"),
        ]
        print(
            f"{n:>7} | " + " | ".join(f"{x:>10.3f}" for x in nilai)
        )
        print(
            f"  Pencarian BST ({n} data): {tes_cari_bst(n):.3f} ms"
            f" | Pencarian Hash: {tes_cari_hash(n):.3f} ms"
        )

    print("-" * 112)
    print("Catatan: hasil dapat berbeda menurut spesifikasi komputer dan kondisi program.")
    print("Benchmark ini mengukur waktu pembuatan struktur, penelusuran graph,")
    print("serta pencarian BST dan Hash. Waktu bukan ukuran Big-O secara langsung.")


if __name__ == "__main__":
    main()
