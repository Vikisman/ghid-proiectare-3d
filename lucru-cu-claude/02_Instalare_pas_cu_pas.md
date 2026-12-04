# 2. Instalare, pas cu pas

> Varianta rapidă: rulează `install.ps1` din rădăcina repository-ului (vezi [INSTALARE.md](../INSTALARE.md)). Pașii de mai jos sunt varianta manuală.

1. **Inventor**: instalat și pornit cel puțin o dată (ca să creeze șabloanele în `C:\Users\Public\Documents\Autodesk\Inventor 20xx\Templates`).
2. **Python**: instalează de pe python.org, bifează „Add Python to PATH”. Verifică în PowerShell: `python --version`.
3. **pywin32**: `pip install pywin32`. Test rapid, cu Inventor deschis:
   ```powershell
   python -c "import win32com.client as w; print(w.GetActiveObject('Inventor.Application').SoftwareVersion.DisplayVersion)"
   ```
   Trebuie să afișeze versiunea Inventor.
4. **Git**: instalează de pe git-scm.com, apoi setează numele și emailul o singură dată:
   ```powershell
   git config --global user.name "Numele Tău"
   git config --global user.email "email@exemplu.ro"
   ```
5. **Aplicația Claude desktop**: instalează din pagina de download Claude, autentifică-te.
6. **Extensia Windows-MCP**: din aplicația desktop, la extensii (directorul de extensii), caută „Windows-MCP” și instalează. Varianta manuală e descrisă în README-ul repository-ului CursorTouch/Windows-MCP (cu `uvx windows-mcp`).
   - Atenție la versiunea din Microsoft Store a aplicației Claude: fișierul de configurare stă în alt loc (`%LOCALAPPDATA%\Packages\Claude_...\LocalCache\Roaming\Claude\`). Detaliile sunt în README-ul Windows-MCP.
7. **Leagă calculatorul și dă-i lui Claude folderul proiectului**: în aplicația desktop, adaugă folderul (de ex. `Desktop\PROIECTE\NumeProiect`). Claude poate lucra doar în folderele adăugate.
8. **Computer use** (opțional): activează-l din setările aplicației desktop, dacă vrei ca Claude să vadă ecranul.
9. **Skill-ul Claude**: încarcă `kit/proiectare-inventor.skill` în contul tău Claude (la Skills). Așa Claude știe din prima cum să lucreze cu Inventor.
10. **Test complet**: cere-i lui Claude să ruleze `exemple/exemplu_ansamblu.py` din acest folder. Creează două piese, un ansamblu, desene PDF și un BOM în Excel, apoi scrie „TEST OK”. Pentru un test rapid, `exemple/exemplu_placa.py` face doar o placă cu DXF.

## Securitate

- Claude lucrează doar în folderele pe care i le dai. Nu-i da acces la tot discul.
- Comenzile care șterg sau trimit ceva în afara calculatorului ar trebui să ceară confirmare. Citește ce aprobi.
- Nu pune parole sau chei API în scripturi.
