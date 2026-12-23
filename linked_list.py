class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListRiwayat:
    def __init__(self):
        self.head = None

    def tambah_riwayat(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
            return

        sekarang = self.head

        while sekarang.next is not None:
            sekarang = sekarang.next

        sekarang.next = node_baru

    def tampilkan_riwayat(self):
        if self.head is None:
            print("Riwayat reservasi masih kosong.")
            return

        sekarang = self.head
        nomor = 1

        while sekarang is not None:
            print(f"{nomor}. {sekarang.data}")
            sekarang = sekarang.next
            nomor += 1