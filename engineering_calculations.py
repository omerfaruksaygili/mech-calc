import math


def tork_hesapla(guc_kw, devir_rpm):
    if devir_rpm <= 0:
        return None
    return (9549 * guc_kw) / devir_rpm


def gerilme_hesapla(kuvvet_n, cap_mm):
    if cap_mm <= 0:
        return None
    alan_mm2 = (math.pi * (cap_mm ** 2)) / 4
    return kuvvet_n / alan_mm2


def birim_donustur(deger, donusum_tipi):
    if donusum_tipi == "1":       # bar -> MPa
        return deger * 0.1
    elif donusum_tipi == "2":     # kW -> HP
        return deger * 1.34102
    elif donusum_tipi == "3":     # mm -> inç
        return deger / 25.4
    else:
        return None


def yay_kuvveti_hesapla(yay_sabit_k, x_uzama_m):
    if yay_sabit_k <= 0 or x_uzama_m < 0:
        return None
    return yay_sabit_k * x_uzama_m

while True:
    print("\n--- Mühendislik Hesapları ---")
    print("1 - Tork Hesabı (kW & rpm -> N.m)")
    print("2 - Normal Gerilme Hesabı (N & mm -> MPa)")
    print("3 - Birim Dönüştürücü (bar/MPa, kW/HP, mm/inç)")
    print("4 - Yay Kuvveti Hesabı (N/m & m -> N)")
    print("0 - Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "0":
        print("Program kapatıldı.")
        break

    elif secim == "1":
        try:
            guc = float(input("Güç (kW): "))
            devir = float(input("Devir (rpm): "))
        except ValueError:
            print("Hata: Lütfen sadece sayı girin.")
            continue

        sonuc = tork_hesapla(guc, devir)
        if sonuc is None:
            print("Hata: Devir 0'dan büyük olmalıdır.")
        else:
            print(f"Hesaplanan Tork: {sonuc:.2f} N.m")

    elif secim == "2":
        try:
            kuvvet = float(input("Kuvvet (N): "))
            cap = float(input("Çap (mm): "))
        except ValueError:
            print("Hata: Lütfen sadece sayı girin.")
            continue

        sonuc = gerilme_hesapla(kuvvet, cap)
        if sonuc is None:
            print("Hata: Çap 0'dan büyük olmalıdır.")
        else:
            print(f"Hesaplanan Normal Gerilme: {sonuc:.2f} MPa")

    elif secim == "3":
        print("1: bar -> MPa | 2: kW -> HP | 3: mm -> inç")
        tip = input("Dönüşüm tipi (1/2/3): ")
        try:
            deger = float(input("Değer: "))
        except ValueError:
            print("Hata: Lütfen sadece sayı girin.")
            continue

        sonuc = birim_donustur(deger, tip)
        if sonuc is None:
            print("Hata: Geçersiz dönüşüm tipi.")
        else:
            print(f"Dönüştürülen Değer: {sonuc:.2f}")

    elif secim == "4":
        try:
                yay_sabit = float(input("Yay Sabiti (N/m): "))
                uzama = float(input("Uzama (m): "))
        except ValueError:
                print("Hata: Lütfen sadece sayı girin.")
                continue

        sonuc = yay_kuvveti_hesapla(yay_sabit, uzama)
        if sonuc is None:
                print("Yay sabiti ve uzama miktarı 0'dan büyük olmalıdır.")
        else:
                print(f"Hesaplanan Yay Kuvveti: {sonuc:.2f} N")

    else:
        print("Geçersiz seçim, lütfen 0-4 arası bir değer girin.")