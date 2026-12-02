# 18. Bune practici observate în proiecte reale

Idei adunate din proiecte mai vechi (cadre, transportoare cu melc, scări din tablă, suporturi de motor, instalații). Sunt păstrate doar principiile, fără denumiri de piese sau de firme.

## 18.1 Cod de desen ierarhic

Un sistem de numerotare foarte clar, folosit la proiectele mari:

```
PRODUS-SS.GG.PP
  │     │  │  └─ piesa (00 = ansamblul grupei)
  │     │  └──── grupa / subansamblul de nivel 2 (00 = subansamblul întreg)
  │     └─────── subansamblul de nivel 1
  └───────────── codul produsului
```

Exemplu generic:

| Cod | Ce e |
|---|---|
| PRODUS-00.00.00 | Ansamblul general |
| PRODUS-02.00.00 | Subansamblul 2 |
| PRODUS-02.01.00 | Grupa 1 din subansamblul 2 |
| PRODUS-02.01.03 | Piesa 3 din grupa 1 |
| PRODUS-02.00.05 | Piesa 5 montată direct în subansamblul 2 |

Avantaje:
- Din cod știi imediat **unde se montează piesa**.
- Codurile se sortează singure în ordinea montajului.
- Același cod e numele fișierului, Part Number, numele desenului și al PDF-ului.
- Piesele care apar în mai multe subansambluri păstrează codul de la primul loc unde apar.

Când îl folosești: la produse cu peste ~30 de piese sau cu mai multe niveluri de subansambluri. La proiecte mici ajunge numerotarea simplă `P01, P02 …`.

## 18.2 Desene de ansamblu ușor de citit în atelier

- **Vederi izometrice umbrite**, din 2–3 unghiuri, în loc de vederi ortogonale greu de citit. Sudorul vede imediat ce se pune unde.
- **Repere (balloons)** pe fiecare piesă și **lista de piese** în dreapta-jos, deasupra indicatorului.
- În lista de piese apar **și organele de asamblare** (șuruburi, piulițe, bolțuri cu standardul lor), nu doar piesele fabricate. Montatorul are toată lista pe o singură foaie.
- Motoarele și componentele cumpărate apar cu puterea și turația în descriere.

## 18.3 Indicatorul cu „condiții tehnice”

- În indicator există o casetă **„Condiții tehnice”** cu notele generale valabile pentru toate desenele: toleranțele generale, muchiile teșite, starea suprafețelor.
- Câmpul **Material** din indicator conține și **semifabricatul cu dimensiuni**, de exemplu „S355JR 12×165×520”: materialul + grosimea + gabaritul piesei. Cel care debitează știe exact ce foaie sau bară îi trebuie.
- Câmpul „Subansamblu” arată din ce subansamblu face parte piesa.

## 18.4 Desene pentru piese tăiate la laser

- Pentru piese în arc (segmente de flanșă, inele din mai multe bucăți): cotare **polară** – raze, unghiuri la centru, unghiul dintre găuri, plus coarda totală ca verificare.
- O **vedere izometrică mică** a piesei într-un colț ajută la înțelegerea formei.
- Flanșele mari se pot face din **segmente** tăiate din tablă, apoi sudate sau prinse cu șuruburi, ca să încapă pe foaia de laser și să iasă mai puțin rest.

## 18.5 Fișierele DXF pentru debitare

- **Grosimea în fața numelui**: `T6_...dxf`, `T8_...dxf`. La nesting, toate piesele de aceeași grosime se sortează împreună.
- Un folder **„Debitare”** în proiect, cu toate DXF-urile gata de tăiat, plus o arhivă .zip a lui pentru trimis.
- Piesele simetrice (stânga / dreapta) se fac ca **piesă + oglindire**, cu sufixul `_MIR` sau `_S` / `_D`, ca să nu fie confundate la debitare.
- Pentru lucrările de debitare: câte un folder **pe dată** (`AAAALLZZ`), cu DXF-urile și fișierele de nesting din ziua respectivă. Se găsește ușor ce s-a tăiat și când.

## 18.6 Biblioteca de parametri de tăiere

- Parametrii laserului se țin într-o **bibliotecă organizată pe material**: oțel, inox, aluminiu, tablă zincată, bronz, plus un fișier separat pentru gravare.
- Fiecare fișier de parametri are în nume: **grosimea, materialul, duza și puterea** (de exemplu „10 mm oțel – duză 1,2 dublă – 4000 W”). Duza crește cu grosimea.
- Când găsești parametri buni pentru o grosime nouă, îi salvezi imediat în bibliotecă, cu un nume clar. Așa nu mai pierzi timp cu probe data viitoare.

## 18.7 Biblioteca de componente cumpărate

- Un folder comun cu **modelele 3D ale componentelor folosite des**: lagăre (UCF, UCFL, UCP pe mărimi), motoare, reductoare, roți.
- Fiecare proiect le folosește din bibliotecă, nu le descarcă din nou.
- Desenele cu suporturile de motor se refolosesc: un suport bun pentru o mărime de motor + reductor devine piesă standard a firmei.

## 18.8 Cadre din profile cu BOM de lungimi

- Cadrele făcute cu **Frame Generator** dau automat în BOM, pentru fiecare profil, **lungimea pe bucată și lungimea totală**, plus standardul profilului (de ex. țeavă rectangulară EN 10219 / ISO 10799 40×40×3).
- BOM-ul se exportă în Excel și devine direct lista de debitare.

## 18.9 Versiuni și ordine

- Versiunile unei piese sau ale unui proiect au sufix: `V2`, `V3`. Versiunea veche nu se șterge, se mută în `OldVersions` sau într-un folder de arhivă.
- Dimensiunea principală în numele piesei ajută când ai multe variante: `Teava_L1000`, `Placa_300x200`.
- **Fiecare proiect în folderul lui.** Fișierele lăsate direct în rădăcina folderului de proiecte (piese, DXF-uri, desene amestecate) devin greu de găsit după câteva luni.
- Proiectele terminate se marchează (de ex. sufixul `_Finalizat`) și se arhivează cu tot ce s-a trimis în fabricație.
