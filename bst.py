class NodeBST:
    def __init__(self, id_kamar, data):
        self.id_kamar = id_kamar
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def tambah(self, id_kamar, data):
        node_baru = NodeBST(id_kamar, data)

        if self.root is None:
            self.root = node_baru
            return

        sekarang = self.root

        while True:
            if id_kamar < sekarang.id_kamar:
                if sekarang.left is None:
                    sekarang.left = node_baru
                    return
                sekarang = sekarang.left

            elif id_kamar > sekarang.id_kamar:
                if sekarang.right is None:
                    sekarang.right = node_baru
                    return
                sekarang = sekarang.right

            else:
                print("ID kamar sudah terdaftar.")
                return

    def cari(self, id_kamar):
        sekarang = self.root

        while sekarang is not None:
            if id_kamar == sekarang.id_kamar:
                return sekarang.data
            elif id_kamar < sekarang.id_kamar:
                sekarang = sekarang.left
            else:
                sekarang = sekarang.right

        return None

    def tampilkan_urut(self, node=None):
        if self.root is None:
            print("Data kamar masih kosong.")
            return

        if node is None:
            node = self.root

        if node.left is not None:
            self.tampilkan_urut(node.left)

        print(node.id_kamar, "-", node.data)

        if node.right is not None:
            self.tampilkan_urut(node.right)