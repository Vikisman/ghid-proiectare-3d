"""Bibliotecă de pornire pentru Autodesk Inventor (2025+) din Python.

Unitățile interne ale API-ului Inventor sunt CENTIMETRI. Funcțiile de aici primesc mm.
Necesită: Windows, Inventor 2025+, `pip install pywin32` (+ openpyxl pentru BOM în Excel, pymupdf pentru PDF → PNG).
Dacă Inventor e închis, importul bibliotecii îl pornește.
"""
import math
import os
import pythoncom
from win32com.client import dynamic

try:   # Inventor deja deschis
    inv = dynamic.Dispatch(pythoncom.GetActiveObject("Inventor.Application").QueryInterface(pythoncom.IID_IDispatch))
    STARTED_HERE = False
except pythoncom.com_error:   # altfel îl pornim (durează ~1 minut)
    inv = dynamic.Dispatch("Inventor.Application")
    inv.Visible = True
    STARTED_HERE = True
tg = inv.TransientGeometry
D = lambda o: dynamic.Dispatch(o._oleobj_) if hasattr(o, "_oleobj_") else o
cm = lambda mm: mm / 10.0

VER = inv.SoftwareVersion.Major + 1996            # 29 -> 2025


def _find_templates():
    """Folderul cu șabloanele metrice: din setările Inventor, altfel din calea standard (merge și pe Inventor în altă limbă)."""
    roots = []
    try:
        roots.append(inv.FileOptions.TemplatesPath)
    except Exception:
        pass
    roots.append(rf"C:\Users\Public\Documents\Autodesk\Inventor {VER}\Templates")
    found = []
    for root in roots:
        if root and os.path.isdir(root):
            for dirpath, _, files in os.walk(root):
                if "Standard (mm).ipt" in files:
                    found.append(dirpath)
    if not found:
        raise FileNotFoundError("Nu găsesc șablonul 'Standard (mm).ipt'. Verifică Tools > Application Options > File > Templates.")
    found.sort(key=lambda d: (os.path.basename(d).lower() != "metric", len(d)))   # preferă folderul Metric
    return found[0]


TPL = _find_templates()

# valori din enumerările Inventor (vezi API Help)
PART, ASSEMBLY, DRAWING = 12290, 12291, 12292
JOIN, CUT = 20481, 20482
POSITIVE, NEGATIVE, SYMMETRIC = 20993, 20994, 20995
FRONT, TOP, RIGHT, ISO_TOP_RIGHT = 10764, 10754, 10755, 10759             # ViewOrientationTypeEnum
HIDDEN, HIDDEN_REMOVED, SHADED, FROM_BASE = 32257, 32258, 32259, 32260     # DrawingViewStyleEnum
BOM_STRUCTURED, BOM_PARTS_ONLY = 62466, 62467                             # BOMViewTypeEnum
BOM_NORMAL, BOM_PURCHASED = 51970, 51973                                  # BOMStructureEnum


def new_part(sheet_metal=False, thickness_mm=None):
    """Piesă nouă din șablonul metric (standard sau tablă)."""
    tpl = "Sheet Metal (mm).ipt" if sheet_metal else "Standard (mm).ipt"
    doc = D(inv.Documents.Add(PART, os.path.join(TPL, tpl), True))
    cd = D(doc.ComponentDefinition)
    if sheet_metal and thickness_mm:
        cd.UseSheetMetalStyleThickness = False
        D(cd.Thickness).Expression = f"{thickness_mm} mm"
    return doc, cd


def sketch_xy(cd, z_mm=0):
    """Schiță pe planul XY (sau paralel cu el, la z_mm)."""
    plane = cd.WorkPlanes.Item(3)
    if z_mm:
        plane = cd.WorkPlanes.AddByPlaneAndOffset(plane, f"{z_mm} mm")
        plane.Visible = False
    return D(cd.Sketches.Add(plane))


def rect_centered(sk, w_mm, h_mm, cx=0, cy=0):
    sk.SketchLines.AddAsTwoPointCenteredRectangle(
        tg.CreatePoint2d(cm(cx), cm(cy)), tg.CreatePoint2d(cm(cx + w_mm / 2), cm(cy + h_mm / 2)))


