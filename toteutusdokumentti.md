## Toteutusdokumentti

### Ohjelman yleisrakenne

Ohjelma toteuttaa Christofidesin approksimaatioalgoritmin kauppamatkustajan ongelmaan (TSP). Ohjelma on jaettu tiedostoihin tehtävän mukaan:

src/algorithm/

- `graph.py`: laskee etäisyydet solmujen välille etäisyysmatriisiksi
- `mst.py`: rakentaa minimivirityspuun listamuotoon (MST)
- `matching.py`: parittaa parittomien solmujen joukon
- `multigraph.py`: yhdistää MST:n ja parituksen yhteen multigraafiin
- `euler.py`: luo Euler-kierroksen
- `hamilton.py`: muodostaa Hamiltonin kierroksen

Vertailua varten on erillinen tiedosto:

- `exact.py`: kutsuu python-tsp-valmiskirjaston Held-Karp -toteutusta eksaktin optimaalisen reitin laskemiseen. Tämä ei ole osa Christofidesin algoritmia.

src/

- `visualize.py`: piirtää havainnoillistavat kuvat
- `main.py`: kutsuu yllä olevia tiedostoja järjestyksessä

tests/

- noudattavat algoritmien tiedostonimiä
- `test_christofides.py`: end-to-end-testit koko putkelle satunnaisverkoilla

---

### Algoritmin vaiheet

**0. Etäisyysmatriisi**

Lasketaan kaikkien solmujen väliset etäisyydet euklidisella kaavalla. Tulos on n x n -matriisi.

**1. Minimivirityspuu (MST)**

Käytetään Primin algoritmia. Se rakentaa puun käymällä solmuja läpi yksi kerrallaan ja valitsemalla aina pienimmän painon kaaren puun ulkopuolelle. Palautetaan vierekkäisyyslista.

**2. Parittomat solmut**

Katsotaan mitkä solmut ovat yhteydessä parittomaan määrään muita solmuja. Näitä solmuja täytyy olla aina parillinen määrä (matemaattinen fakta).

**3. Ahne paritus (matching)**

Paritetaan parittomien solmujen joukko. Käytetään ahnetta algoritmia: valitaan toistuvasti lähimpien parittomien solmujen pari. Tulos ei ole optimaalinen.

Huom: Christofidesin 1,5-approksimaatiotakuu pätee vain minimipainoisella täydellisellä parituksella (Edmondsin blossom). Tässä käytetty ahne paritus ei takaa 1,5-rajaa, joten toteutus on ilman tätä takuuta oleva heuristiikka. Käytännössä tulos on silti yleensä lähellä optimia.

**4. Multigraafi**

Yhdistetään MST:n kaaret ja parituskaaret. Sama kaari voi esiintyä kahdesti. Tämä takaa, että jokaisen solmun aste on parillinen, mikä on Euler-kierroksen edellytys.

**5. Euler-kierros**

Käytetään Hierholzerin algoritmia. Se kulkee multigraafin kaaret läpi niin, että jokainen kaari käydään tarkalleen kerran. Tuloksena on lista solmuista järjestyksessä.

**6. Hamiltonin kierros**

Käydään Euler-kierros läpi ja jätetään pois solmut, jotka on jo vierailtu. Tuloksena on lyhyempi reitti, joka käy jokaisessa solmussa kerran.

**7. Vertailu eksaktiin (pienillä syötteillä)**

Jos solmuja on enintään 18, lasketaan optimaalinen reitti Held-Karpin algoritmilla (python-tsp-kirjasto). Held-Karp käynnistetään omassa taustasäikeessään heti alussa, jotta se ehtii laskea samaan aikaan kun käyttäjä katselee Christofidesin vaiheita. Viimeisessä visualisoinnissa näytetään Christofidesin tulos, optimaalinen tulos ja niiden suhde.

Sama vertailu on automatisoitu myös testeissä, ks. testausdokumentti.md.

---

### Aika- ja tilavaativuudet

| Vaihe                      | Aikavaativuus |
| -------------------------- | ------------- |
| Etäisyysmatriisi           | O(n²)         |
| Primin MST                 | O(n²)         |
| Parittomien etsintä        | O(n)          |
| Ahne paritus               | O(n²)         |
| Multigraafin rakentaminen  | O(n)          |
| Euler-kierros (Hierholzer) | O(E)          |
| Hamiltonin kierros         | O(n)          |
| Held-Karp (eksakti)        | O(n² · 2ⁿ)   |

Euler-kierroksen aikavaativuus on O(E), missä E on kaarien määrä. Multigraafissa on MST:n n-1 kaarta ja parituksen enintään n/2 kaarta, joten E = O(n) ja vaativuus on käytännössä O(n).

Koko algoritmin aikavaativuus on O(n²), koska etäisyysmatriisi ja Primin algoritmi dominoivat. Held-Karp on eksponentiaalinen, joten sitä käytetään vain pienillä syötteillä (enintään 18 solmua) vertailun vuoksi.

Tilavaativuus on O(n²) etäisyysmatriisin takia.

Minimipainoisella täydellisellä parituksella Christofides takaisi, että löydetty reitti on enintään 1,5-kertainen optimaaliseen nähden. Tässä toteutuksessa käytetään kuitenkin ahnetta paritusta, joten tämä takuu ei päde (ks. vaihe 3 ja puutteet).

---

### Puutteet ja parannusehdotukset

- Ahne paritus ei ole optimaalinen. Täydellinen paritus (esim. Edmondsin blossom -algoritmi) antaisi paremman tuloksen, mutta on monimutkaisempi toteuttaa.
- Primin algoritmin voisi nopeuttaa kekoon perustuvaksi O(n log n) -ratkaisuksi.

---

### Tekoälyn käyttö

Työssä on käytetty Claude-kielimallia (Anthropic) koodin kirjoittamisessa, parantamisessa ja debuggaamisessa. Vaikka koodi on kirjoitettu itse, suuri osa Christofidesin toteutuksesta pohjaa tekoälyn antamiin ratkaisuehdotuksiin, joita on lähdetty hiomaan. Malli on myös auttanut visualisoinnissa ja algoritmien rakenteen selittämisessä. Kaikki koodi on kuitenkin kirjoitettu ja ymmärretty itse, vaikka tekoäly olisi sitä ehdottanutkin.

Testidata on luotu Claudella.

---

### Lähteet

- Christofidesin algoritmi: https://en.wikipedia.org/wiki/Christofides_algorithm
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4. painos). The MIT Press.
- Christofides, N. (1976). Worst-case analysis of a new heuristic for the travelling salesman problem.
- Hierholzerin algoritmi: https://en.wikipedia.org/wiki/Eulerian_path
