# 1. Principii de modelare 3D parametrică

> Ideea de bază: un model 3D bun nu e doar „forma corectă”, ci forma corectă **construită așa încât să se modifice corect**. Când schimbi o cotă, piesa trebuie să se comporte cum te aștepți.

## 1.1 Intenția de proiectare (design intent)

Înainte de prima schiță, răspunde la trei întrebări:

1. **Ce e funcțional la piesa asta?** Suprafețele care se ating de alte piese, alezajele, găurile de prindere, fețele de așezare.
2. **Ce se va schimba probabil?** Lungimi, numărul de găuri, grosimea tablei, diametrul unui ax.
3. **Față de ce se măsoară?** Axa, o față de bază, planul de simetrie.

Exemplu: la o riglă gradată de reglaj, toate gradațiile se raportează la capătul de jos (`u = 406 – H`). Dacă se mută consola, se schimbă o singură cotă.

## 1.2 Originea și planurile de bază

- Pune **originea piesei într-un punct funcțional**: centrul unui alezaj, axa unui ax, colțul de așezare, planul de simetrie.
- Piesele simetrice se desenează **simetric față de origine** (dreptunghi centrat, nu pornind din colț). Simetria se păstrează automat la modificări.
- Piesele de rotație (axe, bucșe, butuci): **axa piesei = axa Z** a piesei, schiță în planul XZ, revoluție în jurul lui Z.
- Așa, în ansamblu, piesele se aliniază ușor pe planurile de origine.

## 1.3 Schițe complet constrânse

- O schiță e „gata” doar când e **complet constrânsă** (în Inventor: mesajul „Fully Constrained” în bara de jos, liniile își schimbă culoarea).
- Ordinea corectă: **întâi constrângeri geometrice** (orizontal, vertical, paralel, perpendicular, tangent, egal, simetric, coincident), **apoi cote**.
- Folosește **Egal** și **Simetric** în loc de cote repetate.
- Schițe **simple**: o schiță = un contur pentru o operație. Rotunjirile și teșiturile se fac ca operații 3D (Fillet, Chamfer), nu în schiță.
- Nu cota de la muchii care vor dispărea (de exemplu de la o rotunjire).

## 1.4 Ordinea operațiilor (arborele de construcție)

Construiește piesa **cum ar fi fabricată**, de la mare la mic:

1. Forma de bază (extrudare / revoluție / tablă)
2. Formele secundare mari (bosaje, buzunare)
3. Găurile și canalele (comanda **Hole**, nu extrudări circulare: Hole ține minte filetul, lamajul, adâncimea)
4. Filete (comanda **Thread** pe suprafața cilindrică)
5. Rotunjiri și teșituri, **la final**
6. Marcaje, gravări (Mark / Emboss)

Rotunjirile puse devreme fac piesa fragilă la modificări, iar muchiile la care se referă operațiile următoare se pot schimba.

## 1.5 Relația părinte–copil

- Fiecare operație depinde de cele de dinaintea ei (părinți).
- Dacă ștergi sau modifici radical un părinte, copiii devin „bolnavi” (eroare de reconstrucție).
- Regulă: **referă-te la planuri de origine și la operații stabile**, nu la fețe sau muchii create de operații mici.
- Tehnica **BORN** (Base Orphan Reference Node): primele trei planuri și axele de origine sunt „părinții” tuturor schițelor importante, ca piesa să nu depindă de fețe care se pot schimba.

## 1.6 Parametri și relații

- Dă **nume** cotelor importante (`L_ax`, `D_ax`, `H_doza`). În Inventor: în caseta de cotă scrii `L_ax=1082`.
- Leagă cotele între ele cu formule: `D_alezaj = D_ax + 0.5`.
- Parametri de utilizator (Manage → Parameters) pentru valori folosite în mai multe locuri.
- În ansamblu, un parametru poate comanda o mișcare (de ex. `Unghi_rotor`, `H_doza`).

## 1.7 Denumiri și proprietăți

- Denumește operațiile importante în arbore („Canal pana 14”, „Alezaj Ø45 H7”).
- Completează **iProperties**: Part Number, Description, Material, Stock Number, Comments. Din ele se fac automat BOM-ul și indicatorul desenului.
- Convenție de nume pentru fișiere: `P30_Ax.ipt`, `SA4_Cadru.iam`, `PROIECT_Ansamblu_General.iam`. Codul piesei e același în fișier, iProperties, desen și BOM.

## 1.8 O piesă = un material = un proces

- Fiecare piesă trebuie să poată fi făcută dintr-un singur semifabricat, cu un proces clar (laser, strung, freză, profil debitat).
- Dacă o piesă cere două procese foarte diferite (de exemplu tablă laser + strunjire precisă), gândește-te dacă nu e mai bine **două piese sudate sau asamblate**.
- Proiectează ținând cont de **ce poți face în atelier**: de exemplu un laser cu foaie maximă 1500×3000 mm și 20 mm grosime; peste asta se cumpără sau se dă la colaboratori.

## 1.9 Proiectare pentru fabricație și montaj

- **Cât mai puține piese diferite**: aceeași consolă, același șurub, aceeași grosime de tablă unde se poate.
- **Cât mai puține grosimi de tablă și profile** într-un proiect: comanzi mai puțin, ai mai puțin rest.
- **Toleranțe strânse doar unde trebuie** (capitolul 6).
- **Piese care se montează într-un singur fel**: o gaură decalată sau un știft împiedică montajul greșit.
- **Acces pentru scule**: cheie la șurub, pistol la sudură, burghiu la gaură.
- **Reglaje** acolo unde lanțul de cote e lung: găuri ovale, șaibe de calibrare, piulițe pe bară filetată.
- **Piese standard** în loc de piese desenate de tine (rulmenți, lagăre, șuruburi, pene).
- Gândește montajul și **demontajul** pentru întreținere: ce se uzează trebuie să se schimbe ușor.

## 1.10 Greșeli frecvente

| Greșeală | De ce e rea | Ce faci în schimb |
|---|---|---|
| Schițe neconstrânse | Forma „fuge” la modificări | Constrângeri + cote până la Fully Constrained |
| Cote de la muchii rotunjite | Se strică la modificarea razei | Cotezi de la fețe sau planuri |
| Totul într-o singură schiță uriașă | Greu de modificat și de depanat | O schiță pe operație |
| Găuri făcute cu Extrude Cut | Nu au informație de filet, lamaj, adâncime | Comanda Hole |
| Fără iProperties | BOM și desene goale | Completezi la crearea piesei |
| Dimensiuni „frumoase” fără funcție | Toleranțe și cost inutile | Cotezi după funcție |
