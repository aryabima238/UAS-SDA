# main_guiv4.py-revisi ke-4
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from queue_ll import Queue
from stack_ll import Stack
from menu_data import get_menu_list, get_menu_by_index

nomor_urut = [0]

class SistemKantin:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Pesanan Kantin - SDA 2025")
        self.root.geometry("700x620")
        self.root.resizable(True, True)

        self.queue = Queue()
        self.stack = Stack()

        #state riwayat : tersembunyi by default
        self.riwayat_visible = False

        self._build_ui()

   
    #buat ui

    def _build_ui(self):
        # ── Header ──────────────────────────────────────────
        header = tk.Frame(self.root, relief="ridge", bd=1, pady=8)
        header.pack(fill="x", padx=8, pady=(8, 4))

        tk.Label(
            header,
            text="SISTEM MANAJEMEN PESANAN KANTIN",
            font=("Segoe UI", 15, "bold")
        ).pack(side="left", padx=12)

        tk.Label(
            header,
            text="Implementasi Stack & Queue Berbasis Linked List | Python",
            font=("Segoe UI", 9)
        ).pack(side="right", padx=12)

        # ── Body ─────────────────────────────────────────────
        self.body = tk.Frame(self.root)
        self.body.pack(fill="both", expand=True, padx=8, pady=4)

        self.body.columnconfigure(0, weight=3)
        self.body.columnconfigure(1, weight=4)
        self.body.columnconfigure(2, weight=4)
        self.body.rowconfigure(0, weight=1)

        self._build_panel_input(self.body)
        self._build_panel_queue(self.body)
        self._build_panel_stack(self.body)

        # Panel stack disembunyikan saat pertama kali dibuka
        self.stack_frame.grid_remove()

        # ── Status Bar ──────────────────────────────────────
        self.status_var = tk.StringVar(value="Sistem siap digunakan.")
        tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            relief="sunken", anchor="w", padx=10, pady=4
        ).pack(fill="x", side="bottom")

  
    #panel sebelah kiri menu_data.py
  
    def _build_panel_input(self, parent):
        frame = ttk.LabelFrame(parent, text=" Input Pesanan ", padding=10)
        frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5), pady=2)

        tk.Label(frame, text="Nama Pelanggan:", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.entry_nama = ttk.Entry(frame, font=("Segoe UI", 10))
        self.entry_nama.pack(fill="x", pady=(2, 10))
        self.entry_nama.bind("<Return>", lambda e: self._tambah_pesanan())

        tk.Label(frame, text="Pilih Menu:", font=("Segoe UI", 9, "bold")).pack(anchor="w")

        list_frame = tk.Frame(frame, relief="sunken", bd=1)
        list_frame.pack(fill="both", expand=True, pady=(2, 4))

        sb = tk.Scrollbar(list_frame)
        sb.pack(side="right", fill="y")

        self.listbox_menu = tk.Listbox(
            list_frame,
            font=("Segoe UI", 9),
            yscrollcommand=sb.set,
            activestyle="dotbox",
            height=8
        )
        self.listbox_menu.pack(fill="both", expand=True)
        sb.config(command=self.listbox_menu.yview)

        for item in get_menu_list():
            self.listbox_menu.insert("end", f"  {item}")
        self.listbox_menu.select_set(0)
        self.listbox_menu.bind("<<ListboxSelect>>", self._update_harga)

        self.label_harga = tk.Label(frame, text="Harga: -", font=("Segoe UI", 9, "italic"))
        self.label_harga.pack(anchor="w", pady=(2, 8))
        self._update_harga()

        ttk.Button(
            frame, text="Tambah Pesanan  [+]",
            command=self._tambah_pesanan
        ).pack(fill="x", ipady=4)

    #panel tengah daftar antrian

    def _build_panel_queue(self, parent):
        frame = ttk.LabelFrame(parent, text=" Antrian Aktif  (QUEUE - FIFO) ", padding=10)
        frame.grid(row=0, column=1, sticky="nsew", padx=3, pady=2)

        self.label_q_count = tk.Label(frame, text="Jumlah antrian: 0", font=("Segoe UI", 9))
        self.label_q_count.pack(anchor="w", pady=(0, 4))

        lb_frame = tk.Frame(frame, relief="sunken", bd=1)
        lb_frame.pack(fill="both", expand=True)

        sb = tk.Scrollbar(lb_frame)
        sb.pack(side="right", fill="y")

        self.listbox_queue = tk.Listbox(
            lb_frame,
            font=("Courier New", 9),
            yscrollcommand=sb.set,
            activestyle="none"
        )
        self.listbox_queue.pack(fill="both", expand=True)
        sb.config(command=self.listbox_queue.yview)

        self.label_head = tk.Label(
            frame, text="HEAD: -",
            font=("Segoe UI", 9, "italic"), anchor="w"
        )
        self.label_head.pack(fill="x", pady=(4, 8))

        ttk.Button(
            frame, text="Proses Pesanan Pertama  [>]",
            command=self._proses_pesanan
        ).pack(fill="x", ipady=4)

        # tampilkan riwayat
        tk.Frame(frame, height=6).pack()  # spasi

        self.btn_toggle = ttk.Button(
            frame,
            text="Tampilkan Riwayat  [v]",
            command=self._toggle_riwayat
        )
        self.btn_toggle.pack(fill="x", ipady=4)


    #panel kanan tersembunyi stack(riwayat pesanan)

    def _build_panel_stack(self, parent):
        # Simpan referensi frame agar bisa di-hide/show
        self.stack_frame = ttk.LabelFrame(
            parent, text=" Riwayat Selesai  (STACK - LIFO) ", padding=10
        )
        self.stack_frame.grid(row=0, column=2, sticky="nsew", padx=(5, 0), pady=2)

        self.label_s_count = tk.Label(
            self.stack_frame, text="Jumlah riwayat: 0", font=("Segoe UI", 9)
        )
        self.label_s_count.pack(anchor="w", pady=(0, 4))

        lb_frame = tk.Frame(self.stack_frame, relief="sunken", bd=1)
        lb_frame.pack(fill="both", expand=True)

        sb = tk.Scrollbar(lb_frame)
        sb.pack(side="right", fill="y")

        self.listbox_stack = tk.Listbox(
            lb_frame,
            font=("Courier New", 9),
            yscrollcommand=sb.set,
            activestyle="none"
        )
        self.listbox_stack.pack(fill="both", expand=True)
        sb.config(command=self.listbox_stack.yview)

        self.label_top = tk.Label(
            self.stack_frame, text="TOP: -",
            font=("Segoe UI", 9, "italic"), anchor="w"
        )
        self.label_top.pack(fill="x", pady=(4, 8))

        ttk.Button(
            self.stack_frame,
            text="Hapus Semua Riwayat  [x]",
            command=self._hapus_semua_riwayat
        ).pack(fill="x", ipady=4)


    #sembunyikan riwayat
  
    def _toggle_riwayat(self):
        if self.riwayat_visible:
            # Sembunyikan panel stack
            self.stack_frame.grid_remove()
            self.body.columnconfigure(2, weight=0)
            self.btn_toggle.config(text="Tampilkan Riwayat  [v]")
            self.root.geometry("700x620")
            self.riwayat_visible = False
            self.status_var.set("Riwayat pesanan disembunyikan.")
        else:
            # Tampilkan panel stack
            self.stack_frame.grid()
            self.body.columnconfigure(2, weight=4)
            self.btn_toggle.config(text="Sembunyikan Riwayat  [^]")
            self.root.geometry("1000x620")
            self.riwayat_visible = True
            self._refresh_stack()
            self.status_var.set("Riwayat pesanan ditampilkan.")

    #hapus semua riwayat sekaligus
    def _hapus_semua_riwayat(self):
        if self.stack.is_empty():
            messagebox.showinfo("Riwayat Kosong", "Tidak ada riwayat yang perlu dihapus!")
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            f"Yakin ingin menghapus semua {self.stack.get_size()} riwayat pesanan?"
        )
        if konfirmasi:
            self.stack.clear()
            self._refresh_stack()
            self.status_var.set("[x] Semua riwayat pesanan berhasil dihapus.")

  
    def _update_harga(self, event=None):
        sel = self.listbox_menu.curselection()
        if sel:
            menu = get_menu_by_index(sel[0])
            if menu:
                self.label_harga.config(text=f"Harga: Rp{menu['harga']:,}")

  #enqueue tambah pesanan
    def _tambah_pesanan(self):
        nama = self.entry_nama.get().strip()
        if not nama:
            messagebox.showwarning("Input Kosong", "Nama pelanggan tidak boleh kosong!")
            return

        sel = self.listbox_menu.curselection()
        if not sel:
            messagebox.showwarning("Menu Belum Dipilih", "Silakan pilih menu terlebih dahulu!")
            return

        menu = get_menu_by_index(sel[0])
        if not menu:
            return

        nomor_urut[0] += 1
        pesanan = {
            "no"    : nomor_urut[0],
            "nama"  : nama,
            "menu"  : menu["nama"],
            "harga" : menu["harga"],
            "waktu" : datetime.now().strftime("%H:%M:%S"),
        }

        self.queue.enqueue(pesanan)
        self._refresh_queue()

        self.entry_nama.delete(0, "end")
        self.status_var.set(
            f"[+] Pesanan #{nomor_urut[0]} '{nama}' - {menu['nama']} berhasil ditambahkan ke antrian."
        )

    # dequeue dan push
    def _proses_pesanan(self):
        if self.queue.is_empty():
            messagebox.showinfo("Antrian Kosong", "Tidak ada pesanan dalam antrian!")
            return

        pesanan = self.queue.dequeue()
        self.stack.push(pesanan)

        self._refresh_queue()
        if self.riwayat_visible:
            self._refresh_stack()

        self.status_var.set(
            f"[>] Pesanan #{pesanan['no']} '{pesanan['nama']}' - {pesanan['menu']} selesai diproses."
        )

    # listbox queue
    def _refresh_queue(self):
        self.listbox_queue.delete(0, "end")
        for i, p in enumerate(self.queue.get_all()):
            prefix = "HEAD->" if i == 0 else f"  [{i+1}] "
            self.listbox_queue.insert(
                "end",
                f"{prefix} #{p['no']:02d} | {p['nama']:<12} | {p['menu']:<16} | Rp{p['harga']:,}"
            )

        self.label_q_count.config(text=f"Jumlah antrian: {self.queue.get_size()}")
        head = self.queue.peek()
        self.label_head.config(
            text=f"HEAD: {'#' + str(head['no']) + ' - ' + head['nama'] + ' (' + head['menu'] + ')' if head else '-'}"
        )

    #listboxx stack
    def _refresh_stack(self):
        self.listbox_stack.delete(0, "end")
        for i, p in enumerate(self.stack.get_all()):
            prefix = "TOP-> " if i == 0 else f"  [{i+1}] "
            self.listbox_stack.insert(
                "end",
                f"{prefix} #{p['no']:02d} | {p['nama']:<12} | {p['menu']:<16} | Rp{p['harga']:,}"
            )

        self.label_s_count.config(text=f"Jumlah riwayat: {self.stack.get_size()}")
        top = self.stack.peek()
        self.label_top.config(
            text=f"TOP: {'#' + str(top['no']) + ' - ' + top['nama'] + ' (' + top['menu'] + ')' if top else '-'}"
        )


#main run
if __name__ == "__main__":
    root = tk.Tk()
    app  = SistemKantin(root)
    root.mainloop()
