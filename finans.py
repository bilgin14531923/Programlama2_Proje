class Islem:
    def __init__(self, miktar, kategori):
        self.__miktar = miktar  # Kapsülleme (Private)
        self.kategori = kategori

    @property
    def miktar(self):
        return self.__miktar

class Gelir(Islem):
    def __str__(self):
        return f"[+] Gelir - {self.kategori}: {self.miktar} TL"

class Gider(Islem):
    def __str__(self):
        return f"[-] Gider - {self.kategori}: {self.miktar} TL"