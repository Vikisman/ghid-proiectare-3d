# 6. Toleranțe, ajustaje și rugozitate

## 6.1 Toleranțe generale – ISO 2768

Se scriu o singură dată, lângă indicator, de exemplu **„ISO 2768-mK”**: litera mică = clasa pentru cote liniare și unghiulare (partea 1), litera mare = clasa pentru toleranțe geometrice (partea 2).

**ISO 2768-1, abateri limită pentru cote liniare (mm):**

| Interval (mm) | f (fină) | m (mijlocie) | c (grosieră) | v (foarte grosieră) |
|---|---|---|---|---|
| 0,5 … 3 | ±0,05 | ±0,1 | ±0,2 | – |
| > 3 … 6 | ±0,05 | ±0,1 | ±0,3 | ±0,5 |
| > 6 … 30 | ±0,1 | ±0,2 | ±0,5 | ±1 |
| > 30 … 120 | ±0,15 | ±0,3 | ±0,8 | ±1,5 |
| > 120 … 400 | ±0,2 | ±0,5 | ±1,2 | ±2,5 |
| > 400 … 1000 | ±0,3 | ±0,8 | ±2 | ±4 |
| > 1000 … 2000 | ±0,5 | ±1,2 | ±3 | ±6 |
| > 2000 … 4000 | – | ±2 | ±4 | ±8 |

- Pentru piese prelucrate (strung, freză) se folosește de obicei **m**.
- Pentru construcții sudate mari: ISO 13920 (clase A, B, C, D pentru lungimi și unghiuri).
- Cotele fără toleranță scrisă primesc automat toleranța generală.

## 6.2 Ajustaje – ISO 286

- Toleranța se scrie cu **literă + cifră**: litera = poziția câmpului (H, h, g, k …), cifra = treapta de precizie IT (6, 7, 8 …). Literă mare = alezaj (gaură), literă mică = arbore.
- **Sistemul alezaj unitar** (cel mai folosit): alezajul e H (abatere inferioară 0), iar ajustajul se alege din arbore.

| Ajustaj | Tip | Folosire tipică |
|---|---|---|
| H11/c11 | Joc mare | Bolțuri, piese care trebuie să se miște liber, cu murdărie |
| H9/d9 | Joc larg | Lagăre de alunecare grosiere, piese ce se montează ușor |
| H8/f7 | Joc de funcționare | Lagăre de alunecare normale, ghidaje |
| H7/g6 | Joc mic, precis | Piese care glisează precis, centrări demontabile |
| H7/h6 | Joc foarte mic / zero | Centrări precise, piese care se montează cu mâna |
| H7/js6, H7/k6 | Intermediar | Rulmenți pe ax, roți dințate cu pană, butuci demontabili |
| H7/n6 | Intermediar strâns | Montaj cu ciocanul de cauciuc / presă ușoară |
| H7/p6 | Presare ușoară | Bucșe presate, piese care nu se demontează des |
| H7/s6 | Presare | Bucșe de bronz presate permanent |

Exemple de valori (μm) dintr-un proiect real:

| Cota | Abateri |
|---|---|
| Ø45 H7 | 0 / +25 |
| Ø45 h6 | 0 / –16 |
| Ø28 H7 | 0 / +21 |
| Ø28 j6 | +9 / –4 |
| Ø80 H8 | 0 / +46 |
| Ø159 H9 | 0 / +100 |

Valorile exacte se iau **întotdeauna din tabelele ISO 286-2** sau din Inventor (când pui toleranța pe cotă, Inventor calculează abaterile).

## 6.3 Toleranțe geometrice (GD&T) – ISO 1101

Se folosesc când forma sau poziția contează mai mult decât dimensiunea:

| Simbol | Nume | Exemplu de folosire |
|---|---|---|
| ⏤ | Rectilinitate | Axe lungi, ghidaje |
| ⏥ | Planeitate | Fețe de așezare, flanșe |
| ○ | Circularitate | Fusuri |
| ⌭ | Cilindricitate | Fusuri lungi, alezaje de lagăr |
| ⟂ | Perpendicularitate | Fața butucului față de alezaj |
| ∥ | Paralelism | Fețe plan-paralele (bucșa distanțier) |
| ∠ | Înclinare | Fețe la unghi |
| ⌖ | Poziție | Găuri de prindere față de baze |
| ◎ | Coaxialitate / concentricitate | Diametre pe același ax |
| ⌯ | Simetrie | Canale de pană față de axă |
| ⌒ | Formă dată a unei linii | Contururi profilate |
| ⌓ | Formă dată a unei suprafețe | Suprafețe profilate, piese turnate |
| ↗ | Bătaie circulară | Axe în rotație |
| ⌰ | Bătaie totală | Axe în rotație, pe toată lungimea |

- Toleranța geometrică se scrie într-un **cadru de toleranță**: simbol | valoare | baze (A, B …).
- **Bazele (datum)** se marchează cu un triunghi și o literă (ISO 5459). Baza = suprafața de la care se măsoară (alezajul, fața de așezare).

## 6.4 Rugozitatea

- Se indică cu **Ra** în μm (ISO 1302; standardul nou e ISO 21920-1). Simbolul de bază e un „V”; cu bară orizontală = cu îndepărtare de material.
- Rugozitatea generală se scrie lângă indicator, iar excepțiile pe suprafețele respective.

| Proces | Ra tipic (μm) |
|---|---|
| Debitare laser / plasmă | 6,3 … 25 |
| Strunjire de degroșare | 6,3 … 12,5 |
| Strunjire de finisare | 1,6 … 3,2 |
| Frezare de finisare | 1,6 … 3,2 |
| Rectificare | 0,2 … 0,8 |
| Lepuire / lustruire | 0,05 … 0,2 |

Pe ce suprafețe pui Ra mic:
- **Ra 0,8**: fusuri pentru simeringuri și rulmenți, alezaje de culisare.
- **Ra 1,6**: alezaje cu ajustaj (H7), fețe de centrare.
- **Ra 3,2**: suprafețe prelucrate obișnuite.

## 6.5 Cât costă precizia

- Fiecare treaptă de precizie în plus crește costul. O toleranță de ±0,01 față de ±0,1 poate dubla timpul de prelucrare.
- Pune toleranțe strânse **numai** unde funcția le cere (alezaje de lagăr, centrări, canale de pană). Restul rămâne pe ISO 2768-m.
