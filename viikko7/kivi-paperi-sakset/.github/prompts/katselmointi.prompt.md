---
description: Katselmoi koko projektin lähdekoodi ja testit suunnittelun, testien laadun sekä tietoturvan näkökulmasta ja raportoi löydökset ilman muutosten tekemistä.
---

# Koodikatselmointi

Tee kattava koodikatselmointi tälle projektille ja raportoi löydökset suomeksi.

## Työskentelytapa

Noudata seuraavia sääntöjä tarkasti:

- **Koko projektin laajuus:** Katselmointi kohdistuu koko projektiin. Älä rajaa katselmointia `git diff` -muutoksiin tai viimeisimpiin committeihin.
- **Tiedostoluettelo ensin:** Muodosta katselmoinnin alussa kattava luettelo projektin kaikista lähdekoodi- ja testitiedostoista (sekä sovelluksen toiminnan kannalta olennaisista konfiguraatio- ja pohjatiedostoista, kuten `pyproject.toml` ja HTML-pohjat) ja käy jokainen tiedosto läpi ennen raportin kirjoittamista.
- **Ei delegointia:** Tee katselmointi kokonaan itse. Älä delegoi katselmointia tai tiedostojen lukemista aliagenteille.
- **Vain luku:** Älä muuta, luo tai poista yhtään projektin tiedostoa katselmoinnin aikana. Raportoi vain löydökset ja korjausehdotukset.

## Tarkasteltavat näkökulmat

Käy jokainen seuraavista näkökulmista huolellisesti läpi:

### 1. Suunnitteluperiaatteet (osa 4)
- **Toisteisuus (DRY):** Onko pelilogiikkaa, syötteen validointia, voittajan päättelyä tai pistelaskua kopioitu eri moduuleihin sen sijaan, että olemassa olevaa koodia hyödynnettäisiin?
- **Turhat riippuvuudet ja kytkös:** Ovatko moduulit ja luokat turhan tiukasti kytkeytyneitä toisiinsa? Käytetäänkö riippuvuuksia tai kirjastoja, joita ei oikeasti tarvita?
- **Vastuunjako ja selkeys:** Onko jokaisella luokalla ja funktiolla selkeä, yksi vastuu, ja onko olemassa olevaa luokkarakennetta (`KiviPaperiSakset`, `Tuomari`, tekoälyluokat, `peli_tehdas`) noudatettu siististi?

### 2. Testien kattavuus ja laatu
- **Kattavuus:** Katetaanko sekä konsoli- että web-käyttöliittymän keskeiset polut, pelimuodot ja reunatapaukset (erityisesti pelin päättyminen: vähintään 3 voittoa ja 2 voiton johto, jatkopeli tilanteessa 3–2, lisäsiirtojen estäminen päättyneeseen peliin, uuden pelin aloitus)?
- **Laatu ja ylläpidettävyys:** Ovatko Robot Framework -testit (ja mahdolliset muut testit) luettavia, itsenäisiä, deterministisiä ja vapaita turhasta toistosta? Onko testien nimitys selkeä ja tarkistavatko ne oikeita asioita?

### 3. Tietoturva
- **Debug-tila:** Onko web-sovellus (esim. Flask) käynnistetty `debug=True`-asetuksella tai muuten tuotantoon sopimattomasti?
- **Salaisuudet:** Onko koodissa kovakoodattuja salaisuuksia, kuten kovakoodattuja `secret_key`-arvoja, salasanoja tai API-avaimia?
- **Syötteen validointi:** Validoidaanko kaikki käyttäjän syötteet (esim. siirrot `k`/`p`/`s`, pelimuodon valinta, lomakedata) palvelinpuolella ennen käsittelyä? Onko koodissa injektio-, XSS- tai virheenkäsittelyriskejä?

## Raportin muoto

Esitä raportti seuraavalla rakenteella:

1. Käsittele **jokainen näkökulma omassa osiossaan** (`## 1. Suunnitteluperiaatteet`, `## 2. Testien kattavuus ja laatu`, `## 3. Tietoturva`).
2. Kirjaa jokaisesta löydöksestä:
   - **Tiedosto ja rivit** (esim. `src/app.py`, rivit 12–18)
   - **Kuvaus** ongelmasta tai kehityskohteesta
   - **Korjausehdotus** (konkreettinen ja lyhyt)
3. Jos jostain näkökulmasta ei löydy huomautettavaa, **kerro se selkeästi perusteluineen** (mitä tarkistit ja miksi se on kunnossa).
4. Lisää raportin loppuun osio `## Läpikäydyt tiedostot`, jossa luettelet jokaisen katselmoimasi tiedoston polun.