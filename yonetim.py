class ButceYonetimi:
    def __init__(self):
        self.islemler = []

    def islem_ekle(self, islem):
        self.islemler.append(islem)

    def hesapla(self):
        gelirler = sum(i.miktar for i in self.islemler if i.__class__.__name__ == 'Gelir')
        giderler = sum(i.miktar for i in self.islemler if i.__class__.__name__ == 'Gider')
        return gelirler, giderler, gelirler - giderler