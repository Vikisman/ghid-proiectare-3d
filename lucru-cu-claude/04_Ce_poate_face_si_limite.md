# 4. Ce poate face și limite

## 4.1 Ce s-a făcut concret prin scripturi

- Piese solide (revoluție, extrudare, canale de pană, filete cu comanda Thread).
- Piese de tablă cu desfășurată (Face, Contour Flange, Contour Roll), gravări cu Mark.
- Ansambluri cu zeci de piese, parametri de mișcare, verificare de interferențe în mai multe poziții.
- Desene IDW cu vederi, secțiuni, detalii, cote cu toleranțe, liste de piese, export PDF.
- Export DXF al desfășuratelor, pe straturi.
- BOM pe mai multe foi: profile cu plan de tăiere, tablă pe grosimi, semifabricate, piese cumpărate.
- Video de prezentare: cadre salvate din Inventor, titluri și montaj MP4.
- Calcule de verificare (moment la ax, săgeată, raport de transmisie) și căutare în cataloage.

## 4.2 Ce merge greu sau încet

- Inventor răspunde încet prin API când are deschise ansambluri mari: un desen cotat poate dura câteva minute.
- Plasarea automată a cotelor nu e perfectă: textele se pot suprapune. **Fiecare PDF trebuie verificat** (Claude îl transformă în imagine și se uită la el, dar verifică și tu).
- Gravările făcute cu Mark nu se văd în randarea ansamblului; se văd în piesă și în DXF.
- Fișierele deschise în Inventor nu pot fi suprascrise de script: închide-le înainte.
- Desenele foarte complexe (multe vederi, GD&T complet) rămân mai rapide de făcut manual, pornind de la desenul generat.

## 4.3 Greșeli de evitat

| Greșeală | Consecință | Soluție |
|---|---|---|
| Lucrezi în Inventor în timp ce rulează scriptul | Script blocat sau modificări pierdute | Aștepți până Claude spune că a terminat |
| Salvezi ansamblul după o vizualizare temporară | Culori / piese ascunse rămân în model | Închizi fără salvare |
| Exporți DXF după fiecare modificare | Circulă versiuni vechi la laser | DXF doar la finalul reviziei |
| Accepți desenele fără să te uiți la ele | Cote lipsă sau suprapuse la colaborator | Verifici fiecare PDF |
| Nu dai limitele atelierului | Piese care nu se pot fabrica la tine | Spui de la început: laser, grosimi, strung |