def circle(sk, d_mm, cx=0, cy=0):
    sk.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(cm(cx), cm(cy)), cm(d_mm / 2))


def extrude(cd, sk, h_mm, op=JOIN, direction=POSITIVE):
    ex = cd.Features.ExtrudeFeatures
    d = ex.CreateExtrudeDefinition(sk.Profiles.AddForSolid(), op)
    d.SetDistanceExtent(f"{h_mm} mm", direction)
    return ex.Add(d)


def face_sheet(cd, sk):
    """Placă de tablă (Face) din conturul schiței."""
    ff = cd.Features.FaceFeatures
    return ff.Add(ff.CreateFaceFeatureDefinition(sk.Profiles.AddForSolid()))


def set_props(doc, part_number, description, material="Steel, Mild"):
    """iProperties: cod, denumire și (doar la piese) material din Inventor Material Library."""
    dt = doc.PropertySets.Item("Design Tracking Properties")
    dt.Item("Part Number").Value = part_number
    dt.Item("Description").Value = description
    if not material or doc.DocumentType != PART:      # ansamblurile nu au material
        return
    lib = inv.AssetLibraries.Item("Inventor Material Library")
    try:
        asset = doc.MaterialAssets.Item(material)
    except Exception:
        asset = lib.MaterialAssets.Item(material).CopyTo(doc)
    doc.ActiveMaterial = asset


def save_as(doc, path):
    """SaveAs sigur: dacă alt document deschis are deja acest fișier, îl închide întâi (fără salvare)."""
    target = os.path.normcase(os.path.abspath(path))
    docs = inv.Documents
    for i in range(docs.Count, 0, -1):
        d = D(docs.Item(i))
        if d.FullFileName and os.path.normcase(d.FullFileName) == target and d.FullFileName != doc.FullFileName:
            d.Close(True)
    doc.SaveAs(path, False)


def export_flat_dxf(doc, path):
    """Exportă desfășurata unei piese de tablă în DXF, pe straturi separate."""
    cd = D(doc.ComponentDefinition)
    if not cd.HasFlatPattern:
        cd.Unfold()
        D(cd.FlatPattern).ExitEdit()
    opt = ("FLAT PATTERN DXF?AcadVersion=2004&OuterProfileLayer=CONTUR&InteriorProfilesLayer=CONTUR_INTERIOR"
           "&BendUpLayer=INDOIRE_SUS&BendDownLayer=INDOIRE_JOS"
           "&InvisibleLayers=IV_TANGENT;IV_ARC_CENTERS;IV_TOOL_CENTER;IV_TOOL_CENTER_DOWN;IV_FEATURE_PROFILES;"
           "IV_FEATURE_PROFILES_DOWN;IV_UNCONSUMED_SKETCHES;IV_ROLL_TANGENT;IV_ROLL;IV_ALTREP_FRONT;IV_ALTREP_BACK")
    D(D(cd.FlatPattern).DataIO).WriteDataToFile(opt, path)


def export_pdf(drawing_doc, path):
    """Exportă un desen (.idw) în PDF cu traducătorul integrat."""
    addin = D(inv.ApplicationAddIns.ItemById("{0AC6FD96-2F4D-42CE-8BE0-8AEA580399E4}"))
    to = D(inv.TransientObjects)
    ctx = D(to.CreateTranslationContext()); ctx.Type = 13059
    opts = D(to.CreateNameValueMap()); addin.HasSaveCopyAsOptions(drawing_doc, ctx, opts)
    dm = D(to.CreateDataMedium()); dm.FileName = path
    addin.SaveCopyAs(drawing_doc, ctx, opts, dm)


def mass_kg(doc):
    return D(doc.ComponentDefinition).MassProperties.Mass


