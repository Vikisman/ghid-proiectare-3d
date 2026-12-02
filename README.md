# Ghid de proiectare 3D

Depozit de cunoștințe pentru proiectare mecanică 3D: principii de modelare, metode de proiectare, desene de execuție, cotare, toleranțe, tablă, sudură, prelucrări mecanice, materiale și un flux de lucru complet, de la concept la fabricație.

Scris pentru Autodesk Inventor (2025), dar principiile se aplică la orice program CAD parametric.

## Cuprins

| Nr. | Capitol | Despre |
|---|---|---|
| 01 | [Principii de modelare 3D](capitole/01_Principii_modelare_3D.md) | Intenția de proiectare, schițe constrânse, ordinea operațiilor, parametri |
| 02 | [Metode de proiectare](capitole/02_Metode_de_proiectare.md) | Bottom-up, top-down, schelet, multi-body, configurații, etapele unui proiect |
| 03 | [Ansambluri](capitole/03_Ansambluri.md) | Constrângeri, verificări, structura BOM, construcții sudate |
| 04 | [Desene de execuție](capitole/04_Desene_de_executie.md) | Formate, vederi, linii, ce trebuie să conțină, revizii |
| 05 | [Cotare](capitole/05_Cotare.md) | Reguli ISO, simboluri, cote funcționale, sisteme de cotare |
| 06 | [Toleranțe, ajustaje, rugozitate](capitole/06_Tolerante_ajustaje_rugozitate.md) | ISO 2768, ISO 286, GD&T, Ra |
| 07 | [Tablă și debitare laser](capitole/07_Tabla_si_debitare_laser.md) | Sheet Metal, factorul K, reguli de îndoire, DXF |
| 08 | [Construcții sudate și profile](capitole/08_Constructii_sudate_si_profile.md) | Cadre, tăierea capetelor, simboluri de sudură |
| 09 | [Piese strunjite și frezate](capitole/09_Piese_strunjite_si_frezate.md) | Semifabricate, pene, inele elastice, desene pentru colaboratori |
| 10 | [Elemente standard](capitole/10_Elemente_standard.md) | Șuruburi, găuri de trecere, lagăre, motoreductoare |
| 11 | [Materiale](capitole/11_Materiale.md) | Oțeluri, inox, aluminiu, bronz, plastice |
| 12 | [Flux de lucru](capitole/12_Flux_de_lucru.md) | Organizarea fișierelor, pași, procese, BOM |
| 13 | [Checklist înainte de fabricație](capitole/13_Checklist_verificare.md) | Verificări pentru model, desen, tablă, liste |
| 14 | [Inventor – comenzi utile](capitole/14_Inventor_comenzi_utile.md) | Șabloane, comenzi, scurtături |
| 15 | [Automatizare cu Python](capitole/15_Automatizare_Inventor_Python.md) | API COM, exemplu de cod, ce se poate automatiza |
| 16 | [Bibliografie](capitole/16_Bibliografie.md) | Cărți, standarde, cursuri, resurse online |
| 17 | [Glosar român – englez](capitole/17_Glosar_RO_EN.md) | Termenii din Inventor |
| 18 | [Bune practici din proiecte reale](capitole/18_Bune_practici_din_proiecte.md) | Cod de desen ierarhic, desene de atelier, DXF, biblioteci, ordine |

## Instalare ca kit

Pentru un calculator nou: [INSTALARE.md](INSTALARE.md) – un script (`install.ps1`) pregătește Python, Git și structura de proiect, iar skill-ul din `kit/` se încarcă în orice cont Claude.

## Lucrul cu Claude

Folderul [`lucru-cu-claude/`](lucru-cu-claude/README.md) explică ce programe, extensii și repository-uri îți trebuie ca să proiectezi în Inventor împreună cu Claude (scripturi Python, desene și BOM generate automat), plus o bibliotecă Python de pornire testată.

## Cum se folosește

- Citește capitolele 01–06 în ordine; ele sunt baza.
- Capitolele 07–11 sunt de consultat când proiectezi o piesă de acel tip.
- Capitolul 18 are idei de organizare luate din proiecte reale.
- Capitolul 13 se parcurge **de fiecare dată** înainte de a trimite ceva la fabricație.

## Atenție

Valorile din tabele (toleranțe, materiale, reguli pentru tablă) sunt **orientative**. Pentru fabricație se verifică în standardul în vigoare, în catalogul furnizorului sau cu atelierul.

## Cum se adaugă informații

- Un capitol = un fișier Markdown în `capitole/`, numerotat (`18_Subiect.md`).
- Se adaugă în cuprinsul de mai sus.
- Imaginile se pun în `imagini/` și se leagă cu `![descriere](../imagini/fisier.png)`.
