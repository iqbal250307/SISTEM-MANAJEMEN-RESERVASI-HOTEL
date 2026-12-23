class StackAktivitas:
    def __init__(self):
        self.data = []

    def push(self, aktivitas):
        self.data.append(aktivitas)
        print("Aktivitas berhasil dicatat.")

    def pop(self):
        if self.is_empty():
            print("Belum ada aktivitas.")
            return

        aktivitas = self.data.pop()
        print("Aktivitas terakhir dihapus:", aktivitas)

    def peek(self):
        if self.is_empty():
            print("Belum ada aktivitas.")
            return

        print("Aktivitas terbaru:", self.data[-1])

    def tampilkan(self):
        if self.is_empty():
            print("Riwayat aktivitas masih kosong.")
            return

        print("\nRiwayat Aktivitas (Terbaru ke Terlama):")
        for aktivitas in reversed(self.data):
            print("-", aktivitas)

    def is_empty(self):
        return len(self.data) == 0