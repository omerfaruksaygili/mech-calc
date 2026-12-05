import csv
import math
import matplotlib.pyplot as plt

def tork_hesapla(guc_kw, devir_rpm):
    if devir_rpm <= 0:
        return None
    return (9549 * guc_kw) / devir_rpm


def tork_grafigi_ciz(guc_kw, secilen_devir, secilen_tork):
    devirler = list(range(500, 5001, 100))
    torklar = [tork_hesapla(guc_kw, n) for n in devirler]

    plt.figure(figsize=(8, 5))
    plt.plot(devirler, torklar, label=f"P = {guc_kw} kW", linewidth=2)
    plt.scatter([secilen_devir], [secilen_tork], color="red", zorder=5,
                label=f"Seçilen Nokta ({secilen_devir:.0f} rpm, {secilen_tork:.2f} N.m)")
    plt.title("Tork - Devir Karakteristik Eğrisi")
    plt.xlabel("Devir (rpm)")
    plt.ylabel("Tork (N.m)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    with open("tork_verisi.csv", "w", newline="", encoding="utf-8") as f:
        yazici = csv.writer(f)
        yazici.writerow(["Devir_rpm", "Tork_Nm"])
        for n, t in zip(devirler, torklar):
            yazici.writerow([n, round(t, 2)])
    plt.savefig("tork_egrisi.png", dpi=150)
    plt.show()


def gerilme_grafigi_ciz(kuvvet_n, secilen_cap, secilen_gerilme):
    max_cap = max(50, int(secilen_cap * 2))
    caplar = list(range(5, max_cap + 1, 1))
    gerilmeler = [gerilme_hesapla(kuvvet_n, d) for d in caplar]

    plt.figure(figsize=(8, 5))
    plt.plot(caplar, gerilmeler, label=f"F = {kuvvet_n} N", linewidth=2)
    plt.scatter([secilen_cap], [secilen_gerilme], color="red", zorder=5,
                label=f"Seçilen Nokta ({secilen_cap:.1f} mm, {secilen_gerilme:.2f} MPa)")
    plt.title("Normal Gerilme - Çap Eğrisi")
    plt.xlabel("Çap (mm)")
    plt.ylabel("Normal Gerilme (MPa)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.savefig("gerilme_egrisi.png", dpi=150)
    plt.show()


def yay_grafigi_ciz(yay_sabit_k, secilen_uzama, secilen_kuvvet):
    max_uzama = max(0.1, secilen_uzama * 1.5)
    uzamalar = [max_uzama * i / 50 for i in range(51)]
    kuvvetler = [yay_kuvveti_hesapla(yay_sabit_k, x) for x in uzamalar]
    enerji_j = 0.5 * yay_sabit_k * (secilen_uzama ** 2)

    plt.figure(figsize=(8, 5))
    plt.plot(uzamalar, kuvvetler, label=f"k = {yay_sabit_k} N/m", linewidth=2)
    plt.fill_between([0, secilen_uzama], [0, secilen_kuvvet], alpha=0.2,
                     label=f"Depolanan Enerji = {enerji_j:.2f} J")
    plt.scatter([secilen_uzama], [secilen_kuvvet], color="red", zorder=5,
                label=f"Seçilen Nokta ({secilen_uzama:.2f} m, {secilen_kuvvet:.2f} N)")
    plt.title("Yay Kuvveti - Uzama Grafiği (Hooke Yasası)")
    plt.xlabel("Uzama (m)")
    plt.ylabel("Kuvvet (N)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.savefig("yay_grafigi.png", dpi=150)
    plt.show()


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
            if input("Grafiğini çizmek ister misiniz? (Y/N): ").lower() == "y":
                tork_grafigi_ciz(guc, devir, sonuc)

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
            if input("Grafiğini çizmek ister misiniz? (Y/N): ").lower() == "y":
                gerilme_grafigi_ciz(kuvvet, cap, sonuc)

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
                if input("Grafiğini çizmek ister misiniz? (Y/N): ").lower() == "y":
                 yay_grafigi_ciz(yay_sabit, uzama, sonuc)

    else:
        print("Geçersiz seçim, lütfen 0-4 arası bir değer girin.")