from datetime import datetime, date, timedelta

def siapa_akan_ulang_tahun(data_mahasiswa):
    hari_ini = date.today()
    batas_tanggal = hari_ini + timedelta(days=14)

    daftar_ulang_tahun = []

    for mahasiswa in data_mahasiswa:
        nama = mahasiswa["nama"]
        nim = mahasiswa["nim"]
        tanggal_lahir = datetime.strptime(
            mahasiswa["tanggal_lahir"], "%d-%m-%Y"
        ).date()

        tahun = hari_ini.year

        # Menentukan ulang tahun berikutnya
        try:
            ulang_tahun = date(
                tahun, tanggal_lahir.month, tanggal_lahir.day
            )
        except ValueError:
            # 29 Februari menjadi 28 Februari
            ulang_tahun = date(tahun, 2, 28)

        # Jika ulang tahun tahun ini sudah lewat
        if ulang_tahun < hari_ini:
            tahun += 1

            try:
                ulang_tahun = date(
                    tahun, tanggal_lahir.month, tanggal_lahir.day
                )
            except ValueError:
                ulang_tahun = date(tahun, 2, 28)

        selisih = (ulang_tahun - hari_ini).days

        if 0 <= selisih <= 14:
            usia = ulang_tahun.year - tanggal_lahir.year

            daftar_ulang_tahun.append({
                "nama": nama,
                "nim": nim,
                "tanggal_lahir": tanggal_lahir,
                "ulang_tahun": ulang_tahun,
                "usia": usia,
                "selisih": selisih
            })

    # Mengurutkan berdasarkan ulang tahun terdekat
    daftar_ulang_tahun.sort(key=lambda x: x["selisih"])

    print("\n=== SIAPA AKAN ULANG TAHUN? ===\n")
    print("Tanggal hari ini :", hari_ini.strftime("%d-%m-%Y"))
    print(
        "Periode          :",
        hari_ini.strftime("%d-%m-%Y"),
        "s.d.",
        batas_tanggal.strftime("%d-%m-%Y")
    )

    print("-" * 40)

    if not daftar_ulang_tahun:
        print("Tidak ada mahasiswa yang akan berulang tahun")
        print("dalam 14 hari ke depan.")
    else:
        for i, m in enumerate(daftar_ulang_tahun, 1):
            print(f"\n{i}. {m['nama']}")
            print(f"   NIM           : {m['nim']}")
            print(
                f"   Tanggal lahir : "
                f"{m['tanggal_lahir'].strftime('%d-%m-%Y')}"
            )
            print(
                f"   Ulang tahun   : "
                f"{m['ulang_tahun'].strftime('%d-%m-%Y')}"
            )
            print(f"   Usia          : {m['usia']} tahun")
            print(f"   Sisa waktu    : {m['selisih']} hari lagi")

    print("\n" + "-" * 40)
    print(
        "Jumlah mahasiswa yang akan ulang tahun:",
        len(daftar_ulang_tahun)
    )


# Contoh data mahasiswa
data_mahasiswa = [
    {
        "nama": "Andi",
        "nim": "M001",
        "tanggal_lahir": "20-12-2006"
    },
    {
        "nama": "Budi",
        "nim": "M002",
        "tanggal_lahir": "25-12-2006"
    },
    {
        "nama": "Citra",
        "nim": "M003",
        "tanggal_lahir": "03-01-2007"
    },
    {
        "nama": "Dina",
        "nim": "M004",
        "tanggal_lahir": "18-12-2006"
    },
    {
        "nama": "Eko",
        "nim": "M005",
        "tanggal_lahir": "28-12-2006"
    }
]

# Menjalankan program
siapa_akan_ulang_tahun(data_mahasiswa)
