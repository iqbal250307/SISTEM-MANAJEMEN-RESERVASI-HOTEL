class GraphHotel:
    def __init__(self):
        self.adjacency_list = {}

    def tambah_area(self, area):
        if area not in self.adjacency_list:
            self.adjacency_list[area] = []

    def tambah_jalur(self, area1, area2):
        self.tambah_area(area1)
        self.tambah_area(area2)

        if area2 not in self.adjacency_list[area1]:
            self.adjacency_list[area1].append(area2)

        if area1 not in self.adjacency_list[area2]:
            self.adjacency_list[area2].append(area1)

    def tampilkan_graph(self):
        for area, tetangga in self.adjacency_list.items():
            print(f"{area} terhubung dengan: {tetangga}")

    def bfs(self, mulai):
        if mulai not in self.adjacency_list:
            print("Area tidak ditemukan.")
            return

        dikunjungi = {mulai}
        antrean = [mulai]

        print("Penelusuran BFS:")

        while antrean:
            area = antrean.pop(0)
            print(area)

            for tetangga in self.adjacency_list[area]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrean.append(tetangga)

    def dfs(self, mulai):
        if mulai not in self.adjacency_list:
            print("Area tidak ditemukan.")
            return

        dikunjungi = set()
        tumpukan = [mulai]

        print("Penelusuran DFS:")

        while tumpukan:
            area = tumpukan.pop()

            if area not in dikunjungi:
                dikunjungi.add(area)
                print(area)

                for tetangga in reversed(self.adjacency_list[area]):
                    if tetangga not in dikunjungi:
                        tumpukan.append(tetangga)