def pdf_to_png(pdf_path, out_dir=None, dpi=150):
    """Transformă fiecare pagină a unui PDF în PNG (pentru verificarea vizuală a desenelor).

    Necesită `pip install pymupdf`. Întoarce lista fișierelor PNG create.
    """
    import pymupdf
    out_dir = out_dir or os.path.dirname(os.path.abspath(pdf_path))
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(pdf_path))[0]
    files = []
    with pymupdf.open(pdf_path) as pdf:
        for i, page in enumerate(pdf, 1):
            f = os.path.join(out_dir, f"{base}_p{i}.png")
            page.get_pixmap(dpi=dpi).save(f)
            files.append(f)
    return files


# ---------------------------------------------------------------- ansambluri

def new_assembly():
    """Ansamblu nou din șablonul metric."""
    doc = D(inv.Documents.Add(ASSEMBLY, os.path.join(TPL, "Standard (mm).iam"), True))
    return doc, D(doc.ComponentDefinition)


def place(cd, path, x_mm=0, y_mm=0, z_mm=0, rot=None, grounded=False):
    """Plasează un fișier (.ipt / .iam) în ansamblu, la poziția dată.

    rot: rotații în grade aplicate în ordine, de ex. [("x", 90), ("z", 45)].
    Fixează piesele cu constrângeri (sau grounded=True pentru piesa de bază).
    """
    m = tg.CreateMatrix()
    axes = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}
    for ax, deg in (rot or []):
        r = tg.CreateMatrix()
        r.SetToRotation(math.radians(deg), tg.CreateVector(*axes[ax]), tg.CreatePoint(0, 0, 0))
        m.TransformBy(r)
    m.SetTranslation(tg.CreateVector(cm(x_mm), cm(y_mm), cm(z_mm)))
    occ = D(cd.Occurrences.Add(path, m))
    occ.Grounded = grounded
    return occ


def interferences(cd):
    """Verifică interferențele între toate piesele ansamblului (inclusiv din subansambluri).

    Întoarce o listă de (piesa 1, piesa 2, volum comun în mm³). Listă goală = fără interferențe.
    """
    leaves = D(D(cd.Occurrences).AllLeafOccurrences)
    col = D(inv.TransientObjects.CreateObjectCollection())
    for i in range(1, leaves.Count + 1):
        col.Add(leaves.Item(i))
    res = D(cd.AnalyzeInterference(col))
    out = []
    for i in range(1, res.Count + 1):
        r = D(res.Item(i))
        out.append((D(r.OccurrenceOne).Name, D(r.OccurrenceTwo).Name, round(r.Volume * 1000, 1)))
    return out


# ---------------------------------------------------------------- desene

def new_drawing(template="ISO.idw"):
    """Desen nou (.idw) din șablonul metric; întoarce documentul și foaia activă."""
    doc = D(inv.Documents.Add(DRAWING, os.path.join(TPL, template), True))
    return doc, D(doc.ActiveSheet)


def _model_size_cm(model_doc):
    rb = D(D(model_doc.ComponentDefinition).RangeBox)
    mn, mx = D(rb.MinPoint), D(rb.MaxPoint)
    return mx.X - mn.X, mx.Y - mn.Y, mx.Z - mn.Z


def add_views(sheet, model_doc, scale=None, iso=True, style=HIDDEN_REMOVED):
    """Vederea din față + proiecțiile de sus și din lateral (+ izometrică), cu scară standard aleasă automat.

    Proiecțiile urmează standardul șablonului (ISO = proiecție europeană). Întoarce dict cu vederile.
    """
    W, H = sheet.Width, sheet.Height                      # cm
    dx, dy, dz = _model_size_cm(model_doc)
    if scale is None:
        scale = 1 / 20
        for s in (1 / 10, 1 / 5, 1 / 2, 1, 2, 5, 10):
            if s * (dx + dz) * 1.25 <= 0.62 * W and s * (dy + dz) * 1.25 <= 0.62 * H:
                scale = s
    gap = 3.0
    x0 = 2.5 + gap + scale * dx / 2
    y0 = H - 2.0 - gap - scale * dy / 2
    P = tg.CreatePoint2d
    v = {"scale": scale}
    v["front"] = D(sheet.DrawingViews.AddBaseView(model_doc, P(x0, y0), scale, FRONT, style))
    v["below"] = D(sheet.DrawingViews.AddProjectedView(v["front"], P(x0, y0 - scale * (dy + dz) / 2 - gap), FROM_BASE))
    v["side"] = D(sheet.DrawingViews.AddProjectedView(v["front"], P(x0 + scale * (dx + dz) / 2 + gap, y0), FROM_BASE))
    if iso:
        v["iso"] = D(sheet.DrawingViews.AddProjectedView(
            v["front"], P(x0 + scale * (dx + dz) / 2 + gap + scale * max(dx, dz), y0 - scale * (dy + dz) / 2 - gap), SHADED))
    return v


