def cari_mahasiswa(data, nim):
    """
    Fungsi helper yang bisa dipakai ulang oleh modul lain (misal manajemen_data.py).
    Mengembalikan key NIM jika ditemukan, atau None jika tidak ada.
    """
    nim_upper = nim.strip().upper()
    for key in data:
        if key.upper() == nim_upper:
            return key
    return None

def tampilkan_detail(nim, mhs):
    """Fungsi helper untuk mencetak semua atribut satu mahasiswa dengan warna."""
    gender_teks = "Laki-laki" if mhs["gender"].upper() == "L" else "Perempuan"
    print(f"\033[97;1mNIM            :\033[0m \033[36;1m{nim}\033[0m")
    print(f"\033[97;1mNama           :\033[0m {mhs['nama']}")
    print(f"\033[97;1mAlamat         :\033[0m {mhs['alamat']}")
    print(f"\033[97;1mTanggal lahir  :\033[0m {mhs['ttl']}")
    print(f"\033[97;1mGender         :\033[0m {gender_teks}")
    print(f"\033[97;1mNomor HP       :\033[0m {mhs['nomor']}")
    print(f"\033[97;1mGolongan darah :\033[0m {mhs['darah']}")
    print(f"\033[97;1mTinggi badan   :\033[0m {mhs['tinggi']} cm")
    print(f"\033[97;1mBerat badan    :\033[0m {mhs['berat']} kg")

def cari_data(data):
    """Menu 4 - Cari Data"""
    print("\n\033[33;1m=== CARI DATA MAHASISWA ===\033[0m")
    nim = input("Masukkan NIM: ").strip()

    key = cari_mahasiswa(data, nim)

    if key is not None:
        print("\n\033[32;1mData mahasiswa ditemukan.\033[0m\n")
        tampilkan_detail(key, data[key])
    else:
        print("\n\033[31;1mData mahasiswa tidak tersedia.\033[0m")
    return

def semua_data(data):
    """Menu 5 - Tampil Semua Data"""
    print("\n\033[33;1m=== DAFTAR MAHASISWA ===\033[0m")

    if len(data) == 0:
        print("\033[31;1mData mahasiswa masih kosong.\033[0m")
        return

    for index, (nim, mhs) in enumerate(data.items(), start=1):
        print(f"\n\033[33;1mData Mahasiswa ke-{index}\033[0m")
        tampilkan_detail(nim, mhs)

    print(f"\n\033[32;1mJumlah mahasiswa: {len(data)}\033[0m")
    return

