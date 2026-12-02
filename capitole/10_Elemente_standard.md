# 10. Elemente standard și piese cumpărate

## 10.1 Organe de asamblare

| Element | Standard uzual | Observații |
|---|---|---|
| Șurub cap hexagonal | ISO 4014 (filet parțial) / ISO 4017 (filet complet) | Clase 8.8 uzual, 10.9 solicitări mari |
| Șurub cap cilindric imbus | ISO 4762 | Spațiu mic, cap îngropat în lamaj |
| Șurub cap înecat | ISO 10642 / DIN 7991 | Lamaj conic 90° |
| Piuliță hexagonală | ISO 4032 / DIN 934 | Clasa piuliței ≥ clasa șurubului |
| Piuliță autoblocantă (inel nylon) | ISO 7040 / DIN 982 (normală), ISO 10511 / DIN 985 (joasă) | La vibrații |
| Șaibă plată | ISO 7089 / DIN 125 | Sub piuliță / cap pe suprafețe moi sau găuri mari |
| Bară filetată | DIN 975 | Reglaje, tiranți |
| Știft cilindric | ISO 2338 / ISO 8734 | Poziționare precisă, alezat la montaj |
| Pană paralelă | DIN 6885 | Transmitere moment ax–butuc |
| Inel elastic | DIN 471 (ax) / DIN 472 (alezaj) | Fixare axială |

Reguli:
- **Gaura de trecere** pentru șurub (ISO 273): de exemplu M6 → Ø6,6; M8 → Ø9; M10 → Ø11; M12 → Ø13,5 (seria mijlocie).
- **Burghiul pentru filet**: M6 → Ø5; M8 → Ø6,8; M10 → Ø8,5; M12 → Ø10,2.
- Lungimea de înșurubare în oțel ≥ 1 × d; în aluminiu ≈ 2 × d.
- Ia piesele standard din **Content Center** sau din cataloagele producătorilor, nu le modela de la zero.

## 10.2 Lagăre și rulmenți

- Lagăre carcasate (UCF, UCFL, UCP): rapide de montat, cu autoaliniere; se prind cu șuruburi pe plăci.
- Alegerea: după diametrul axului, sarcină, turație, mediu (praf, umezeală).
- Modelele 3D se descarcă de la producător (SKF, FAG, NTN, Asahi) sau din biblioteci (TraceParts, 3DContentCentral), în format STEP.

## 10.3 Motoreductoare

- Date necesare: turația de ieșire, momentul la ieșire, factorul de serviciu, poziția de montaj, tipul ieșirii (ax plin / ax tubular), flanșa (B5 / B14 / PAM).
- **Momentul necesar** cu rezervă: dacă momentul calculat e aproape de momentul nominal al reductorului, crește raportul de transmisie sau mărimea.
- **Ungerea** depinde de poziția de montaj (ieșirea în sus sau în jos) → verifică în catalog.
- Ia desenul și cotele din catalogul producătorului (de ex. SITI, catalogul MU) și modelează un gabarit simplificat.

## 10.4 Piese cumpărate în model

- Setează-le **Purchased** în BOM.
- Model simplificat (gabarit + interfețe de montaj) e suficient; un model detaliat încarcă ansamblul inutil.
- Notează în iProperties: producător, cod de comandă, furnizor.
