from tuomari import Tuomari


class KiviPaperiSakset:
    def pelaa(self):
        self._aloita_peli()
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while (
            self._onko_ok_siirto(ekan_siirto)
            and self._onko_ok_siirto(tokan_siirto)
            and not tuomari.peli_paattynyt()
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if tuomari.peli_paattynyt():
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)
        if tuomari.peli_paattynyt():
            print(f"Peli päättyi. Voittaja: {tuomari.voittaja()}!")

    def _aloita_peli(self):
        pass

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
