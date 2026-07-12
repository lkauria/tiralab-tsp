# Testausdokumentti

## Yksikkötestauksen kattavuusraportti

Testit kattavat 6 algoritmimoduulia sekä koko putken end-to-end-testeillä, yhteensä 24 testillä.

| Tiedosto                | Testejä | Testattu                                      |
| ------------------------ | ------- | --------------------------------------------- |
| `test_graph.py`          | 3       | `euclidean_distance`, `build_distance_matrix` |
| `test_mst.py`            | 3       | `prim_mst`                                    |
| `test_matching.py`       | 6       | `odd_degree_vertices`, `greedy_matching`      |
| `test_multigraph.py`     | 2       | `build_multigraph`                            |
| `test_euler.py`          | 4       | `eulerian_circuit`                            |
| `test_hamilton.py`       | 4       | `hamiltonian_circuit`                         |
| `test_christofides.py`   | 2       | koko Christofides-putki (end-to-end)          |

`visualize.py` ja `main.py` eivät ole yksikkötestattu.

## Mitä on testattu ja miten?

Testit on kirjoitettu Pythonin `unittest`-kirjastolla.

Testatut asiat:

- `euclidean_distance`: etäisyys samaan pisteeseen on 0, ja pisteiden (0,0) ja (3,4) välinen etäisyys on 5.0
- `build_distance_matrix`: etäisyysmatriisin diagonaali on 0 kaikille solmuille
- `prim_mst`: n solmun MST:ssä on n-1 kaarta, algoritmi valitsee halvimman kaaren, tyhjä syöte palauttaa tyhjän listan
- `odd_degree_vertices`: palauttaa oikeat solmut, tulosjoukon koko on aina parillinen
- `greedy_matching`: jokainen solmu esiintyy tuloksessa tasan kerran, lähimmät solmut paritetaan
- `build_multigraph`: multigraafissa on enemmän kaaria kuin MST:ssä, ja jokaisen solmun aste on parillinen
- `eulerian_circuit`: kierros alkaa ja loppuu samaan solmuun, kaikki solmut käydään, tyhjä syöte ja yhden solmun verkko käsitellään oikein
- `hamiltonian_circuit`: jokainen solmu esiintyy kierroksessa tasan kerran, kierroksen pituus on n+1, kierros alkaa ja loppuu samaan solmuun
- `test_christofides.py` (end-to-end): koko putki tuottaa kelvollisen kierroksen 100 satunnaisverkolla. Kierros käy jokaisessa solmussa täsmälleen kerran ja palaa lopuksi lähtösolmuun. Lisäksi 10 satunnaisverkolla (enintään 15 solmua) verrataan tulosta eksaktiin Held-Karp-ratkaisuun. Suhdeluvun tarkistetaan pysyvän enintään arvossa 1,5.

## Minkälaisilla syötteillä testaus tehtiin?

Yksikkötesteissä käytetään pieniä koodatuja syötteitä, esimerkiksi 3-4 solmun verkkoja, joissa kaarten painot ovat tiedossa etukäteen. Näin tulos on helppo laskea käsin ja verrata. Mukana on myös rajatapaukset tyhjälle verkolle ja yhden solmun verkolle.

End-to-end-testeissä (`test_christofides.py`) käytetään satunnaisesti generoituja verkkoja. Rakenteellisen oikeellisuuden tarkistukseen käytetään 100 verkkoa, joissa on 3-50 solmua. Eksaktiin ratkaisuun vertaamiseen käytetään 10 verkkoa, joissa on enintään 15 solmua, koska Held-Karp on eksponentiaalinen. Siemenluku on kiinnitetty, jotta testit ovat toistettavissa eivätkä satunnaisesti epäonnistu.

Manuaalisesti on testattu kahdella dataseteillä:

- 18 Suomen suurinta kaupunkia (EPSG:3067)
- 100 Yhdysvaltain suurinta kaupunkia (EPSG:3857)

## Miten testit voidaan toistaa?

```bash
python -m pytest tests/ -v
```

## Empiirinen testaus: Christofides vs. globaali optimi

Tämä ei ole yksikkötesti, mutta ohjelman suorituksen lopussa tehdään automaattinen laaduntarkistus sillä syötteellä, joka ohjelmalle on annettu.

Kun solmuja on enintään 18, ohjelma laskee kolme lukua ja näyttää ne viimeisessä visualisoinnissa:

1. Christofidesin reitin kokonaispituus
2. Globaalin optimin pituus Held-Karpin algoritmilla (python-tsp-kirjasto)
3. Suhdeluku: Christofides / globaali optimi

Suhdeluku kertoo, kuinka lähellä optimia Christofides on. Arvo 1,0 tarkoittaa optimaalista tulosta. Arvo 1,5 on Christofidesin teoreettinen yläraja minimipainoisella täydellisellä parituksella. Tässä toteutuksessa käytetään ahnetta paritusta, joten 1,5-rajaa ei ole taattu. Käytännössä tulos on silti usein huomattavasti lähempänä optimia.

Vertailu toimii vain enintään 18 solmun syötteillä, koska Held-Karp skaalautuu eksponentiaalisesti (O(n² · 2ⁿ)). Suuremmilla syötteillä visualisoinnissa näytetään vain Christofidesin reitin pituus.

Sama vertailu on automatisoitu myös testeissä (`test_christofides.py`). Testi ajaa 10 satunnaisverkkoa, joissa on enintään 15 solmua, ja tarkistaa, että suhdeluku pysyy enintään arvossa 1,5. Rajaa on tarkistettu manuaalisesti myös laajemmalla otannalla (satoja satunnaisverkkoja), eikä 1,5-raja ylittynyt kertaakaan, joten se on käytännössä turvallinen valinta vaikka ahne paritus ei sitä muodollisesti takaakaan.
