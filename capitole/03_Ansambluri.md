# 3. Ansambluri

## 3.1 Structura ansamblului

- Împarte mașina în **subansambluri** care corespund montajului real: cadru, rotor, buncăr, acționare. Un subansamblu = ceva ce se montează separat și apoi se pune pe mașină.
- Ansamblul general (GA) conține subansamblurile, nu sute de piese individuale.
- Prima componentă inserată se **fixează (Ground)**. De obicei cadrul.

## 3.2 Constrângeri și grade de libertate

O piesă liberă are 6 grade de libertate: 3 translații și 3 rotații. Constrângerile le elimină:

| Constrângere | Ce face | Exemplu |
|---|---|---|
| Mate (suprapunere) | Fețe față în față sau axe coliniare | Talpa pe pardoseală, ax în lagăr |
| Flush (aliniere) | Fețe în același plan, aceeași direcție | Fețe laterale aliniate |
| Angle (unghi) | Unghi între fețe sau axe | Poziția rotorului `Unghi_rotor` |
| Tangent | Contact cilindru–plan | Rolă pe șină |
| Insert | Ax + față într-o singură comandă | Șurub în gaură |

- **Joints** (Inventor): alternativă mai rapidă, definește direct tipul legăturii (rigid, rotație, glisare, cilindric).
- Lasă libere doar gradele de libertate care există în realitate: rotorul se rotește, placa urcă și coboară. Așa poți verifica mișcarea.

## 3.3 Verificări obligatorii

- **Analyze Interference**: nicio interferență între piese, în toate pozițiile importante (de exemplu la cursa minimă, nominală și maximă a unui reglaj).
- **Mișcare pe toată cursa**: comanzi parametrul de mișcare sau tragi de piesă (Drive constraint).
- **Jocuri de montaj**: o cheie trebuie să încapă la șurub, un șurub trebuie să poată fi introdus.
- **Mase și centru de greutate** (iProperties → Physical): pentru transport, ridicare și stabilitate.

## 3.4 Structura BOM (BOM Structure)

| Tip | Ce înseamnă | Exemplu |
|---|---|---|
| Normal | Piesă fabricată, apare în BOM | Plăci, axe |
| Purchased | Piesă cumpărată; subansamblul apare ca un singur rând | Lagăr UCF209, motoreductor, șuruburi |
| Phantom | Grupare doar în model; piesele ei apar direct în ansamblul-părinte | Grup de piese pentru comoditate |
| Reference | Doar pentru vizualizare, nu apare în BOM | Sacul, pardoseala, piese ale clientului |
| Inseparable | Subansamblu care nu se poate desface (de ex. sudat) | Cadrul sudat |

Setarea se face în piesă/subansamblu: Tools → Document Settings → Bill of Materials, sau din fereastra BOM a ansamblului.

## 3.5 Construcții sudate (Weldment)

- Un ansamblu de tip **Weldment** are trei etape: pregătire (teșiri) → suduri (cordoane) → prelucrări după sudare (găuri, alezaje făcute după sudare).
- Important pentru piesele care se prelucrează **după sudare** (de ex. butucii P31/P32 sudați pe flanșe, alezați după).

## 3.6 Bune practici

- Nu salva ansamblul cu „aspecte” temporare (culori, piese ascunse pentru vizualizare). Folosește **View Representations** pentru asta.
- **Model States** (în versiunile mai vechi: Level of Detail): variante simplificate sau configurații ale ansamblurilor mari.
- Piesele cumpărate: descarcă modelul de la producător (STEP), salvează-l separat, setează-l **Purchased**.
- Ține un singur fișier pentru o piesă folosită de mai multe ori (instanțe), nu copii.
