---
language:
  - de
license: cc-by-4.0
pretty_name: Deutschsprachige Gesprächsfragen für Zweiergespräche (405 Fragen, 10 Kategorien)
tags:
  - german
  - conversation
  - prompts
  - dialogue
  - psychology
  - relationships
  - nlp
---

# gespraechsfragen-de (CC BY 4.0)

Offener, strukturierter Datensatz mit **405 deutschsprachigen Gesprächsfragen** in **10 Alltagskontexten** – als CSV (`gespraechsfragen.csv`), JSON (`gespraechsfragen.json`) sowie als Zero-Dependency-Paket für Python und JavaScript/ESM.

Entstanden für **[Näher](https://naeher.moersbergerit.de/)** – eine kostenlose, werbefreie und im Browser Ende-zu-Ende-verschlüsselte Web-App für Gespräche zu zweit (ohne Konto, Antworten werden erst sichtbar, wenn beide geantwortet haben).

## Enthaltene Kategorien

| Slug | Kategorie | Anzahl | Quelle |
|---|---|---:|---|
| `36-fragen-zum-verlieben` | 36 Fragen zum Verlieben (Aron-Struktur) | 36 | [moersbergerit.de/naeher/36-fragen-zum-verlieben/](https://www.moersbergerit.de/naeher/36-fragen-zum-verlieben/) |
| `fragen-erstes-date` | Fragen zum Kennenlernen fürs erste Date | 50 | [moersbergerit.de/naeher/fragen-erstes-date/](https://www.moersbergerit.de/naeher/fragen-erstes-date/) |
| `tiefe-fragen-fuer-paare` | 49 tiefe Fragen für Paare | 49 | [moersbergerit.de/naeher/tiefe-fragen-fuer-paare/](https://www.moersbergerit.de/naeher/tiefe-fragen-fuer-paare/) |
| `tiefgruendige-fragen` | Tiefgründige Fragen | 40 | [moersbergerit.de/naeher/tiefgruendige-fragen/](https://www.moersbergerit.de/naeher/tiefgruendige-fragen/) |
| `fragen-an-freunde` | Fragen an Freunde | 40 | [moersbergerit.de/naeher/fragen-an-freunde/](https://www.moersbergerit.de/naeher/fragen-an-freunde/) |
| `fragen-fernbeziehung` | 40 Fragen für die Fernbeziehung | 40 | [moersbergerit.de/naeher/fragen-fernbeziehung/](https://www.moersbergerit.de/naeher/fragen-fernbeziehung/) |
| `fragen-an-eltern` | Fragen an Eltern und Großeltern | 40 | [moersbergerit.de/naeher/fragen-an-eltern/](https://www.moersbergerit.de/naeher/fragen-an-eltern/) |
| `fragen-an-alte-freunde` | Fragen an alte Freunde | 30 | [moersbergerit.de/naeher/fragen-an-alte-freunde/](https://www.moersbergerit.de/naeher/fragen-an-alte-freunde/) |
| `fragen-zum-kennenlernen` | 40 Fragen zum Kennenlernen | 40 | [moersbergerit.de/naeher/fragen-zum-kennenlernen/](https://www.moersbergerit.de/naeher/fragen-zum-kennenlernen/) |
| `kennenlernfragen-team` | Kennenlernfragen für Teams | 40 | [moersbergerit.de/naeher/kennenlernfragen-team/](https://www.moersbergerit.de/naeher/kennenlernfragen-team/) |

## Installation & Nutzung

```bash
npm install gespraechsfragen-de
# oder
pip install gespraechsfragen-de
```

```python
from gespraechsfragen import list_kategorien, random_frage

print(len(list_kategorien()))  # 10
print(random_frage("tiefe-fragen-fuer-paare")["frage"])
```

```js
import { listKategorien, randomFrage } from "gespraechsfragen-de";

console.log(listKategorien().length); // 10
console.log(randomFrage("fragen-erstes-date").frage);
```

## Lizenz & Zitierhinweis

**CC BY 4.0** – frei nutzbar für Forschung, NLP/Dialog-Evaluation, Workshops und eigene Projekte bei Namensnennung:
`Marvin Mörsberger (MoersbergerIT) – Näher Gesprächsfragen (https://naeher.moersbergerit.de/)`.
