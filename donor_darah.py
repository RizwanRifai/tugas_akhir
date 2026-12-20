def hitung_imt(tinggi, berat):
    tinggi_m = tinggi / 100
    return berat / (tinggi_m ** 2)

def cek_status_bb(tinggi, berat):
    imt = hitung_imt(tinggi, berat)
    if imt < 18.5:
        return "Kurang"
    elif 18.5 <= imt <= 22.9:
        return "Ideal"
    elif 23.0 <= imt <= 24.9:
        return "Berlebih"
    else:
        return "Obesitas"

def donor_darah(data):
    print("\n\033[36;1m=== REKOMENDASI DONOR DARAH ===\033[0m")
    while True:
        gol_darah = input("\033[97;1mGolongan darah yang dibutuhkan (A/B/AB/O): \033[0m").strip().upper()
        if gol_darah in ("A", "B", "AB", "O"):
            break
        print("\033[31;1mGolongan darah tidak valid! Pilih A, B, AB, atau O.\033[0m")

    calon_donor = []
    for nim, mhs in data.items():
        status = cek_status_bb(mhs["tinggi"], mhs["berat"])
        if mhs["darah"].upper() == gol_darah and status == "Ideal":
            calon_donor.append((nim, mhs, status))

    if not calon_donor:
        print(f"\033[33;1mTidak ada calon donor dengan golongan darah {gol_darah} dan berat badan ideal.\033[0m\n")
        return

    print("\033[32;1mDaftar calon donor berdasarkan kriteria aplikasi:\033[0m")
    for idx, (nim, mhs, status) in enumerate(calon_donor, start=1):
        gender_teks = "Laki-laki" if mhs["gender"].upper() == "L" else "Perempuan"
        print(f"\033[33;1m{idx}. {mhs['nama']}\033[0m")
        print(f"   \033[97;1mNIM             :\033[0m {nim}")
        print(f"   \033[97;1mGender          :\033[0m {gender_teks}")
        print(f"   \033[97;1mGolongan darah  :\033[0m {mhs['darah']}")
        print(f"   \033[97;1mTinggi badan    :\033[0m {mhs['tinggi']} cm")
        print(f"   \033[97;1mBerat badan     :\033[0m {mhs['berat']} kg")
        print(f"   \033[97;1mStatus BB       :\033[0m \033[32;1m{status}\033[0m")
        print(f"   \033[97;1mNomor HP        :\033[0m {mhs['nomor']}")

    print("\033[36;1m----------------------------------------\033[0m")
    print(f"\033[32;1mJumlah calon donor: {len(calon_donor)}\033[0m")
    print("\033[33;1mKelayakan donor darah harus dikonfirmasi")
    print("melalui pemeriksaan petugas kesehatan.\033[0m\n")
    return