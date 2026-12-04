"""Bibliotecă de pornire pentru Autodesk Inventor (2025+) din Python.

Unitățile interne ale API-ului Inventor sunt CENTIMETRI. Funcțiile de aici primesc mm.
Necesită: Windows, Inventor deschis, `pip install pywin32`.
"""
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
TPL = rf"C:\Users\Public\Documents\Autodesk\Inventor {VER}\Templates\en-US\Metric"

# valori din enumerările Inventor (vezi API Help)
PART, ASSEMBLY, DRAWING = 12290, 12291, 12292
JOIN, CUT = 20481, 20482
POSITIVE, NEGATIVE, SYMMETRIC = 20993, 20994, 20995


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
    dt = doc.PropertySets.Item("Design Tracking Properties")
    dt.Item("Part Number").Value = part_number
    dt.Item("Description").Value = description
    lib = inv.AssetLibraries.Item("Inventor Material Library")
    try:
        asset = doc.MaterialAssets.Item(material)
    except Exception:
        asset = lib.MaterialAssets.Item(material).CopyTo(doc)
    doc.ActiveMaterial = asset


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
