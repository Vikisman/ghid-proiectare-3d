# 12. Fluxul de lucru (din experiența unui proiect de mașină)

## 12.1 Organizarea fișierelor

```
NUME_PROIECT/
├── Piese/              # .ipt – câte un fișier pe piesă (P01_..., P02_...)
├── Ansambluri/         # .iam – subansambluri (SA1_..., SA2_...)
├── Achizitionate/      # modele STEP și cataloage ale pieselor cumpărate
├── Desene/             # .idw + PDF/ pentru toate piesele
├── Desene_Strung_Freza/# desene pentru colaboratori (prelucrări mecanice)
├── Documentatie/       # pe revizii: revC/, revD/ – PDF-uri, BOM, DXF, planșe
├── Video/              # prezentări
└── PROIECT_Ansamblu_General.iam
```

- Cod de piesă: `PROIECT-Pnn` (de ex. `DZ-01-P30`), același în fișier, iProperties, desen, BOM.
- Subansambluri: `SAn` (SA1 rotor, SA2 placă glisantă …).
- Revizii: litere (A, B, C, D), un folder de documentație pentru fiecare revizie trimisă.
- La produse mari, se poate folosi codul ierarhic `PRODUS-SS.GG.PP` (vezi capitolul 18.1).

## 12.2 Pașii, în ordine

1. **Cerințe și concept** (capitolul 2.9).
2. **Componente cumpărate**: catalog, cod, model 3D (Achizitionate/).
3. **Modelare**: piese → subansambluri → ansamblu general.
4. **Verificări**: interferențe pe toată cursa, mișcare, mase, calcule.
5. **Iterații de proiectare**: modificări cerute (de exemplu reglaj cu bare filetate în loc de lanț; motoreductorul existent; diagonale tăiate pe cadru).
6. **Documentație la final** (nu după fiecare modificare): desene, BOM, DXF-uri, planșe de tăiere. DXF-urile se exportă **doar la final**, ca să nu circule versiuni vechi.
7. **Trimitere la fabricație**: DXF la laser, PDF la colaboratori, liste de debitare la fierăstrău, comenzi pentru piesele cumpărate.
8. **Revizie** după montaj: ce s-a corectat în atelier se trece în model.

## 12.3 Împărțirea pe procese (exemplu de atelier)

| Proces | Ce intră | Ce trimiți |
|---|---|---|
| Laser (≤ 20 mm, ≤ 1500×3000) | Plăci, console, gusee, flanșe, platbandă tăiată, piese de tablă îndoite | DXF desfășurată + listă cu cantități |
| Abkant / valțuri | Piese de tablă îndoite / rulate | Desen cu îndoiri / diametru |
| Fierăstrău | Țevi, corniere, profile | Listă de debitare: profil, lungime, unghiuri, buc. |
| Strung / freză (colaborator) | Axe, butuci, bucșe, cupe, alezaje precise | Desene de execuție PDF + desen de ansamblu unde contează funcția |
| Sudură | Cadru, subansambluri | Desen de ansamblu sudat |
| Cumpărat | Motoreductor, lagăre, șuruburi, senzori | BOM – foaia Achiziționate |

## 12.4 BOM-ul (lista de materiale)

Un BOM util pentru atelier are mai multe foi:
- **Rezumat**: ce se comandă (bare de 6 m, m² de tablă pe grosimi, semifabricate).
- **Profile**: listă de debitare și plan de tăiere pe fiecare bară.
- **Tablă**: piesele pe grosimi, cu desfășurata și masa.
- **Semifabricate**: bare rotunde, bronz, plastice, cu adaosuri.
- **Achiziționate** și **Organe de asamblare**.
- **Lista piese**: toate pozițiile, cu masă, subansamblu și observații.
