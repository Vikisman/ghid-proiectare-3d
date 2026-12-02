# 15. Automatizarea Inventor cu Python (API COM)

Inventor are un API COM care poate fi comandat din Python (pachetul `pywin32`). Așa se poate construi un proiect întreg: piese, ansambluri, desene cotate, BOM, video.

## 15.1 Conectare

```python
import win32com.client
from win32com.client import dynamic

inv = win32com.client.GetActiveObject("Inventor.Application")  # Inventor deschis
D = lambda o: dynamic.Dispatch(o._oleobj_)                     # acces dinamic la obiecte
tg = inv.TransientGeometry
cm = lambda mm: mm / 10.0   # API-ul lucrează în centimetri!
```

## 15.2 O piesă simplă: placă cu gaură

```python
TPL = r"C:\Users\Public\Documents\Autodesk\Inventor 2025\Templates\en-US\Metric"
doc = D(inv.Documents.Add(12290, TPL + r"\Standard (mm).ipt", True))  # 12290 = piesă
cd = D(doc.ComponentDefinition)
sk = D(cd.Sketches.Add(cd.WorkPlanes.Item(3)))                         # planul XY
L = sk.SketchLines
L.AddAsTwoPointCenteredRectangle(tg.CreatePoint2d(0, 0), tg.CreatePoint2d(cm(70), cm(70)))
sk.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), cm(40))
ex = cd.Features.ExtrudeFeatures
d = ex.CreateExtrudeDefinition(sk.Profiles.AddForSolid(), 20481)       # 20481 = Join
d.SetDistanceExtent("15 mm", 20993)                                    # 20993 = direcție pozitivă
ex.Add(d)
doc.SaveAs(r"C:\...\Placa.ipt", False)
```

## 15.3 Lucruri de reținut

- Unitățile interne sunt **cm**; expresiile text („15 mm”) se pot da în mm.
- Valorile de enumerare (tipuri de documente, operații, vederi) se găsesc în **API Help** (Help → Programming/API Help) sau se citesc din type library.
- `inv.SilentOperation = True` suprimă dialogurile în timpul scripturilor.
- Rulează scripturile lungi **în fundal** și scrie un fișier de log.
- Nu salva ansamblul după ce ai schimbat ceva doar pentru vizualizare (închide cu `doc.Close(True)` = fără salvare).
- Un desen nu poate suprascrie un fișier care e deschis în Inventor.

## 15.4 Ce se poate automatiza

- Generarea pieselor după parametri (familii de produse).
- Desene de execuție cu vederi, secțiuni și cote.
- Export PDF / DXF pentru toate piesele.
- BOM-uri în Excel, cu lungimi totale și planuri de tăiere.
- Verificări de interferență în mai multe poziții.
- Cadre de imagini pentru video de prezentare.

## 15.5 Resurse

- Inventor API Help (instalat cu Inventor) și SDK-ul (DeveloperTools.msi).
- Portalul Autodesk Platform Services → Inventor API.
- Forumul „Inventor iLogic, Macros, AddIns & Apprentice”.
- Alternativa din Inventor, fără Python: **iLogic** (reguli scrise direct în Inventor, VB.NET simplificat).
