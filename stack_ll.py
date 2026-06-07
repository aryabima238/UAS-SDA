#stack_ll.py-class stack 
#berbasis linked list (LIFO)lastin first out

from node import Node

class Stack:
    #implementasi stack atau tumpukkan menggunakan linkedlist
    #prinsip LIFO last in first out
    #riwayat pesanan terakhir yang selesai dibatalkan terlebih daahulu

    def __init__(self):
        self.top = None     #node paling atas pesanan terakhir selesai
        self.size = 0     #jumlah riwayat pesanan

    def is_empty(self):
        #ngecek apakah stack kosong
        return self.top is None

    def push(self, data):
        #tambahkan pesanan selesai ke atas stack
        #parameter data dictionariy berisi pesanan yang sudah diproses

        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        #ambil dan menghapus pesanan teratas dari stack.
        #return data pesanan terakhir yang selesai atau None jika kosong
       
        if self.is_empty():
            return None
        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data

    def peek(self):
        #Melihat pesanan teratas tanpa menghapusnya
        if self.is_empty():
            return None
        return self.top.data

    def get_all(self):
    #Mengambil semua riwayat pesanan sebagai list urutan dari atas
        result = []
        current = self.top
        while current:
            result.append(current.data)
            current = current.next
        return result

    def get_size(self):
        #Mengembalikan jumlah riwayat pesanan
        return self.size

    def clear(self):
        #menghapus seluruh isi stack sekaligus reset ke kondisi awal
        self.top  = None
        self.size = 0
