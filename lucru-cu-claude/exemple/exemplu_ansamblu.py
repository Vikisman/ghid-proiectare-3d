"""Exemplu complet: 2 piese -> ansamblu -> verificare interferențe -> desene IDW cotate -> PDF + PNG -> BOM în Excel.

Rulează:  python exemplu_ansamblu.py [folder_rezultate]
Implicit fișierele se salvează în %TEMP%\\exemplu_ansamblu\\. Durează 1–3 minute.
La final scrie „TEST OK” sau „TEST EȘUAT” și motivul.
"""
import math
import os
import sys
import time
from inventor_lib import *

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ["TEMP"], "exemplu_ansamblu")
for sub in ("Piese", "Ansambluri", "Desene", "Desene\\PDF"):
    os.makedirs(os.path.join(out, sub), exist_ok=True)
log = open(os.path.join(out, "exemplu_ansamblu_log.txt"), "w", encoding="utf-8")


def say(msg):
    print(msg)
    log.write(msg + "\n")
    log.flush()


errors = []


def check(cond, msg):
    say(("  [OK] " if cond else "  [EROARE] ") + msg)
    if not cond:
        errors.append(msg)


t0 = time.time()
inv.SilentOperation = True
docs = []
try:
    # 1. Placă de tablă 140×140×15 cu gaură Ø80 și 4×Ø9 pe Ø100
    plate, cd = new_part(sheet_metal=True, thickness_mm=15)
    docs.append(plate)
    sk = sketch_xy(cd)
    rect_centered(sk, 140, 140)
    circle(sk, 80)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        circle(sk, 9, 50 * math.cos(a), 50 * math.sin(a))
    face_sheet(cd, sk)
    set_props(plate, "EX-01", "Placă 140×140×15")
    plate_path = os.path.join(out, "Piese", "EX-01_Placa.ipt")
    save_as(plate, plate_path)

    # 2. Bucșă Ø79,9 / Ø40 × 40 (piesă strunjită), axa = Z
    bush, cd = new_part()
    docs.append(bush)
    sk = sketch_xy(cd)
    circle(sk, 79.9)
    circle(sk, 40)
    extrude(cd, sk, 40)
    set_props(bush, "EX-02", "Bucșă Ø79,9/Ø40×40")
    bush_path = os.path.join(out, "Piese", "EX-02_Bucsa.ipt")
    save_as(bush, bush_path)

    m_plate, m_bush = mass_kg(plate), mass_kg(bush)
    say(f"Mase: placă {m_plate:.3f} kg, bucșă {m_bush:.3f} kg")
    exp_plate = (140 * 140 - math.pi / 4 * (80 ** 2 + 4 * 9 ** 2)) * 15 * 7.85e-6
    exp_bush = math.pi / 4 * (79.9 ** 2 - 40 ** 2) * 40 * 7.85e-6
    check(abs(m_plate - exp_plate) < 0.01, f"masa plăcii = {exp_plate:.3f} kg calculat")
    check(abs(m_bush - exp_bush) < 0.01, f"masa bucșei = {exp_bush:.3f} kg calculat")

    # 3. Ansamblu: placa fixă, bucșa prin gaura de Ø80 (joc 0,05 mm pe rază)
    asm, acd = new_assembly()
    docs.append(asm)
    place(acd, plate_path, grounded=True)
    place(acd, bush_path, z_mm=-10, grounded=True)
    set_props(asm, "EX-10", "Ansamblu placă + bucșă")
    asm_path = os.path.join(out, "Ansambluri", "EX-10_Ansamblu.iam")
    save_as(asm, asm_path)

    hits = interferences(acd)
    check(hits == [], f"fără interferențe în poziția corectă (găsite: {hits})")

    # test invers: o bucșă mutată 30 mm trebuie să fie găsită ca interferență, apoi se șterge
    wrong = place(acd, bush_path, x_mm=30, z_mm=-10, grounded=True)
    hits = interferences(acd)
    check(len(hits) > 0, f"interferența provocată e detectată: {hits}")
    wrong.Delete()
    asm.Save()

    # 4. Desene de execuție cotate automat: față + proiecții + izometrică
    pdfs = []
    expected = {"EX-01": {("gabarit X", 140.0), ("gabarit Y", 140.0), ("gabarit Y", 15.0), ("diametru", 80.0),
                          ("diametru 4×", 9.0), ("pas găuri X", 70.71), ("pas găuri Y", 70.71)},
                "EX-02": {("diametru", 79.9), ("diametru", 40.0), ("gabarit Y", 40.0)}}
    for model, code, name in ((plate, "EX-01", "EX-01_Placa"), (bush, "EX-02", "EX-02_Bucsa")):
        dwg, sheet = new_drawing()
        docs.append(dwg)
        v = add_views(sheet, model)
        dims = dimension_views(sheet, v)
        say(f"Desen {name}: foaie {sheet.Width * 10:.0f}×{sheet.Height * 10:.0f} mm, scara {v['scale']}, cote {dims}")
        check(set(dims) == expected[code], f"cotele desenului {code} sunt cele așteptate")
        save_as(dwg, os.path.join(out, "Desene", name + ".idw"))
        pdf = os.path.join(out, "Desene", "PDF", name + ".pdf")
        export_pdf(dwg, pdf)
        pdfs.append(pdf)

    # 5. Desen de ansamblu cu listă de piese
    dwg2, sheet2 = new_drawing()
    docs.append(dwg2)
    v2 = add_views(sheet2, asm)
    add_parts_list(sheet2, v2["front"])
    save_as(dwg2, os.path.join(out, "Desene", "EX-10_Ansamblu.idw"))
    pdf2 = os.path.join(out, "Desene", "PDF", "EX-10_Ansamblu.pdf")
    export_pdf(dwg2, pdf2)
    pdfs.append(pdf2)

    for pdf in pdfs:
        check(os.path.isfile(pdf) and os.path.getsize(pdf) > 10000, f"PDF exportat: {os.path.basename(pdf)}")
        for png in pdf_to_png(pdf):
            say(f"  PNG de verificat: {png}")

    # 6. BOM în Excel
    rows = export_bom_xlsx(asm, os.path.join(out, "EX-10_BOM.xlsx"))
    for r in rows:
        say(f"  BOM: {r}")
    check(sorted(r["Cod"] for r in rows) == ["EX-01", "EX-02"], "BOM-ul are EX-01 și EX-02")

    # 7. DXF pentru placă
    dxf = os.path.join(out, "Piese", "EX-01_Placa_t15.dxf")
    export_flat_dxf(plate, dxf)
    check(os.path.isfile(dxf), "DXF placă exportat")
except Exception as e:
    import traceback
    errors.append(repr(e))
    say("EXCEPȚIE:\n" + traceback.format_exc())
finally:
    for d in reversed(docs):          # desenele, apoi ansamblul, apoi piesele: altfel piesele rămân încărcate
        try:
            d.Close(True)
        except Exception:
            pass
    if not STARTED_HERE:
        inv.SilentOperation = False

say(f"Durată: {time.time() - t0:.0f} s. Fișiere în {out}")
say("TEST OK" if not errors else "TEST EȘUAT: " + "; ".join(errors))
log.close()
if STARTED_HERE:                      # SilentOperation rămâne activ, ca să nu blocheze un dialog de salvare
    inv.Quit()
sys.exit(1 if errors else 0)
