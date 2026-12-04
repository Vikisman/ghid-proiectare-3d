# Comandă pentru Claude – instalare automată

Copiază textul de mai jos și trimite-l lui Claude (aplicația desktop, cu acces la calculator prin Windows-MCP sau „Add folder”).

```text
Instalează-mi pe calculatorul ăsta kitul „Ghid proiectare 3D” pentru Autodesk Inventor. Lucrează singur, pas cu pas, folosind PowerShell:

1. Descarcă repository-ul https://github.com/Vikisman/ghid-proiectare-3d în folderul Documents\ghid-proiectare-3d (cu `git clone` dacă Git e instalat; altfel descarcă și dezarhivează https://github.com/Vikisman/ghid-proiectare-3d/archive/refs/heads/main.zip).
2. Din folderul descărcat rulează:
   `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Auto -Test`
   Scriptul verifică Inventor, instalează Python, Git și pywin32 dacă lipsesc, creează pe Desktop folderul Proiecte_Inventor și testează legătura cu Inventor (două piese, un ansamblu, verificarea interferențelor, desene PDF, BOM în Excel; la final scrie „TEST OK”). Testul poate dura 1–3 minute, cât pornește Inventor; rulează-l în fundal și urmărește rezultatul dacă ai limită de timp la comenzi.
3. Dacă un pas eșuează, citește mesajul, rezolvă cauza și rulează din nou scriptul. Nu instala altceva decât cere scriptul și nu introduce parole.
4. La final spune-mi pe scurt: ce s-a instalat, dacă testul cu Inventor a mers, unde e folderul de proiect și ce mai am de făcut eu:
   - să încarc skill-ul `kit\proiectare-inventor.skill` (din folderul descărcat) în contul meu Claude, la Skills;
   - să adaug folderul Proiecte_Inventor în Claude.
```
