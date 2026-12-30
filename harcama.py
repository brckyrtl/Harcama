"""Terminalde çalışan basit harcama takip uygulaması."""
import csv
from datetime import date
from pathlib import Path

DOSYA = Path(__file__).with_name("harcamalar.csv")
ALANLAR = ["tarih", "kategori", "aciklama", "tutar"]


def yukle():
    """Kayıtlı harcamaları CSV dosyasından okur."""
    if not DOSYA.exists():
        return []
    with DOSYA.open(newline="", encoding="utf-8") as f:
        kayitlar = list(csv.DictReader(f))
    for kayit in kayitlar:
        kayit["tutar"] = float(kayit["tutar"])
    return kayitlar


def kaydet(harcamalar):
    """Tüm harcamaları CSV dosyasına yazar."""
    with DOSYA.open("w", newline="", encoding="utf-8") as f:
        yazici = csv.DictWriter(f, fieldnames=ALANLAR)
        yazici.writeheader()
        yazici.writerows(harcamalar)


def tutar_sor():
    """Geçerli ve pozitif bir tutar girilene kadar sorar."""
    while True:
        metin = input("Tutar (TL): ").strip().replace(",", ".")
        try:
            tutar = float(metin)
        except ValueError:
            print("Lütfen bir sayı girin. Örnek: 45,50")
            continue
        if 0 < tutar < float("inf"):
            return round(tutar, 2)
        print("Tutar sıfırdan büyük olmalı.")


def ekle(harcamalar):
    kategori = input("Kategori (yemek, ulaşım...): ").strip() or "diğer"
    aciklama = input("Açıklama: ").strip()
    harcamalar.append({
        "tarih": date.today().isoformat(),
        "kategori": kategori,
        "aciklama": aciklama,
        "tutar": tutar_sor(),
    })
    kaydet(harcamalar)
    print("Harcama eklendi.")


def listele(harcamalar):
    if not harcamalar:
        print("Henüz harcama yok.")
        return
    for no, h in enumerate(harcamalar, start=1):
        print(f"{no}. {h['tarih']} | {h['kategori']} | "
              f"{h['aciklama']} | {h['tutar']:.2f} TL")


def ozet(harcamalar):
    if not harcamalar:
        print("Henüz harcama yok.")
        return
    toplamlar = {}
    for h in harcamalar:
        toplamlar[h["kategori"]] = toplamlar.get(h["kategori"], 0) + h["tutar"]
    for kategori, toplam in sorted(toplamlar.items(), key=lambda x: -x[1]):
        print(f"{kategori}: {toplam:.2f} TL")
    print(f"GENEL TOPLAM: {sum(toplamlar.values()):.2f} TL")


def sil(harcamalar):
    listele(harcamalar)
    if not harcamalar:
        return
    secim = input("Silinecek numara (vazgeçmek için Enter): ").strip()
    if not secim:
        return
    if secim.isdecimal() and 1 <= int(secim) <= len(harcamalar):
        harcamalar.pop(int(secim) - 1)
        kaydet(harcamalar)
        print("Harcama silindi.")
    else:
        print("Geçersiz numara.")


def main():
    harcamalar = yukle()
    islemler = {"1": ekle, "2": listele, "3": ozet, "4": sil}

    while True:
        print("\n--- Harcama Takibi ---")
        print("1) Ekle  2) Listele  3) Özet  4) Sil  0) Çıkış")
        secim = input("Seçiminiz: ").strip()
        if secim == "0":
            print("Görüşmek üzere!")
            break
        if secim in islemler:
            islemler[secim](harcamalar)
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
