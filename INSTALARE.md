# Instalare rapidă (kit)

Kitul pregătește un calculator nou ca să lucrezi în Autodesk Inventor împreună cu Claude, cu orice cont Claude.

## Varianta automată: lasă-l pe Claude să instaleze

1. Instalează aplicația Claude pentru desktop (https://claude.ai/download), autentifică-te și instalează extensia **Windows-MCP** (din directorul de extensii al aplicației), ca să poată rula comenzi pe calculator.
2. Trimite-i lui Claude comanda din [`kit/COMANDA_CLAUDE.md`](kit/COMANDA_CLAUDE.md). El descarcă repository-ul, rulează `install.ps1 -Auto -Test` și îți spune ce mai ai de făcut (încărcarea skill-ului și adăugarea folderului).

## Varianta manuală

## 1. Descarcă repository-ul

Cu Git:
```powershell
git clone https://github.com/OanceaPetruVictor/ghid-proiectare-3d.git
cd ghid-proiectare-3d
```
Sau de pe GitHub: **Code → Download ZIP**, apoi dezarhivează.

## 2. Rulează instalarea

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Scriptul verifică Inventor, Python și Git (le poate instala cu `winget`, dacă îi spui „d”), instalează `pywin32` și creează pe Desktop folderul `Proiecte_Inventor` cu structura de proiect și biblioteca Python.

Opțiuni:
- `-ProjectDir "D:\Proiecte\Nume"` – alt folder de proiect;
- `-Auto` – răspunde „da” la toate întrebările (folosit de Claude);
- `-Test` – rulează și exemplul: creează în Inventor o placă de tablă și exportă DXF-ul.

## 3. Configurează Claude

1. Aplicația Claude pentru desktop, autentificat cu contul tău.
2. Extensia **Windows-MCP** (din directorul de extensii al aplicației).
3. Folderul de proiect adăugat în Claude.
4. Skill-ul [`kit/proiectare-inventor.skill`](kit/proiectare-inventor.skill) încărcat în contul tău Claude (la Skills). Skill-ul îl învață pe Claude cum să lucreze: scripturi, verificări, cotare, export, BOM.

Detalii: [`lucru-cu-claude/`](lucru-cu-claude/README.md).

## Ce conține kitul

| Element | Rol |
|---|---|
| `install.ps1` | Instalare și structură de proiect |
| `kit/COMANDA_CLAUDE.md` | Comanda de trimis lui Claude pentru instalare automată |
| `kit/proiectare-inventor.skill` | Skill Claude, gata de încărcat |
| `kit/skill/proiectare-inventor/` | Sursa skill-ului (instrucțiuni, bibliotecă, referințe) |
| `lucru-cu-claude/exemple/` | Biblioteca Python pentru Inventor + exemplu |
| `capitole/` | Ghidul de proiectare 3D |
