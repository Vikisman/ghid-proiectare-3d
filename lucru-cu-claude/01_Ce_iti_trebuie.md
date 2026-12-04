# 1. Ce îți trebuie

## 1.1 Programe pe calculator (Windows)

| Ce | Pentru ce | Obligatoriu |
|---|---|---|
| **Autodesk Inventor** (2025 sau mai nou, licență valabilă) | Modelare, desene, export. Trebuie să fie **deschis** când lucrează Claude | Da |
| **Aplicația Claude pentru desktop** (Windows) | Legătura dintre Claude și calculatorul tău: foldere, comenzi, ecran | Da |
| **Python 3.12+** (de pe python.org) | Rulează scripturile care comandă Inventor | Da |
| **pywin32** (`pip install pywin32`) | Legătura Python ↔ Inventor (COM) | Da |
| **Git** (git-scm.com) | Istoric de versiuni, urcare pe GitHub | Recomandat |
| **uv** (`pip install uv`) | Necesar dacă instalezi Windows-MCP din sursă | Doar pentru Windows-MCP manual |

## 1.2 Funcții și extensii în Claude

| Ce | Pentru ce |
|---|---|
| **Legarea calculatorului** (calculatorul apare la dispozitive în Claude) | Claude poate lucra pe calculatorul tău chiar dacă scrii de pe telefon |
| **Foldere conectate** („Add folder” în aplicația desktop) | Claude citește și scrie fișiere doar în folderele pe care i le dai (de ex. folderul proiectului) |
| **Windows-MCP** (extensie desktop) | Comenzi PowerShell, capturi de ecran, click-uri în Windows. Prin el se pornesc scripturile Python care comandă Inventor |
| **Computer use** (setare în aplicația desktop) | Claude vede ecranul și poate folosi aplicații; util pentru verificări vizuale |
| **Browser** (cel din aplicație sau Claude in Chrome) | Căutare de cataloage, descărcare de modele de la furnizori |
| **Artifacts / Sheets** | Tabele (BOM) pe care le poți edita și descărca în .xlsx |
| **Scheduled tasks** | Claude revine singur să verifice o sarcină lungă (randări, exporturi) |
| **Memory** | Claude ține minte preferințele tale de lucru între conversații |

## 1.3 Repository-uri și surse

| Repository / sursă | Ce este | Link |
|---|---|---|
| **Windows-MCP** (CursorTouch) | Server MCP open-source pentru controlul Windows; disponibil și ca extensie desktop Claude | https://github.com/CursorTouch/Windows-MCP |
| **pywin32** | Bibliotecă Python pentru COM / Windows | https://github.com/mhammond/pywin32 |
| **Inventor API** (Autodesk) | Documentație, ghiduri și exemple oficiale | https://aps.autodesk.com/developer/overview/inventor |
| **Inventor API Help** | Instalat cu Inventor (Help → Programming / API Help) + SDK (`DeveloperTools.msi`) | local |
| **inventor-mcp** (NeonGlay) | Server MCP care dă lui Claude unelte directe pentru Inventor. Proiect terț, de verificat înainte de folosire | https://github.com/NeonGlay/inventor-mcp |

## 1.4 Biblioteci folosite de Claude în mediul lui (nu trebuie instalate de tine)

Claude rulează pe partea lui un mediu Linux cu unelte pe care le folosește pentru prelucrări:

| Bibliotecă / unealtă | Pentru ce |
|---|---|
| Pillow (PIL) | Titluri și imagini peste cadrele video, colaje de verificare |
| ffmpeg | Montajul video MP4 |
| openpyxl | Fișiere Excel (BOM) |
| pypdf | Unirea PDF-urilor într-un singur fișier |
| poppler (pdftoppm) | Transformă PDF-ul în imagine, ca Claude să verifice desenul |
| PyMuPDF (pymupdf) | Același lucru, direct pe calculatorul tău (funcția `pdf_to_png` din `inventor_lib.py`) |
| LibreOffice | Verificarea formulelor din Excel |

Dacă vrei să le rulezi și tu local: `pip install pillow openpyxl pypdf pymupdf` (le instalează și `install.ps1`).
