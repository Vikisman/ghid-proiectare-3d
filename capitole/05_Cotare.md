# 5. Cotarea

> Cotezi **cum se fabrică și cum se verifică piesa**, nu cum ai desenat-o în CAD.

## 5.1 Reguli de bază (ISO 129-1)

1. **Fiecare dimensiune o singură dată.** Nicio cotă dublată, nici pe aceeași vedere, nici pe vederi diferite.
2. **Nicio cotă lipsă**: piesa trebuie să poată fi construită complet din desen.
3. **Nicio cotă care se poate calcula din altele** (lanț închis). Dacă vrei totuși informația, o pui între paranteze ca **cotă auxiliară**: `(1082)`.
4. Cotele se pun pe vederea care arată **cel mai clar** elementul (diametrul pe secțiune, gaura pe vederea în care e cerc).
5. Nu cota pe linii ascunse.
6. Cotele se citesc de jos și din dreapta (orientarea textului ISO).
7. Unitate implicită: **milimetri**, fără „mm” pe cote.

## 5.2 Elementele unei cote

- Linii ajutătoare (subțiri, cu 1–2 mm dincolo de linia de cotă).
- Linia de cotă cu săgeți (sau puncte / bare oblice când spațiul e mic).
- Valoarea, deasupra liniei de cotă.

## 5.3 Simboluri

| Simbol | Înseamnă | Exemplu |
|---|---|---|
| Ø | Diametru | Ø45 h6 |
| R | Rază | R5 |
| SØ / SR | Diametru / rază sferă | SR10 |
| □ | Pătrat | □40 |
| t= | Grosime (tablă) | t=6 |
| 2×45° sau C2 | Teșitură | 1×45° |
| ⌴ / ⌵ | Lamaj cilindric / conic | ⌵ Ø13×90° |
| ↧ | Adâncime | ↧20 |
| M | Filet metric | M10×1,5 – 6H ↧20 |
| Tr | Filet trapezoidal | Tr24×5 – 7e |
| 4× | Element repetat | 4× Ø9 pe Ø100 |

## 5.4 Cote funcționale vs. cote de fabricație

- **Cota funcțională** = cea care contează pentru funcționare (distanța între două găuri de prindere, lungimea pe care intră un ax în lagăr). Ea se cotează **direct**, cu toleranța ei, nu rezultă din alte cote.
- Restul cotelor se aleg după **procesul de fabricație**: de la fața de bază de la care pornește strungarul, de la marginea de la care pornește laserul.

## 5.5 Sisteme de cotare

- **În lanț (serie)**: cotă după cotă. Erorile se adună. Bun doar când contează distanța dintre elemente vecine.
- **De la o bază (paralelă)**: toate cotele de la aceeași față sau axă. Erorile nu se adună. **Preferat** pentru piese prelucrate.
- **Cu coordonate (ordinate)**: pentru plăci cu multe găuri (laser, CNC).
- **Combinată**: baza pentru elementele funcționale, lanț pentru rest.

## 5.6 Cotarea pieselor de rotație (axe, bucșe)

- Diametrele pe vederea longitudinală, toate cu Ø.
- Lungimile **de la o față de bază** (de regulă un capăt sau un umăr funcțional).
- Canalele de pană: **lățime cu toleranță (N9 / JS9 / P9)** și **adâncime** dată ca `d – t1` pe ax sau `d + t2` în butuc, cu toleranță, pe o secțiune.
- Canalele pentru inele elastice: diametrul fundului, lățimea (H13) și poziția față de un umăr, de obicei într-un detaliu.
- Teșiturile și razele de racordare la umeri.
- Filetele: `M10×1,5 – 6H`, adâncimea filetului și a găurii.

## 5.7 Cotarea pieselor din tablă

- Conturul exterior și găurile, **de la o bază** (de obicei un colț sau axa de simetrie).
- La găuri repetate: `4× Ø9 pe Ø100` sau o rețea cu pas.
- Piese îndoite: cotele **la exteriorul îndoiturii** (sau cum se măsoară ușor în atelier), raza interioară și unghiul.
- Desfășurata: gabaritul, ca verificare.

## 5.8 Cotarea pieselor sudate

- Pe desenul de ansamblu sudat: cote de montaj (poziția pieselor una față de alta), simbolurile de sudură, cotele prelucrate după sudare.
- Pe desenele pieselor componente: doar cotele de debitare și găurire.

## 5.9 Greșeli frecvente

- Lanțuri închise (toate segmentele + lungimea totală) → una dintre ele trebuie să fie auxiliară.
- Diametre cotate pe vederea frontală (cerc), unde se confundă cu raza.
- Cote care se intersectează sau care stau pe piesă.
- Toleranțe puse peste tot (scump) sau nicăieri (piesa nu se potrivește).
- Cote „de CAD” (de la origine abstractă) care nu se pot măsura cu șublerul.
