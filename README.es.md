[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# 100 → 5000 ppm/℃: un acantilado de 50× en la estabilidad de fase del cable coaxial

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Una misma lógica de consulta IEC 60339 / GB/T 11450, un solo eje llevado de 100 a 5000 ppm/℃: la estabilidad de fase de salida se multiplica por 50, mientras el umbral de aceptación sigue en 200 ppm/℃.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| Subcategoría | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-02813` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> Cuatro conjuntos de parámetros reproducibles abarcan de 100 a 5000 ppm/℃. Solo el límite inferior (100 ppm/℃) queda dentro del umbral de 200 ppm/℃; los otros tres se marcan como críticos, con una desviación máxima del 4900 % frente a la referencia.

### Preguntas respondidas en el informe completo

- **¿Por qué solo uno de los cuatro casos es seguro?**
- **¿La diferencia de 100 a 5000 ppm/℃ es una diferencia real de hardware?**
- **¿La longitud del cable afecta el resultado?**
- **¿Y si mi cable medido está en 2000 ppm/℃?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `e5-rf_passive-02-012--lt-3940` | — |
| `lt-03-013--lt-1137` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[IEC 60339 / GB/T 11450 — Cables coaxiales de comunicación: calculadora del coeficiente de temperatura y de la estabilidad de fase de conjuntos de prueba de fase estable y baja pérdida](https://www.supercalculator.top/es/calc/e5-rf_passive-02-012--lt-3940)** — `LT-3940` / `e5-rf_passive-02-012--lt-3940`
  - Entradas: length_m (m), frequency_ghz (GHz), temp_change_c (℃), loss_temp_coeff_db_m_c (dB/(m·℃)), phase_temp_coeff_ppm_c (ppm/℃), insertion_loss_db (dB), reference_phase_deg (°), phase_stability_limit_ppm_c (ppm/℃)
  - Salidas: loss_temp_coefficient_db_c (dB/℃), insertion_loss_drift_db (dB), final_insertion_loss_db (dB), phase_drift_deg (°), final_phase_deg (°), delay_drift_ps (ps), electrical_length_change_ppm (ppm), phase_stability_ppm_c (ppm/℃), stability_ratio (-)
  - Referencia normativa: `EXT5-IEC60339` · Código fuente: `src/e5-rf_passive-02-012--lt-3940.js`, `src/e5-rf_passive-02-012--lt-3940.py`
- **[Cable de cobre BV 2,5mm² · Tasa de llenado de tubo](https://www.supercalculator.top/es/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - Entradas: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - Salidas: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - Referencia normativa: `AUTH-LT-GB50217` · Código fuente: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/es/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
