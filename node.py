#node.py-class node 
class Node:

    #class node sebagai elemen dasar dan juga yang paling penting 
    #dari linked list, queue, dan stack
    #setiap node menyimpan data pesanan dan pointer ke node berikutnya

    def __init__(self, data):
        self.data = data    # Menyimpan data pesanan
        self.next = None    # Pointer ke node berikutnya