def add_parts_list(sheet, view):
    """Listă de piese (din BOM-ul ansamblului) în colțul din dreapta sus al foii."""
    return D(sheet.PartsLists.Add(view, tg.CreatePoint2d(sheet.Width - 1.0, sheet.Height - 1.0)))


# ---------------------------------------------------------------- BOM

def bom_rows(asm_doc, parts_only=True):
    """Rândurile BOM-ului ca listă de dicționare (Poz, Cod, Denumire, Material, Buc, Masa_kg, Structura)."""
    bom = D(D(asm_doc.ComponentDefinition).BOM)
    if parts_only:
        bom.PartsOnlyViewEnabled = True
    else:
        bom.StructuredViewEnabled = True
        bom.StructuredViewFirstLevelOnly = False
    want = BOM_PARTS_ONLY if parts_only else BOM_STRUCTURED
    views = D(bom.BOMViews)
    view = next(D(views.Item(i)) for i in range(1, views.Count + 1) if D(views.Item(i)).ViewType == want)
    names = {BOM_NORMAL: "Normal", BOM_PURCHASED: "Achiziționat"}
    rows = []

    def walk(brs):
        for i in range(1, brs.Count + 1):
            r = D(brs.Item(i))
            cdef = D(D(r.ComponentDefinitions).Item(1))
            row = {"Poz": r.ItemNumber, "Cod": "", "Denumire": "", "Material": "", "Buc": r.ItemQuantity,
                   "Masa_kg": None, "Structura": names.get(r.BOMStructure, str(r.BOMStructure))}
            try:
                dt = D(D(cdef.Document).PropertySets).Item("Design Tracking Properties")
                row["Cod"] = dt.Item("Part Number").Value
                row["Denumire"] = dt.Item("Description").Value
                row["Material"] = dt.Item("Material").Value
                row["Masa_kg"] = round(D(cdef.MassProperties).Mass, 3)
            except Exception:
                pass                                       # componentă virtuală: fără document
            rows.append(row)
            if not parts_only and r.ChildRows is not None:
                walk(D(r.ChildRows))

    walk(D(view.BOMRows))
    return rows


def export_bom_xlsx(asm_doc, path, parts_only=True):
    """Salvează BOM-ul în Excel (necesită openpyxl), cu masa totală. Întoarce rândurile."""
    from openpyxl import Workbook
    from openpyxl.styles import Font
    rows = bom_rows(asm_doc, parts_only)
    wb = Workbook()
    ws = wb.active
    ws.title = "BOM"
    cols = ["Poz", "Cod", "Denumire", "Material", "Buc", "Masa_kg", "Masa_totala_kg", "Structura"]
    ws.append(cols)
    total = 0.0
    for r in rows:
        try:
            mt = round(float(r["Masa_kg"]) * float(r["Buc"]), 3)
            total += mt
        except (TypeError, ValueError):
            mt = None
        ws.append([r["Poz"], r["Cod"], r["Denumire"], r["Material"], r["Buc"], r["Masa_kg"], mt, r["Structura"]])
    ws.append([])
    ws.append(["", "", "Total", "", "", "", round(total, 3), ""])
    for c in ws[1] + ws[ws.max_row]:
        c.font = Font(bold=True)
    for col, w in zip("ABCDEFGH", (6, 14, 34, 18, 6, 10, 15, 13)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    wb.save(path)
    return rows
