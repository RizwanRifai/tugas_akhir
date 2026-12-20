from datetime import date, datetime, timedelta

def ambil_tgl_sekarang():
    return date.today()

def buat_tgl_ultah(hari, bulan, tahun):
    try:
        return date(tahun, bulan, hari)
    except ValueError:
        return date(tahun, 2, 28)

def hitung_ultah_berikutnya(ttl_str, hari_ini):
    tgl_lahir = datetime.strptime(ttl_str, "%d-%m-%Y").date()
    ultah = buat_tgl_ultah(tgl_lahir.day, tgl_lahir.month, hari_ini.year)

    if ultah < hari_ini:
        ultah = buat_tgl_ultah(tgl_lahir.day, tgl_lahir.month, hari_ini.year + 1)

    selisih = (ultah - hari_ini).days
    usia = ultah.year - tgl_lahir.year
    return ultah, selisih, usia

def ulang_tahun(data):
    print("\n\033[36;1m=== SIAPA AKAN ULANG TAHUN? ===\033[0m")
    hari_ini = ambil_tgl_sekarang()
    batas_akhir = hari_ini + timedelta(days=14)

    print(f"\033[97;1mTanggal hari ini :\033[0m {hari_ini.strftime('%d-%m-%Y')}")
    print(f"\033[97;1mPeriode          :\033[0m {hari_ini.strftime('%d-%m-%Y')} s.d. {batas_akhir.strftime('%d-%m-%Y')}")
    print("\033[36;1m----------------------------------------\033[0m")

    daftar_ultah = []
    for nim, mhs in data.items():
        try:
            ultah, selisih, usia = hitung_ultah_berikutnya(mhs["ttl"], hari_ini)
            if 0 <= selisih <= 14:
                daftar_ultah.append({
                    "nim": nim,
                    "nama": mhs["nama"],
                    "ttl": mhs["ttl"],
                    "ultah": ultah.strftime("%d-%m-%Y"),
                    "usia": usia,
                    "selisih": selisih
                })
        except ValueError:
            continue

    if not daftar_ultah:
        print("\033[33;1mTidak ada mahasiswa yang akan berulang tahun")
        print("dalam 14 hari ke depan.\033[0m\n")
        return

    daftar_ultah.sort(key=lambda item: item["selisih"])

    for idx, item in enumerate(daftar_ultah, start=1):
        sisa_teks = "Hari ini!" if item["selisih"] == 0 else f"{item['selisih']} hari lagi"
        print(f"\033[33;1m{idx}. {item['nama']}\033[0m")
        print(f"   \033[97;1mNIM           :\033[0m {item['nim']}")
        print(f"   \033[97;1mTanggal lahir :\033[0m {item['ttl']}")
        print(f"   \033[97;1mUlang tahun   :\033[0m {item['ultah']}")
        print(f"   \033[97;1mUsia          :\033[0m {item['usia']} tahun")
        print(f"   \033[97;1mSisa waktu    :\033[0m \033[32;1m{sisa_teks}\033[0m")

    print("\033[36;1m----------------------------------------\033[0m")
    print(f"\033[32;1mJumlah mahasiswa yang akan ulang tahun: {len(daftar_ultah)}\033[0m\n")
    return