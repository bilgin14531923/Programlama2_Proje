from finans import Gelir, Gider
from yonetim import ButceYonetimi

def ana_dongu():
    butce = ButceYonetimi()
    while True:
        print("\n1. Gelir Yaz | 2. Gider Yaz | 3. Rapor | 4. Çıkış")
        secim = input("Seçiminiz: ")
        
        if secim == "4": break
        if secim in ["1", "2"]:
            mik = float(input("Miktar: "))
            kat = input("Kategori: ")
            islem = Gelir(mik, kat) if secim == "1" else Gider(mik, kat)
            butce.islem_ekle(islem)
        elif secim == "3":
            g, d, n = butce.hesapla()
            print(f"\nToplam Gelir: {g} TL | Toplam Gider: {d} TL\nNET DURUM: {n} TL")

if __name__ == "__main__":
    ana_dongu()