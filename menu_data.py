#menu_data.py-data menu kantin

MENU_KANTIN = {
    "M001": {"nama": "Nasi Goreng",      "harga": 15000}, 
    "M002": {"nama": "Mie Ayam",         "harga": 12000},
    "M003": {"nama": "Nasi Uduk",        "harga": 13000},
    "M004": {"nama": "Ayam Penyet",      "harga": 18000},
    "M005": {"nama": "Gado-Gado",        "harga": 10000},
    "M006": {"nama": "Es Teh Manis",     "harga": 5000},
    "M007": {"nama": "Es Jeruk",         "harga": 7000},
    "M008": {"nama": "Jus Alpukat",      "harga": 10000},}

#sebagai database sederhana, menggunakan dictionary,
#yg berisi 2 data yaitu nama dan harga, lalu juga ada kode unik / index tiap menu'''


def get_menu_list():
    #mengambil semua data menu kantin, mengembalikan list nama menu untuk 
    #ditampilkan di gui pada panel sebelah kiri
    return [f"{v['nama']} - Rp{v['harga']:,}" for v in MENU_KANTIN.values()]

def get_menu_by_index(index):
    #fungsi untuk mengambil data menu berdasarkan index pilihan
    keys = list(MENU_KANTIN.keys())
    if 0 <= index < len(keys):
        key = keys[index]
        return {**MENU_KANTIN[key], "kode": key}
    return None
