<#
  Kit "Proiectare 3D cu Inventor + Claude" - instalare pe un calculator nou.
  Rulare (PowerShell, in folderul repository-ului):
      powershell -ExecutionPolicy Bypass -File .\install.ps1
  Optiuni:
      -ProjectDir "C:\Users\nume\Desktop\Proiecte_Inventor"   folderul unde se creeaza structura de proiect
      -Test                                                     ruleaza si exemplul (porneste Inventor)
      -Auto                                                     raspunde "da" la toate intrebarile (pentru instalare facuta de Claude)
#>
param(
    [string]$ProjectDir = (Join-Path ([Environment]::GetFolderPath("Desktop")) "Proiecte_Inventor"),
    [switch]$Test,
    [switch]$Auto
)
# "Continue": in Windows PowerShell 5.1, cu iesirea redirectionata, orice mesaj pe stderr al unui program extern
# (de ex. anuntul pip despre o versiune noua) ar opri scriptul daca ar fi "Stop". Rezultatele se verifica explicit.
$ErrorActionPreference = "Continue"
$Kit = Split-Path -Parent $MyInvocation.MyCommand.Path
function Ok($m)   { Write-Host "  [OK]   $m" -ForegroundColor Green }
function Warn($m) { Write-Host "  [!]    $m" -ForegroundColor Yellow }
function Step($m) { Write-Host "`n== $m" -ForegroundColor Cyan }
function Ask($q)  { if ($Auto) { Write-Host "  $q -> da (Auto)"; return $true }; (Read-Host "$q (d/n)") -match '^(d|da|y|yes)$' }
function RefreshPath { $env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User") }
function HasPython { $p = Get-Command python -ErrorAction SilentlyContinue; return ($p -and -not ($p.Source -like "*WindowsApps*")) }

Step "1. Autodesk Inventor"
$inv = Get-ChildItem "C:\Program Files\Autodesk" -Directory -Filter "Inventor 20*" -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
if ($inv) { Ok "$($inv.Name) gasit in $($inv.FullName)" } else { Warn "Inventor nu a fost gasit. Instaleaza Autodesk Inventor (2025 sau mai nou) si porneste-l o data." }

Step "2. Python"
if (HasPython) { Ok (& python --version) }
else {
    Warn "Python nu e instalat."
    if ((Get-Command winget -ErrorAction SilentlyContinue) -and (Ask "Instalez Python 3.13 cu winget?")) {
        winget install -e --id Python.Python.3.13 --accept-package-agreements --accept-source-agreements
        RefreshPath
        if (HasPython) { Ok (& python --version) } else { Warn "Python instalat, dar nu apare in PATH. Redeschide PowerShell si ruleaza din nou install.ps1."; exit 1 }
    } else { Warn "Instaleaza Python de pe https://www.python.org (bifeaza 'Add Python to PATH') si ruleaza din nou."; exit 1 }
}

Step "3. Biblioteci Python"
& python -m pip install --upgrade pywin32 2>&1 | Out-Null
& python -c "import win32com.client" 2>$null
if ($LASTEXITCODE -eq 0) { Ok "pywin32 instalat" } else { Warn "pywin32 nu s-a putut instala"; exit 1 }
if (Ask "Instalez si bibliotecile optionale (pillow, openpyxl, pypdf, pymupdf) pentru imagini, Excel si PDF?") {
    & python -m pip install --upgrade pillow openpyxl pypdf pymupdf 2>&1 | Out-Null
    & python -c "import PIL, openpyxl, pypdf, pymupdf" 2>$null
    if ($LASTEXITCODE -eq 0) { Ok "pillow, openpyxl, pypdf, pymupdf instalate" } else { Warn "Unele biblioteci optionale nu s-au instalat" }
}

Step "4. Git"
if (Get-Command git -ErrorAction SilentlyContinue) {
    Ok (& git --version)
    if (-not (& git config --global user.email)) { Warn "Seteaza-ti identitatea:  git config --global user.name ""Nume""  si  git config --global user.email ""email""" }
} else {
    Warn "Git nu e instalat (recomandat pentru istoric si GitHub)."
    if ((Get-Command winget -ErrorAction SilentlyContinue) -and (Ask "Instalez Git cu winget?")) { winget install -e --id Git.Git --accept-package-agreements --accept-source-agreements; RefreshPath }
}

Step "5. Structura de proiect"
foreach ($d in "_scripts","Piese","Ansambluri","Achizitionate","Desene\PDF","Documentatie") {
    New-Item -ItemType Directory -Force -Path (Join-Path $ProjectDir $d) -ErrorAction Stop | Out-Null
}
Ok "Structura de proiect: $ProjectDir"
# Fisierele din _scripts se copiaza doar daca lipsesc: biblioteca poate fi extinsa in proiect si nu trebuie suprascrisa.
foreach ($f in "inventor_lib.py","exemplu_placa.py","exemplu_ansamblu.py") {
    $src = Join-Path $Kit "lucru-cu-claude\exemple\$f"
    $dst = Join-Path $ProjectDir "_scripts\$f"
    if (-not (Test-Path $dst)) { Copy-Item $src $dst -ErrorAction Stop; Ok "Copiat _scripts\$f" }
    elseif ((Get-FileHash $src).Hash -eq (Get-FileHash $dst).Hash) { Ok "_scripts\$f exista deja (identic cu kitul)" }
    else { Warn "_scripts\$f exista deja si difera de kit - NU l-am suprascris. Versiunea din kit: $src" }
}

if ($Test) {
    Step "6. Test complet: piese, ansamblu, interferente, desene PDF, BOM (porneste Inventor daca e inchis, ~1-3 minute)"
    Push-Location (Join-Path $ProjectDir "_scripts")
    $env:PYTHONIOENCODING = "utf-8"
    try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch { }   # diacriticele din mesajele testului
    & python exemplu_ansamblu.py
    if ($LASTEXITCODE -eq 0) { Ok "Testul cu Inventor a mers (rezultatele sunt in $env:TEMP\exemplu_ansamblu)" } else { Warn "Testul cu Inventor a esuat - vezi mesajele de mai sus" }
    Pop-Location
}

Step "Urmatorii pasi in Claude"
Write-Host @"
  1. Instaleaza aplicatia Claude pentru desktop (https://claude.ai/download) si autentifica-te.
  2. In aplicatia desktop, la extensii, instaleaza 'Windows-MCP'
     (sau manual: https://github.com/CursorTouch/Windows-MCP).
  3. Adauga folderul de proiect in Claude ('Add folder'):
         $ProjectDir
  4. Incarca skill-ul in contul tau Claude (la Skills / Capabilities, 'Upload skill'):
         $(Join-Path $Kit 'kit\proiectare-inventor.skill')
  5. Optional: activeaza 'Computer use' in setarile aplicatiei desktop.
  6. Scrie-i lui Claude, de exemplu:
         'Ruleaza _scripts\exemplu_ansamblu.py din folderul de proiect si arata-mi desenele.'
  Detalii: lucru-cu-claude\README.md
"@
