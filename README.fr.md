[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 100 → 5000 ppm/℃ : une falaise de 50× dans la stabilité de phase des câbles coaxiaux

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Une seule logique de table IEC 60339 / GB/T 11450, un seul axe poussé de 100 à 5000 ppm/℃ : la stabilité de phase en sortie est multipliée par 50, alors que le seuil d'acceptation reste à 200 ppm/℃.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| Sous-catégorie | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02813` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Quatre jeux de paramètres reproductibles couvrent 100 à 5000 ppm/℃. Seule la borne basse (100 ppm/℃) reste sous le seuil de 200 ppm/℃ ; les trois autres sont critiques, avec un écart maximal de 4900 % par rapport à la référence.

### Questions traitées dans le rapport complet

- **Pourquoi un seul des quatre cas est-il sûr ?**
- **L'écart de 100 à 5000 ppm/℃ correspond-il à une différence matérielle réelle ?**
- **La longueur du câble influence-t-elle le résultat ?**
- **Et si mon câble mesuré est à 2000 ppm/℃ ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
| --- | --- | --- | ---: | --- | --- |
| `e5-rf_passive-02-012--lt-3940` | `length_m` | number | 1 | m | m, cm, mm, ft |
| `e5-rf_passive-02-012--lt-3940` | `frequency_ghz` | number | 10 | GHz | GHz, MHz, kHz |
| `e5-rf_passive-02-012--lt-3940` | `temp_change_c` | number | 25 | ℃ | ℃, K, ℉ |
| `e5-rf_passive-02-012--lt-3940` | `loss_temp_coeff_db_m_c` | number | 0.0005 | dB/(m·℃) | dB/(m·℃), dB/(m·K), dB/(ft·℃) |
| `e5-rf_passive-02-012--lt-3940` | `phase_temp_coeff_ppm_c` | number | 150 | ppm/℃ | ppm/℃, ppm/K |
| `e5-rf_passive-02-012--lt-3940` | `insertion_loss_db` | number | 1.5 | dB | dB |
| `e5-rf_passive-02-012--lt-3940` | `reference_phase_deg` | number | 360 | ° | °, rad |
| `e5-rf_passive-02-012--lt-3940` | `phase_stability_limit_ppm_c` | number | 200 | ppm/℃ | ppm/℃, ppm/K |
| `lt-03-013--lt-1137` | `wire_od_mm` | number | 4 | mm | mm, cm, m, in |
| `lt-03-013--lt-1137` | `conduit_id_mm` | number | 15.8 | mm | mm, cm, m, in |
| `lt-03-013--lt-1137` | `wire_count` | number | 3 | pcs | pcs |
| `lt-03-013--lt-1137` | `fill_limit_pct` | number | 40 | % | % |

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
| --- | --- | --- | ---: | :---: |
| `e5-rf_passive-02-012--lt-3940` | `loss_temp_coefficient_db_c` | dB/℃ | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `insertion_loss_drift_db` | dB | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `final_insertion_loss_db` | dB | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `phase_drift_deg` | ° | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `final_phase_deg` | ° | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `delay_drift_ps` | ps | 6 |  |
| `e5-rf_passive-02-012--lt-3940` | `electrical_length_change_ppm` | ppm | 4 |  |
| `e5-rf_passive-02-012--lt-3940` | `phase_stability_ppm_c` | ppm/℃ | 4 | ✓ |
| `e5-rf_passive-02-012--lt-3940` | `stability_ratio` | - | 4 |  |
| `lt-03-013--lt-1137` | `fill_ratio_pct` | % | 3 | ✓ |
| `lt-03-013--lt-1137` | `total_wire_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `conduit_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `single_wire_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `remaining_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `max_wire_count` | pcs | 0 |  |
| `lt-03-013--lt-1137` | `id_od_ratio` | - | 3 |  |
| `lt-03-013--lt-1137` | `fill_margin_pct` | % | 3 |  |

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e5-rf_passive-02-012--lt-3940` | — |
| `lt-03-013--lt-1137` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[IEC 60339 / GB/T 11450 — Câbles coaxiaux de communication : calculateur du coefficient de température et de la stabilité de phase des ensembles de test à phase stable et faible perte](https://www.supercalculator.top/fr/calc/e5-rf_passive-02-012--lt-3940)** — `LT-3940` / `e5-rf_passive-02-012--lt-3940`
  - Entrées: length_m (m), frequency_ghz (GHz), temp_change_c (℃), loss_temp_coeff_db_m_c (dB/(m·℃)), phase_temp_coeff_ppm_c (ppm/℃), insertion_loss_db (dB), reference_phase_deg (°), phase_stability_limit_ppm_c (ppm/℃)
  - Sorties: loss_temp_coefficient_db_c (dB/℃), insertion_loss_drift_db (dB), final_insertion_loss_db (dB), phase_drift_deg (°), final_phase_deg (°), delay_drift_ps (ps), electrical_length_change_ppm (ppm), phase_stability_ppm_c (ppm/℃), stability_ratio (-)
  - Référence normative: `EXT5-IEC60339` · Source: `src/e5-rf_passive-02-012--lt-3940.js`, `src/e5-rf_passive-02-012--lt-3940.py`
- **[Fil cuivre BV 2,5mm² · Taux de remplissage de conduit](https://www.supercalculator.top/fr/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - Entrées: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - Sorties: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - Référence normative: `AUTH-LT-GB50217` · Source: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## Structure du dépôt

```text
100-5000-ppm-c-a-50-cliff-in-coax-phase-stability-temperature/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/fr/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
