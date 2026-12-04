# Exemple Python pentru Inventor

- `inventor_lib.py` – biblioteca (funcțiile primesc mm):
  - piese: `new_part` (solidă sau tablă), `sketch_xy`, `rect_centered`, `circle`, `extrude`, `face_sheet`, `set_props` (cod, denumire, material), `mass_kg`, `save_as`;
  - ansambluri: `new_assembly`, `place` (poziție + rotații), `interferences` (listă de perechi cu volumul comun);
  - desene: `new_drawing` (șablon ISO), `add_views` (față + proiecții + izometrică, scară standard aleasă automat), `add_parts_list`, `export_pdf`, `pdf_to_png` (pentru verificarea vizuală);
  - fabricație: `export_flat_dxf` (desfășurată pe straturi), `bom_rows`, `export_bom_xlsx` (BOM în Excel cu masa totală).
  Șabloanele metrice sunt găsite automat din setările Inventor.
- `exemplu_placa.py` – placă de tablă cu găuri, salvată, cu DXF. Test rapid.
- `exemplu_ansamblu.py` – test complet: 2 piese, ansamblu, interferențe (inclusiv una provocată, care trebuie găsită), desen de execuție și desen de ansamblu cu listă de piese, PDF + PNG, BOM în Excel, DXF. La final scrie „TEST OK” sau „TEST EȘUAT”.

Rulare, în PowerShell, în acest folder: `python exemplu_ansamblu.py` (Inventor pornește singur dacă e închis). Rezultatele: `%TEMP%\exemplu_ansamblu\` sau folderul dat ca argument.

**Ce nu face încă biblioteca:** cotele pe desene. Vederile ies fără cote; se adaugă din Inventor sau cu scripturi dedicate.
