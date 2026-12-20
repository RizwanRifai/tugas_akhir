from datetime import datetime

# warna terminal
kuning = "\033[33;1m"
hijau = "\033[92;1m"
merah = "\033[91;1m"
reset = "\033[0m"

gol_darah_valid = ("A", "B", "AB", "O")

def valid_nim_baru(nim, data):
    """NIM tidak boleh kosong dan belum dipakai."""
    if nim == "":
        print(f"{merah}NIM tidak boleh kosong.{reset}")
        return False
    if nim in data:
        print(f"{merah}NIM {nim} sudah terdaftar, gunakan NIM lain.{reset}")
        return False
    return True

def valid_teks(teks, nama_kolom):
    """Dipakai untuk nama dan alamat, tidak boleh kosong."""
    if teks == "":
        print(f"{merah}{nama_kolom} tidak boleh kosong.{reset}")
        return False
    return True

def valid_ttl(teks):
    """Format DD-MM-YYYY, tanggalnya harus ada di kalender dan bukan masa depan."""
    try:
        tgl = datetime.strptime(teks, "%d-%m-%Y")
    except ValueError:
        print(f"{merah}Tanggal lahir tidak valid. Gunakan format DD-MM-YYYY (contoh 25-12-2006).{reset}")
        return False

    if tgl > datetime.now():
        print(f"{merah}Tanggal lahir tidak boleh di masa depan.{reset}")
        return False
    return True

def valid_gender(teks):
    if teks not in ("L", "P"):
        print(f"{merah}Gender hanya boleh L atau P.{reset}")
        return False
    return True

def valid_nomor(teks):
    """Hanya angka, panjang 10-15 digit."""
    if not teks.isdigit() or not (10 <= len(teks) <= 15):
        print(f"{merah}Nomor HP harus berupa angka 10-15 digit.{reset}")
        return False
    return True

def valid_darah(teks):
    if teks not in gol_darah_valid:
        print(f"{merah}Golongan darah hanya boleh A, B, AB, atau O.{reset}")
        return False
    return True

def valid_angka_positif(teks, nama_kolom):
    """Dipakai untuk tinggi dan berat badan."""
    try:
        angka = int(teks)
    except ValueError:
        print(f"{merah}{nama_kolom} harus berupa bilangan bulat.{reset}")
        return False

    if angka <= 0:
        print(f"{merah}{nama_kolom} harus bilangan positif.{reset}")
        return False
    return True

def input_nim_baru(data):
    while True:
        nim = input("NIM: ").strip().upper()
        if valid_nim_baru(nim, data):
            return nim


def input_data_mahasiswa():
    """Minta semua atribut selain NIM. Tiap kolom diulang sampai valid.
    Dipakai oleh tambah_data dan edit_data."""
    while True:
        nama = input("Nama: ").strip()
        if valid_teks(nama, "Nama"):
            break

    while True:
        alamat = input("Alamat           : ").strip()
        if valid_teks(alamat, "Alamat"):
            break

    while True:
        ttl = input("Tanggal lahir    : ").strip()
        if valid_ttl(ttl):
            break

    while True:
        gender = input("Gender (L/P)     : ").strip().upper()
        if valid_gender(gender):
            break

    while True:
        nomor = input("Nomor HP         : ").strip()
        if valid_nomor(nomor):
            break

    while True:
        darah = input("Golongan darah   : ").strip().upper()
        if valid_darah(darah):
            break

    while True:
        tinggi = input("Tinggi badan (cm): ").strip()
        if valid_angka_positif(tinggi, "Tinggi badan"):
            break

    while True:
        berat = input("Berat badan (kg) : ").strip()
        if valid_angka_positif(berat, "Berat badan"):
            break

    return {
        "nama": nama,
        "alamat": alamat,
        "ttl": ttl,
        "gender": gender,
        "nomor": nomor,
        "darah": darah,
        "tinggi": int(tinggi),
        "berat": int(berat),
    }

def tambah_data(data):
    print(f"\n{kuning}=== TAMBAH DATA MAHASISWA ==={reset}")

    nim = input_nim_baru(data)
    mhs = input_data_mahasiswa()

    data[nim] = mhs
    print(f"{hijau}Data mahasiswa berhasil ditambahkan.{reset}\n")
    return

def hapus_data(data):
    print(f"\n{kuning}=== HAPUS DATA MAHASISWA ==={reset}")

    nim = input("Masukkan NIM: ").strip().upper()

    if nim not in data:
        print(f"{merah}Data dengan NIM {nim} tidak ditemukan.{reset}\n")
        return

    print("Data ditemukan.")
    print(f"NIM  : {nim}")
    print(f"Nama : {data[nim]['nama']}")

    while True:
        yakin = input("Yakin ingin menghapus data? (y/n): ").strip().lower()
        if yakin in ("y", "n"):
            break
        print(f"{merah}Masukkan y atau n saja.{reset}")

    if yakin == "y":
        del data[nim]
        print(f"{hijau}Data mahasiswa berhasil dihapus.{reset}\n")
    else:
        print("Penghapusan dibatalkan, data tidak berubah.\n")
    return

def edit_data(data):
    print(f"\n{kuning}=== EDIT DATA MAHASISWA ==={reset}")

    nim = input("Masukkan NIM: ").strip().upper()

    if nim not in data:
        print(f"{merah}Data dengan NIM {nim} tidak ditemukan.{reset}\n")
        return

    lama = data[nim]
    print("Data ditemukan.")
    print(f"Nama lama      : {lama['nama']}")
    print(f"Alamat lama    : {lama['alamat']}")
    print(f"Tanggal lahir  : {lama['ttl']}")
    print(f"Gender         : {lama['gender']}")
    print(f"Nomor HP lama  : {lama['nomor']}")
    print(f"Golongan darah : {lama['darah']}")
    print(f"Tinggi badan   : {lama['tinggi']} cm")
    print(f"Berat badan    : {lama['berat']} kg")

    print("\nMasukkan data baru (NIM tidak dapat diubah):")
    baru = input_data_mahasiswa()

    data[nim] = baru
    print(f"{hijau}Data mahasiswa berhasil diperbarui.{reset}\n")
    return