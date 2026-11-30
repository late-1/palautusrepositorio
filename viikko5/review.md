Mitä huomioita Copilot teki koodistasi?

Copilot huomautti testikattavuuden puutteesta refaktoroinnin jälkeen. Olemassa olevat yksikkötestit testaavat vain oletusarvoisia pelaajien nimiä ("player1" ja "player2"). Koska refaktorointi muutti koodia niin, että etu- ja voittotilanteet (Advantage ja Win for) käyttävät dynaamisesti konstruktorille annettuja pelaajien nimiä, tämä uusi toiminnallisuus jää nykyisillä testeillä todentamatta.

Olivatko ehdotetut muutokset hyviä?

Kyllä, jos koodiin lisätään uutta tai korjattua logiikkaa, sitä vastaavat testit tulisi myös lisätä, jotta mahdolliset regressiot havaitaan.

Kuinka hyödylliseksi koit Copilotin tekemän katselmoinnin?

Katselmointi oli erittäin hyödyllinen. Se ei takertunut pelkkään koodin tyyliin, vaan tunnisti suoraan muuttuneen toiminnallisuuden ja testikattavuuden välisen epäsuhdan.

Huomasiko Copilot jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?

Huomasi, kun refaktoroinnin pääpaino oli koodin siistimisessä ja vanhojen testien läpäisyssä, uusien testitapausten kirjoitteminen kustomoiduille pelaajanimille olisi helposti jäänyt tekemättä.


Miltä Copilotin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?

Tekoälyn antama palaute tuntuu täysin objektiiviselta, joten sitä ei ota henkilökohtaisesti. kynnys ottaa kritiikki vastaan on matalampi.

Jos katselmoijana olisi ihminen palautteen antamisessa tulisi huomioida ainakin seuraavia:

- sävy 
- perustelut
- positiivinen palaute
