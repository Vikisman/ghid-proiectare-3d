# 3. Cum lucrezi cu Claude

## 3.1 Structura proiectului

```
NumeProiect/
├── _scripts/        # scripturile Python scrise de Claude + log-urile lor
├── Piese/           # .ipt
├── Ansambluri/      # .iam
├── Achizitionate/   # modele STEP și cataloage de la furnizori
├── Desene/          # .idw + PDF/
├── Documentatie/    # pe revizii: BOM, PDF-uri, DXF
└── NumeProiect_Ansamblu_General.iam
```

- Toate scripturile rămân în `_scripts`. Oricând poți rula din nou un script ca să refaci o piesă sau un desen.
- O **bibliotecă de funcții** comune (creare piesă, tablă, plasare în ansamblu, export) e refolosită de toate scripturile (vezi `exemple/inventor_lib.py`).

## 3.2 Cum ceri lucrurile

- **Spune scopul, nu doar comanda**: „vreau reglajul cu bare filetate în loc de lanț, cu riglă gradată pe fiecare colț” e mai bun decât „pune o bară M24”.
- **Dă datele reale**: poza plăcuței motorului, catalogul reductorului, limitele utilajelor tale (laser, abkant, strung).
- **Spune regulile o singură dată**, Claude le ține minte: „nu exporta DXF până la final”, „nu atinge proiectul X”, „anunță-mă când termini”.
- **Cere verificare vizuală**: „arată-mi în Inventor”, „trimite-mi PDF-ul”.
- Corecturile se dau pe rând, concret: „la P35 lipsesc cote”, „diagonala să aibă o singură tăietură pe capăt”.

## 3.3 Cum lucrează Claude (ce să te aștepți)

1. Citește modelul și scripturile existente.
2. Scrie un script nou în `_scripts`, îl rulează în fundal și urmărește log-ul.
3. Verifică: interferențe, dimensiuni măsurate din model, capturi de ecran, PDF-ul transformat în imagine.
4. Corectează dacă e nevoie, apoi îți raportează ce a făcut și ce trebuie să verifici tu.
5. Sarcinile lungi (video, BOM, multe desene) pot dura de la zeci de minute la o oră. Claude își poate programa o verificare ulterioară.

## 3.4 Reguli bune

- **Nu lucra în Inventor în timp ce rulează un script** al lui Claude: scriptul se poate bloca sau poate salva ce ai modificat tu.
- Când Claude schimbă ceva doar pentru vizualizare (culori, piese ascunse), **nu salva** ansamblul la închidere.
- Ține **revizii** (A, B, C, D) pentru documentația trimisă; Claude poate actualiza totul la final.
- Pune proiectul într-un **repository Git** ca să ai istoric și să poți reveni.

## 3.5 Exemple de cereri care au funcționat

- „Creează IDW pentru fiecare piesă și exportă-le în PDF, cotează-le cu grijă.”
- „Adaptează modelul la motoreductorul pe care îl am (poză plăcuță atașată).”
- „Fă un BOM cu lungimile totale la țevi și restul materialelor.”
- „Fă un video de prezentare a proiectului.”
- „Evidențiază piesa X cu roșu în ansamblu, să văd unde se montează.”
- „Verifică toate PDF-urile să aibă toate cotele necesare.”
