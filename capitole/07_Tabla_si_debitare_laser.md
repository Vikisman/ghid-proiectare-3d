# 7. Tablă și debitare laser

## 7.1 Modelarea pieselor din tablă în Inventor

- Pornești din șablonul **Sheet Metal (mm).ipt**, nu din piesa standard.
- Setezi grosimea, materialul și **regula de îndoire** (Sheet Metal Defaults / Styles).
- Comenzi de bază:
  - **Face**: placa plană dintr-o schiță închisă (piese debitate fără îndoire).
  - **Flange**: îndoire pe o muchie.
  - **Contour Flange**: profil deschis (U, Z, L) extrudat.
  - **Contour Roll**: tablă rulată (manta, inel, țeavă din tablă).
  - **Cut / Hole / Corner Seam / Bend Relief**.
- **Flat Pattern** (desfășurata) se creează la final și din ea se exportă DXF-ul.
- Chiar și piesele plane (fără îndoiri) se fac ca **Sheet Metal**: obții direct desfășurata și DXF-ul.
- Platbanda tăiată la laser (de exemplu nervurile P37 și P38) se modelează tot ca tablă, cu Flat Pattern.

## 7.2 Desfășurata și factorul K

- La îndoire, fibra exterioară se întinde și cea interioară se comprimă. **Fibra neutră** își păstrează lungimea.
- Poziția ei e dată de **factorul K**: K = distanța fibrei neutre de la interior / grosime. De obicei 0,3–0,5. Inventor pornește de la 0,44.
- Lungimea desfășurată depinde de K, de rază și de unghi. **Calibrează K cu abkantul tău**: îndoi o probă, o măsori, corectezi K în stilul de tablă.

## 7.3 Reguli de proiectare pentru îndoire

| Regulă | Valoare orientativă |
|---|---|
| Rază interioară minimă (oțel S235, la rece) | ≈ 1 × t |
| Lungime minimă de flanșă | ≈ 3–4 × t + raza (depinde de deschiderea matriței V, de obicei V ≈ 6–8 × t) |
| Distanța gaură – îndoire | ≥ 2 × t + raza, altfel gaura se deformează |
| Degajare la colț (bend relief) | lățime ≥ t, adâncime ≥ raza + t |
| Îndoiri apropiate | distanța între ele ≥ lungimea minimă de flanșă |

Valorile exacte depind de abkant și de matrițe: verifică-le cu atelierul.

## 7.4 Reguli pentru debitarea laser

- **Diametru minim de gaură** ≈ grosimea tablei (la oțel); sub această valoare, găurile ies conice sau neregulate și se dau cu burghiul.
- Distanța minimă între găuri sau între gaură și margine ≈ 1–1,5 × t.
- Găurile tăiate cu laserul **nu sunt alezaje precise**: au conicitate și abateri de câteva zecimi pe grosimi mari. Pentru H7 / H8 se lasă cu adaos și se prelucrează mecanic.
- Pentru filete: gaura laser la diametrul de burghiu (de exemplu Ø8,5 pentru M10) doar la tablă subțire; la tablă groasă se găurește și se filetează.
- **Gravarea** (marcaje, gradații, coduri de piesă): în Inventor cu comanda **Mark**. Marcajul apare în DXF pe un strat separat, pe care laserul îl gravează, nu îl taie.
- **Limitele mașinii**: fiecare laser are o foaie maximă și o grosime maximă (de exemplu **1500 × 3000 mm** și **20 mm** la oțel). Piesele mai mari se fac din bucăți; cele mai groase se cumpără sau se dau la colaboratori.
- Așează piesele pe foaie (**nesting**) ca să ai cât mai puțin rest. Inventor are pentru asta **Inventor Nesting** (șablonul `Standard (mm).inest`): pune desfășuratele pe foaie și exportă DXF-ul foii întregi. Se poate face și în programul laserului.

## 7.5 DXF pentru laser

- Exporți **desfășurata**, la scara 1:1, în mm.
- Straturi separate: contur exterior, contururi interioare, linii de îndoire (care **nu** se taie), gravare.
- Verifică DXF-ul înainte de debitare: contururi închise, fără linii dublate, fără cote sau text care s-ar tăia.
- Numele fișierului = codul piesei + grosimea + materialul: `P06_ConsolaSurubReglaj_S235_6mm.dxf`.

## 7.6 Tablă rulată

- Mantale, țevi, inele: **Contour Roll** sau Contour Flange pe un arc.
- Diametrul se dă **la interior sau la exterior**, clar specificat; lungimea desfășurată = π × diametrul fibrei neutre.
- Pentru inele „pe cant” (platbandă rulată pe muchie, ca P37): se debitează fâșia la laser și se rulează pe valțuri sau pe dispozitiv.
