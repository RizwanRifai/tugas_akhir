from ulang_tahun import *
from donor_darah import *
from manajemen_data import *
from pencarian_data import *

print("========================================")
print("   APLIKASI MANAJEMEN DATA MAHASISWA")
print("========================================")
print("1. Tambah Data\n2. Hapus Data\n3. Edit Data\n4. Cari Data\n5. Tampil Semua Data\n6. Rekomendasi Donor Darah\n7. Siapa Akan Ulang Tahun?\n8. Exit")
print("\n========================================")


pilihan = input("pilihan menu")

if pilihan == "1": tambah_data()
elif pilihan == "2": hapus_data()
elif pilihan == "3": edit_data()
elif pilihan == "4": cari_data()
elif pilihan == "5": semua_data()
elif pilihan == "6": donor_darah()
elif pilihan == "7": ulang_tahun()
elif pilihan == "8": exit()