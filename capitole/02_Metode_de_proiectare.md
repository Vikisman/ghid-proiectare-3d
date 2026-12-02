# 2. Metode (moduri) de proiectare

Nu există o singură metodă corectă. Alegi după mărimea proiectului, cât de mult se va schimba și câte piese depind unele de altele.

## 2.1 Bottom-up (de jos în sus)

- Modelezi **fiecare piesă separat**, apoi le pui în ansamblu.
- Bun pentru: piese standard, piese cumpărate, proiecte mici, piese reutilizate.
- Dezavantaj: dacă se schimbă o dimensiune comună (de exemplu distanța dintre stâlpi), o modifici manual în fiecare piesă.

## 2.2 Top-down (de sus în jos)

- Pornești de la **ansamblu și dimensiunile de gabarit**, apoi creezi piesele „în context”, în funcție de cele vecine.
- Bun pentru: mașini noi, unde piesele trebuie să se potrivească între ele.
- Atenție: legăturile adaptive între piese (o piesă copiază geometria alteia) pot face ansamblul greu și instabil. Folosește-le cu măsură.

## 2.3 Schelet / layout (skeletal modeling) – recomandat pentru mașini

- Faci **o piesă-schelet** (sau o schiță de layout) care conține doar planuri, axe, puncte și schițe cu dimensiunile principale: gabarit, axe de rotație, cote de montaj, cursa.
- Toate piesele importante **își iau referințele din schelet** (Derive / Make Components).
- Schimbi o cotă în schelet → se actualizează toate piesele legate.
- Exemplu: la un dozator cu rotor, scheletul conține axa rotorului, cotele de înălțime ale discurilor, poziția colțurilor cadrului și cursa de reglaj.

## 2.4 Multi-body (mai multe corpuri într-o piesă)

- Modelezi mai multe piese ca **corpuri într-un singur fișier** (de exemplu toate tablele unei carcase), apoi cu **Make Components** le transformi în piese separate.
- Foarte bun pentru: carcase din tablă, cadre sudate, piese care trebuie să se îmbine exact.
- Avantaj: vezi și modifici totul împreună, fără constrângeri de ansamblu.

## 2.5 Modelare directă (direct modeling)

- Muți / rotești / scalezi fețe direct, fără istoric (Inventor: Direct Edit; Fusion: Direct).
- Bun pentru: modele importate (STEP de la furnizori), modificări rapide, concepte.
- Dezavantaj: nu păstrează intenția de proiectare.

## 2.6 Proiectare bazată pe reguli și configurații

- **iLogic / iPart / iAssembly**: o piesă cu mai multe variante (de exemplu cupă Ø150 / Ø200, dozator 2,8 / 5 kg) controlate dintr-un tabel sau din reguli.
- Bun pentru: produse de serie cu variante (de ex. același utilaj în două mărimi).
- Exemplu de regulă iLogic: „dacă doza = 5 kg, atunci H nominal = 177 și diametrul cupei = 150”.

## 2.7 Generatoare și biblioteci

- **Frame Generator**: cadre din profile standard, cu îmbinări și tăieri automate la capete.
- **Design Accelerator**: arbori, pene, angrenaje, lanțuri, rulmenți, cu calcul.
- **Content Center**: șuruburi, piulițe, șaibe, profile, rulmenți standard.
- **Sheet Metal**: piese de tablă cu desfășurată automată.

## 2.8 Cum alegi

| Situație | Metoda recomandată |
|---|---|
| Piesă simplă, independentă | Bottom-up |
| Mașină nouă, multe piese legate | Schelet + bottom-up pentru detalii |
| Carcasă sau cadru sudat | Multi-body sau Frame Generator |
| Familie de produse cu variante | iLogic / iPart |
| Model primit de la furnizor (STEP) | Direct modeling, doar dacă trebuie modificat |

## 2.9 Etapele unui proiect de mașină

1. **Cerințe**: ce face, capacitate, precizie, spațiu, buget, cum se curăță, ce material procesează.
2. **Concept**: schițe de mână, 2–3 variante, alegerea principiului.
3. **Layout / schelet**: dimensiuni principale, poziții de montaj, cursă.
4. **Alegerea componentelor cumpărate**: motoreductor, lagăre, senzori, cu cataloagele producătorului.
5. **Modelare piese și subansambluri**.
6. **Verificări**: interferențe, mișcare pe toată cursa, mase, calcule simple (moment la ax, săgeată).
7. **Documentație**: desene de execuție, BOM, DXF pentru laser, liste de debitare.
8. **Fabricație și montaj**, apoi **corecturi** (revizia următoare).
