from time import sleep

from ulang_tahun import *
from donor_darah import *
from manajemen_data import *
from pencarian_data import *

"""
Ketentuan

data mahasiswa kayak di bawah

semua fungsi make data mahasiswa

variabel:
    huruf kecil semua(nama, nim, alamat)
    kalau panjang disingkat dan pakai underscore(gol_darah, ttl, ultah)

function:
    semua function di sini kasih return kosong

print:
    semua kalau bisa dikasih warna, caranya "\033[33;1m (pesannya) \033[0m")
        di awal "\033[30;1m" buat milih warna, di akhir "\033[0m" buat normalin terminal
        warnanya yang [30, bisa diganti dari 30-37/90-97 -> "\033[97;1m Nim \033[0m", "\033[30;1m M001 \033[0m"

"""

data ={
    "M001" : { 
        "nama"      : "Andi",
        "alamat"    : "Solo",
        "ttl"       : "20-12-2006",
        "gender"    : "L",
        "nomor"     : "081234560001",
        "darah"     : "A",
        "tinggi"    : 170,
        "berat"     : 63
    }, 

    "M002": { 
        "nama"      : "Budi",
        "alamat"    : "Klaten",
        "ttl"       : "25-12-2006",
        "gender"    : "L",
        "nomor"     : "081234560002",
        "darah"     : "O",
        "tinggi"    : 175,
        "berat"     : 68

    },

    "M003": {
        "nama"      :"Citra",
        "alamat"    :"Sukoharjo",
        "ttl"       :"03-01-2007",
        "gender"    :"P",
        "nomor"     :"081234560003",
        "darah"     :"A",
        "tinggi"    :160,
        "berat"     :51
    },
    "M004" :{
        "nama"      :"Dina",
        "alamat"    :"Karanganyar",
        "ttl"       :"18-12-2006",
        "gender"    :"P",
        "nomor"     :"081234560004",
        "darah"     :"B",
        "tinggi"    :155,
        "berat"     :65
    },
    "M005":{
        "nama"      :"Eko",
        "alamat"    :"Boyolali",
        "ttl"       :"28-12-2006",
        "gender"    :"L",
        "nomor"     :"081234560005",
        "darah"     :"A",
        "tinggi"    :170,
        "berat"     :90
    }

}


    
while(True):
    print("========================================")
    print("\033[33;1m   APLIKASI MANAJEMEN DATA MAHASISWA")
    print("========================================")
    print("1. Tambah Data\n2. Hapus Data\n3. Edit Data\n4. Cari Data\n5. Tampil Semua Data\n6. Rekomendasi Donor Darah\n7. Siapa Akan Ulang Tahun?\n8. Exit")
    print("\n========================================")
    pilihan = input("pilihan menu : \033[0m")

    if pilihan == "1": tambah_data(data)
    elif pilihan == "2": hapus_data(data)
    elif pilihan == "3": edit_data(data)
    elif pilihan == "4": cari_data(data)
    elif pilihan == "5": semua_data(data)
    elif pilihan == "6": donor_darah(data)
    elif pilihan == "7": ulang_tahun(data)
    elif pilihan == "8": 
        print("\033[33;1m   See you next time ヾ(^▽^*)))\033[0m")
        exit()
    else:
        print("\033[33;1m   Pilihan tidak ada U_U \n \033[0m")
    sleep(1)