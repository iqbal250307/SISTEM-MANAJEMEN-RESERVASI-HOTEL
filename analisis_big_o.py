data_big_o = [
    ("Array/List", "append (tambah di akhir)", "O(1) amortized"),
    ("Array/List", "menampilkan seluruh data", "O(n)"),
    ("Linked List", "tambah_riwayat (kode saat ini)", "O(n) per penambahan"),
    ("Linked List", "menampilkan seluruh riwayat", "O(n)"),
    ("Stack", "push, pop, peek", "O(1)"),
    ("Queue", "enqueue, dequeue", "O(1)"),
    ("BST", "tambah dan cari", "O(h); rata-rata dapat O(log n), terburuk O(n)"),
    ("Hash Table", "tambah dan cari", "rata-rata O(1), terburuk O(n)"),
    ("Graph", "DFS", "O(V + E)"),
    ("Graph", "BFS pada kode saat ini", "dapat O(V^2 + E) karena list.pop(0)"),
]

print("=" * 100)
print("ANALISIS BIG-O - SISTEM MANAJEMEN RESERVASI HOTEL")
print("=" * 100)
print(f"{'Struktur Data':<18} | {'Operasi':<38} | Kompleksitas")
print("-" * 100)

for struktur, operasi, kompleksitas in data_big_o:
    print(f"{struktur:<18} | {operasi:<38} | {kompleksitas}")

print("-" * 100)
print("Keterangan:")
print("n = jumlah data, h = tinggi BST, V = jumlah simpul graph, E = jumlah sisi graph.")
print("O(1) amortized berarti rata-rata konstan untuk operasi penambahan list.")
print("Linked List tambah_riwayat menelusuri dari head ke akhir, sehingga O(n) per penambahan.")
print("Jika menambahkan n data satu per satu dengan metode tersebut, total waktunya O(n^2).")
print("BFS menggunakan list.pop(0), yang menggeser elemen antrean dan dapat menambah biaya.")
print("Untuk BFS yang lebih efisien, antrean dapat diganti dengan collections.deque.")
