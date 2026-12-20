### Raportti agentista

Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?

Kyllä, agentti toteutti flask web-käyttöliittymän ja ja hyödynsi jo olemassa olevaa logiikkaa, sekä lisäsi robot framework testit, toteutti pelin päättymisen viiteen ja kierroshistorian.

Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?

Ohjaamista ei tarvittu, kun selkeät reunaehdot oli kirjattu ohjetiedostoon.

Kuinka hyviä agentin tekemät testit olivat?

Agentin touteuttamat testit olivat pääosin hyviä, mutta agentin itse tekemässä katselmoinnissa ilmeni puutteita lopetuslogiikassa. 

Oliko itse tehtävän muutoksen tekeminen helppoa?

Melko helppoa, VOITTORAJA vakiota piti vain muuttaa viidestä kolmeen ja lisätä voittoero muuttuja ja määritellä sille ehtolause. 

Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?

Katselmointi löysi esimerkiksi siirtojen k, p ja s validoinnin kahdessa paikkaa ja olivat aiheellisia. 

Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?

Noudatti jokseenkin ja ei tarvinnut muuttaa. Agentti ei käyttänyt katselmoinnissa rivinumeroita, joka oli vaatimus.

Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?

Kyllä oli, luokat pysyi kohtuullisen kokoisina ja helppolukuisina. Agentti rakensi web-kerroksen olemassa olevien luokkien päälle, eikä toteuttanut uudelleen pelilogiikkaa web-sovelluksessa.

Mitä uutta opit?

Opin prompt tiedostoista ja tarkoista työohjeista, kuten ei delegointia yms.

Agentin katselmointi:

´´´´
1. Suunnitteluperiaatteet
[P2] Parannetun tekoälyn enemmistövertailu voi valita väärän siirron. tekoaly_parannettu.py käyttää or-ehtoja, jolloin esimerkiksi kiven lukumäärä voi voittaa vertailun, vaikka paperia olisi enemmän. Kommentin kuvaama toiminta edellyttää, että valittu siirtotyyppi on aidosti yleisin. Korjaus: käytä ehtoja k > p and k > s ja p > k and p > s ja lisää tasatilanteille sopiva testi.

[P2] Web-pelin tila on prosessin globaali ja muistissa. web_app.py tallentaa pelit moduulitason sanakirjaan, ja selainistunto säilyttää vain pelin tunnisteen. Pelit voivat kadota palvelimen uudelleenkäynnistyksessä tai päätyä eri työntekijäprosesseissa eri tilaan; lisäksi hylätyt pelit jäävät sanakirjaan, ellei selain aloita uutta peliä. Korjaus: jos sovellusta käytetään usealla työntekijällä tai pidempään, tallenna pelit ja niiden vanheneminen jaettuun tallennukseen.

[P3] Siirtojen sallittu joukko on määritelty kahdessa paikassa. kivi_paperi_sakset.py ja web_app.py ylläpitävät erillisiä k, p, s -validointeja. Ne voivat erkaantua, jos siirtosääntö muuttuu. Korjaus: sijoita sallittujen siirtojen määrittely yhteiseen paikkaan.

2. Testien kattavuus ja laatu
[P2] Toisen pelaajan voittoa ja konsolin lopetusta ei testata. acceptance.robot tarkistaa päättymistilanteet ensimmäisen pelaajan voitoilla, ja nykyinen pytest-tiedosto test_web_app.py testaa web-käyttöliittymää. Näin toisen pelaajan voittajanäyttö sekä konsolin jaetun lopetuslogiikan kutsuminen voivat rikkoutua huomaamatta. Korjaus: lisää testi esimerkiksi tulokselle 1–3 ja konsolipelin päättymiselle.
Nykyiset web-testit kattavat pyydetyt 3–2-, 3–0-, 3–1- ja 4–2-tilanteet. Muutoin testit ovat deterministisiä ja tarkistavat myös päättyneen pelin lisäsiirron eston.

3. Tietoturva
[P2] Flaskin istuntoavain käyttää tunnettua oletusarvoa. web_app.py käyttää kiinteää kehitysavainta, jos SECRET_KEY puuttuu. Tällöin istuntoevästeiden allekirjoitus ei perustu salaisuuteen. Korjaus: vaadi ympäristömuuttuja ei-testikäytössä ja käytä satunnaista avainta.

[P2] Debug-tila on oletuksena päällä. web_app.py käynnistää debug-tilan, ellei FLASK_DEBUG-arvoa erikseen aseteta pois päältä. Palvelin kuuntelee localhostissa, mutta dokumentoitu käynnistyskomento käynnistää silti debuggerin. Korjaus: aseta debug oletuksena pois päältä ja ota se käyttöön vain nimenomaisella kehitysasetuksella.

Pyyntöjen pelimuoto ja siirrot validoidaan palvelinpuolella (/new ja WebPeli.pelaa_kierros), ja Jinja escapettaa HTML-pohjan dynaamiset arvot. Näissä tarkastetuissa kohdissa ei ilmennyt huomautettavaa.
´´´
