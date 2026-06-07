#queue_ll.py- class queue berbasis linked list 
#prinsip first in first out(FIFO)
from node import Node

class Queue:
   #implementasi queue atau antrian menggunakan linked list    
   #mengunakan prinsip FIFO = pesanan yang pertama masuk akan pertama diproses
    def __init__(self):
        self.head = None     #Node terdepan yg akan diproses duluan
        self.tail = None   #Node terbelakang tempat masuk pesanan baru
        self.size = 0    #Jumlah pesanan dalam antrian

    def is_empty(self):
        #mengecek apakah antrian kosong
        return self.head is None

    def enqueue(self, data):

       #tambah pesanan baru ke belakang antrian
       #parameter=data dictionary berisi info pesanan
    
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def dequeue(self):
        #mengambil dan menghapus pesanan terdepan dari antrian
        #return=data pesanan yang diproses atau None jika kosong
        if self.is_empty():
            return None
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return data

    def peek(self):
        #melihat pesanan terdepan tanpa menghapusny
        if self.is_empty():
            return None
        return self.head.data

    def get_all(self):
        #marngambil semua data pesanan dalam antrian sebagai list
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def get_size(self):
        #Mengembalikan jumlah pesanan dalam antrian
        return self.size
