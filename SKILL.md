---
name: 100-5000-ppm-c-a-50-cliff-in-coax-phase-stability-temperature
description: 'Data comparison report: 100 → 5000 ppm/℃: a 50× cliff in coax phase stability under temperature. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '100 → 5000 ppm/℃: a 50× cliff in coax phase stability under temperature'
  - 'coax phase stability'
  - 'IEC 60339'
  - 'GB/T 11450'
  - 'phase stable cable'
  - 'temperature coefficient ppm/℃'
  - 'e5-rf_passive-02-012--lt-3940'
  - 'lt-03-013--lt-1137'
---

# 100 → 5000 ppm/℃: a 50× cliff in coax phase stability under temperature

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

One IEC 60339 / GB/T 11450 lookup logic, one axis pushed from 100 to 5000 ppm/℃ — the output phase stability scales 50×, while the pass threshold stays at 200 ppm/℃.

Domain: **Long-tail Lookup Tables / 长尾查表** (`LT`), sub-category `LT-03` (Cable & Electrical Tables). Article `TRD-02813`, key `coax-cable-phase-stability-extreme-100-to-5000-ppm`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `LT-3940` — IEC 60339 / GB/T 11450 Coaxial Communication Cables — Phase-Stable Low-Loss Test Cable Assembly Temperature Coefficient and Phase Stability Calculator

- Slug: `e5-rf_passive-02-012--lt-3940` · Site: https://www.supercalculator.top/calc/e5-rf_passive-02-012--lt-3940 · Standard: `EXT5-IEC60339`
- Source: `src/e5-rf_passive-02-012--lt-3940.js` / `src/e5-rf_passive-02-012--lt-3940.py`
- Inputs:
  - `length_m` (number, default `1`, unit `m`, allowed: m / cm / mm / ft)
  - `frequency_ghz` (number, default `10`, unit `GHz`, allowed: GHz / MHz / kHz)
  - `temp_change_c` (number, default `25`, unit `℃`, allowed: ℃ / K / ℉)
  - `loss_temp_coeff_db_m_c` (number, default `0.0005`, unit `dB/(m·℃)`, allowed: dB/(m·℃) / dB/(m·K) / dB/(ft·℃))
  - `phase_temp_coeff_ppm_c` (number, default `150`, unit `ppm/℃`, allowed: ppm/℃ / ppm/K)
  - `insertion_loss_db` (number, default `1.5`, unit `dB`, allowed: dB)
  - `reference_phase_deg` (number, default `360`, unit `°`, allowed: ° / rad)
  - `phase_stability_limit_ppm_c` (number, default `200`, unit `ppm/℃`, allowed: ppm/℃ / ppm/K)
- Outputs:
  - `loss_temp_coefficient_db_c` (unit `dB/℃`, precision 6)
  - `insertion_loss_drift_db` (unit `dB`, precision 6)
  - `final_insertion_loss_db` (unit `dB`, precision 6)
  - `phase_drift_deg` (unit `°`, precision 6)
  - `final_phase_deg` (unit `°`, precision 6)
  - `delay_drift_ps` (unit `ps`, precision 6)
  - `electrical_length_change_ppm` (unit `ppm`, precision 4)
  - `phase_stability_ppm_c` (unit `ppm/℃`, precision 4, PRIMARY)
  - `stability_ratio` (unit `-`, precision 4)

### `LT-1137` — BV 2.5mm² Copper Wire · Conduit Fill Ratio Check

- Slug: `lt-03-013--lt-1137` · Site: https://www.supercalculator.top/calc/lt-03-013--lt-1137 · Standard: `AUTH-LT-GB50217`
- Source: `src/lt-03-013--lt-1137.js` / `src/lt-03-013--lt-1137.py`
- Inputs:
  - `wire_od_mm` (number, default `4`, unit `mm`, allowed: mm / cm / m / in)
  - `conduit_id_mm` (number, default `15.8`, unit `mm`, allowed: mm / cm / m / in)
  - `wire_count` (number, default `3`, unit `pcs`, allowed: pcs)
  - `fill_limit_pct` (number, default `40`, unit `%`, allowed: %)
- Outputs:
  - `fill_ratio_pct` (unit `%`, precision 3, PRIMARY)
  - `total_wire_area_mm2` (unit `mm²`, precision 4)
  - `conduit_area_mm2` (unit `mm²`, precision 4)
  - `single_wire_area_mm2` (unit `mm²`, precision 4)
  - `remaining_area_mm2` (unit `mm²`, precision 4)
  - `max_wire_count` (unit `pcs`, precision 0)
  - `id_od_ratio` (unit `-`, precision 3)
  - `fill_margin_pct` (unit `%`, precision 3)

## When to use

- Answering quantitative questions in Long-tail Lookup Tables / Cable & Electrical Tables, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
