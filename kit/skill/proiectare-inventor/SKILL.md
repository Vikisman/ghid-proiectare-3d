---
name: proiectare-inventor
description: Proiectare mecanică în Autodesk Inventor comandat din Python (COM) – piese solide și din tablă, ansambluri, verificare de interferențe, desene de execuție IDW cotate, export PDF și DXF, BOM cu lungimi de debitare, imagini și video de prezentare. Folosește acest skill de fiecare dată când utilizatorul cere să modelezi, modifici, cotezi sau exporți ceva în Inventor (.ipt, .iam, .idw), să faci desene de execuție, liste de materiale, desfășurate pentru laser sau verificări de montaj, chiar dacă nu spune „Python” sau „API”.
---

# Proiectare în Inventor prin Python

Lucrezi pe calculatorul utilizatorului (Windows) prin comenzi PowerShell și fișiere în folderul de proiect conectat. Inventor e comandat prin API-ul COM, din scripturi Python cu `pywin32`. Utilizatorul vede rezultatul în Inventor și în fișierele pe care i le trimiți.

## 1. Înainte de orice

1. Află folderul proiectului și structura lui. Dacă nu există, propune-o:
   `_scripts/` (scripturi + log-uri), `Piese/`, `Ansambluri/`, `Achizitionate/`, `Desene/` (+ `PDF/`), `Documentatie/` (pe revizii).
2. Copiază `scripts/inventor_lib.py` din acest skill în `_scripts/` dacă nu e deja acolo și construiește peste el. Biblioteca se conectează la Inventor (îl pornește dacă e închis), găsește singură șabloanele metrice și are funcții pentru piese, tablă, material, ansambluri (`place`), interferențe (`interferences`), desene (`new_drawing`, `add_views`, `dimension_views`, `add_parts_list`), export DXF/PDF, `pdf_to_png` și BOM în Excel (`export_bom_xlsx`). `scripts/exemplu_ansamblu.py` arată tot lanțul și e testat.
3. Întreabă de limitele atelierului dacă nu le știi: laser (foaie și grosime maximă), abkant, ce se face la strung / freză și ce se cumpără. Ele decid cum împarți piesele.
4. Reține regulile utilizatorului din conversație (de ex. „nu exporta DXF până la final”, „nu atinge proiectul X”) și respectă-le până le schimbă el.

## 2. Cum rulezi scripturile

- Scrie fiecare modificare ca **script nou** în `_scripts/` (de ex. `reglaj_bara.py`), care scrie un **log** (`*_log.txt`). Scriptul rămâne ca istoric și poate fi rulat din nou.
- Unitățile API sunt **centimetri**. Funcțiile din bibliotecă primesc mm; expresiile text pot fi `"15 mm"`.
- Pune `inv.SilentOperation = True` la început și `False` la final (în `finally`), ca să nu apară dialoguri.
- Rulează scripturile lungi în fundal (`Start-Process python -ArgumentList "x.py" -WindowStyle Hidden`) și urmărește log-ul. O comandă PowerShell are timp limitat; sarcinile lungi se verifică periodic.
- Un fișier deschis în Inventor nu poate fi suprascris cu `SaveAs`: folosește `save_as(doc, cale)` din bibliotecă, care îl închide întâi.
- Ține o listă cu documentele create și închide-le în `finally`, în ordine inversă (desene, ansambluri, piese). Un ansamblu rămas deschis ține piesele încărcate, iar rularea următoare eșuează la `SaveAs`.
- Valorile enumerărilor (tipuri de documente, operații, orientări de vedere) le găsești în API Help sau citind type library-ul Inventor cu `pythoncom`.

## 3. Reguli de modelare

- Originea piesei într-un punct funcțional (axa, centrul alezajului, planul de simetrie). Piesele de rotație: axa piesei = Z.
- Piesele tăiate la laser (inclusiv platbanda și plăcile groase) se fac ca **Sheet Metal**, ca să aibă desfășurată și DXF.
- Completează iProperties: Part Number, Description, material, observații în Comments. Din ele ies BOM-ul și indicatorul.
- Piesele cumpărate: model simplificat + BOM Structure = **Purchased**.
- După orice modificare de geometrie: **verifică interferențele** (`interferences(cd)`; listă goală = fără interferențe) în toate pozițiile de funcționare (comandă parametrii de mișcare) și raportează rezultatul.
- Ce schimbi doar pentru vizualizare (culori, piese ascunse) nu se salvează: închide ansamblul fără salvare și spune-i utilizatorului să facă la fel.

## 4. Desene de execuție

- Șablonul `ISO.idw`. Vederi: bază + proiectate (`add_views`), secțiuni pentru interior, detalii pentru canale mici. La ansambluri, `add_parts_list` pune lista de piese din BOM.
- `dimension_views(sheet, views)` cotează automat: gabarit, diametre (n× pentru găuri identice), distanța dintre găurile extreme, poziția găurilor singure, semne de centru. Nu pune raze, teșituri, adâncimi, filete, toleranțe sau rugozități: pe acestea le adaugi separat, după regulile de mai jos, cu `GeneralDimensions` din API. Verifică întotdeauna ce a ieșit (cotele întoarse de funcție și PDF-ul ca imagine): o cotă automată e corectă ca valoare, dar poate să nu fie cota funcțională de care are nevoie atelierul.
- Cotează după fabricație și funcție, nu după cum ai modelat. Regulile complete: `references/cotare.md`. Toleranțe, ajustaje, rugozitate: `references/tolerante.md`.
- Piese strunjite: diametre cu toleranță pe secțiune, canale de pană și inele elastice complet cotate (`references/piese_strunjite.md`). Notează „se prelucrează după sudare” unde e cazul.
- **După export, verifică fiecare PDF ca imagine** (`pdf_to_png` din bibliotecă, cu PyMuPDF, pe calculatorul utilizatorului; apoi te uiți la fiecare PNG). Plasarea automată suprapune uneori texte sau ia cote de pe muchia greșită; corectează și exportă din nou.
- Pentru piese care lucrează împreună cu joc sau ajustaj, oferă și un desen de ansamblu cu secțiune, listă de piese și notele de funcționare.

## 5. Tablă, DXF, BOM

- DXF-ul se exportă din **desfășurată**, pe straturi separate (contur, contur interior, îndoiri). Funcția `export_flat_dxf` din bibliotecă face asta. Reguli de proiectare pentru tablă: `references/tabla_laser.md`.
- Numele DXF: cod piesă + grosime (+ cantitate), de ex. `P06_6mm_x8.dxf`.
- `export_bom_xlsx` scrie BOM-ul de bază (poziție, cod, denumire, material, bucăți, masă). BOM-ul util pentru atelier are foi separate: rezumat de comandă, profile (lungime totală + plan de tăiere pe bare de 6 m, cu tăietura de 2–3 mm), tablă pe grosimi (m² și kg), semifabricate cu adaosuri, piese cumpărate, organe de asamblare, lista completă de piese.

## 6. Comunicarea cu utilizatorul

- La început, o propoziție despre ce urmează să faci. Pentru sarcini lungi, o listă de pași.
- La final: ce s-a schimbat (piese, cote, mase), rezultatul verificărilor (interferențe, PDF-uri verificate), fișierele produse și **ce trebuie să verifice el în realitate** (de ex. poziția găurilor pe un reductor livrat).
- Valorile din standarde și cataloage se verifică; dacă o valoare e estimată, spune asta.
- Înainte de a trimite ceva la fabricație, parcurge `references/checklist.md`.
