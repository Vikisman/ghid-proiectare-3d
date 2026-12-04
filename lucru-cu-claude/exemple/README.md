# Exemple Python pentru Inventor

- `inventor_lib.py` – biblioteca (funcțiile primesc mm):
  - piese: `new_part` (solidă sau tablă), `sketch_xy`, `rect_centered`, `circle`, `extrude`, `face_sheet`, `set_props` (cod, denumire, material), `mass_kg`, `save_as`;
  - ansambluri: `new_assembly`, `place` (poziție + rotații), `interferences` (listă de perechi cu volumul comun);
  - desene: `new_drawing` (șablon ISO), `add_views` (față + proiecții + izometrică, scară standard aleasă automat), `dimension_views` / `add_dimensions` (cotare automată), `add_parts_list`, `export_pdf`, `pdf_to_png` (pentru verificarea vizuală);
  - fabricație: `export_flat_dxf` (desfășurată pe straturi), `bom_rows`, `export_bom_xlsx` (BOM în Excel cu masa totală).
  Șabloanele metrice sunt găsite automat din setările Inventor.
- `exemplu_placa.py` – placă de tablă cu găuri, salvată, cu DXF. Test rapid.
- `exemplu_ansamblu.py` – test complet: 2 piese, ansamblu, interferențe (inclusiv una provocată, care trebuie găsită), desene de execuție cotate automat și desen de ansamblu cu listă de piese, PDF + PNG, BOM în Excel, DXF. La final scrie „TEST OK” sau „TEST EȘUAT”.

Rulare, în PowerShell, în acest folder: `python exemplu_ansamblu.py` (Inventor pornește singur dacă e închis). Rezultatele: `%TEMP%\exemplu_ansamblu\` sau folderul dat ca argument.

**Cotarea automată** pune: cotele de gabarit (lățime și înălțime în vederea din față, grosimea în vederea de dedesubt), diametrele găurilor (o singură dată, cu „4×” pentru găuri identice), distanța dintre găurile extreme ale unui grup, poziția unei găuri singure față de margini, semne de centru. Zecimalele se pun doar când trebuie (140, 79,9, 70,71).

**Ce nu cotează:** raze de racordare, teșituri, adâncimi de găuri oarbe, canale, filete, toleranțe și rugozități, cote pe vederi de secțiune. Acestea se adaugă din Inventor. Desenul se verifică întotdeauna ca imagine înainte de fabricație.
