
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTORAJA = 3
    VOITTOERO = 2

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self.kierroshistoria = []

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            tulos = "Tasapeli"
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            tulos = "Ensimmäinen pelaaja"
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1
            tulos = "Toinen pelaaja"

        self.kierroshistoria.append({
            "numero": len(self.kierroshistoria) + 1,
            "ensimmainen": ekan_siirto,
            "toinen": tokan_siirto,
            "tulos": tulos,
        })

    def peli_paattynyt(self):
        return self.voittaja() is not None

    def voittaja(self):
        ero = abs(self.ekan_pisteet - self.tokan_pisteet)

        if self.ekan_pisteet >= self.VOITTORAJA and ero >= self.VOITTOERO:
            return "Ensimmäinen pelaaja"
        if self.tokan_pisteet >= self.VOITTORAJA and ero >= self.VOITTOERO:
            return "Toinen pelaaja"
        return None

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
