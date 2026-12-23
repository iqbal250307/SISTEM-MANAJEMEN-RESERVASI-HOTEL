class NodeAntrean:
    def __init__(self, data):
        self.data = data
        self.next = None


class QueueCheckIn:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, tamu):
        node_baru = NodeAntrean(tamu)

        if self.rear is None:
            self.front = node_baru
            self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru

        print("Tamu berhasil masuk antrean.")

    def dequeue(self):
        if self.front is None:
            print("Antrean masih kosong.")
            return

        tamu = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        print("Tamu diproses:", tamu)

    def tampilkan_antrean(self):
        if self.front is None:
            print("Antrean check-in kosong.")
            return

        sekarang = self.front
        nomor = 1

        print("\nDAFTAR ANTREAN CHECK-IN")

        while sekarang is not None:
            print(f"{nomor}. {sekarang.data}")
            sekarang = sekarang.next
            nomor += 1