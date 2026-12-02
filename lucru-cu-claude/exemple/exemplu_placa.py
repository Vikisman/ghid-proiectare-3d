"""Exemplu: placă de tablă 140×140×15 cu gaură Ø80 și 4×Ø9 pe Ø100, salvată + DXF.

Rulează:  python exemplu_placa.py   (dacă Inventor nu e deschis, scriptul îl pornește și îl închide la final)
Fișierele se salvează în %TEMP%\\exemplu_inventor\\
"""
import math, os
from inventor_lib import *

out = os.path.join(os.environ["TEMP"], "exemplu_inventor")
os.makedirs(out, exist_ok=True)

doc, cd = new_part(sheet_metal=True, thickness_mm=15)
sk = sketch_xy(cd)
rect_centered(sk, 140, 140)
circle(sk, 80)
for k in range(4):
    a = math.radians(45 + 90 * k)
    circle(sk, 9, 50 * math.cos(a), 50 * math.sin(a))
face_sheet(cd, sk)
set_props(doc, "EX-01", "Placă exemplu 140×140×15")
doc.SaveAs(os.path.join(out, "EX-01_Placa.ipt"), False)
export_flat_dxf(doc, os.path.join(out, "EX-01_Placa_t15.dxf"))
print(f"Gata: masa {mass_kg(doc):.2f} kg, fișiere în {out}")
doc.Close(True)
if STARTED_HERE:   # dacă scriptul a pornit Inventor, îl închide la final
    inv.Quit()
