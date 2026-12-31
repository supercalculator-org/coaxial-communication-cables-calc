[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 100 → 5000 ppm/℃：同軸穩相電纜溫度相位漂移的 50 倍斷層

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**同一套 IEC 60339 / GB/T 11450 查表邏輯，只把工況強度從 100 ppm/℃ 推到 5000 ppm/℃，輸出相位穩定度放大 50 倍，而判定閾值只有 200 ppm/℃。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| 二級子類 | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-02813` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 4 組真實引數跑出 100 ~ 5000 ppm/℃ 的相位穩定度跨度：只有下限邊界（100 ppm/℃）落在 200 ppm/℃ 閾值之內，其餘 3 組全部判為 critical，最大偏離基準 4900%。

### 完整報告中的高頻問題

- **為什麼 4 組引數裡只有 1 組是 safe？**
- **100 到 5000 ppm/℃ 的 50 倍差距是真實器件差異嗎？**
- **長度變化對結果有影響嗎？**
- **如果我的電纜實測是 2000 ppm/℃ 該怎麼辦？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e5-rf_passive-02-012--lt-3940` | — |
| `lt-03-013--lt-1137` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[IEC 60339 / GB/T 11450 同軸通訊電纜 · 穩相低損耗測試電纜元件溫度係數與相位穩定度計算器](https://www.supercalculator.top/zh-tw/calc/e5-rf_passive-02-012--lt-3940)** — `LT-3940` / `e5-rf_passive-02-012--lt-3940`
  - 輸入參數: length_m (m), frequency_ghz (GHz), temp_change_c (℃), loss_temp_coeff_db_m_c (dB/(m·℃)), phase_temp_coeff_ppm_c (ppm/℃), insertion_loss_db (dB), reference_phase_deg (°), phase_stability_limit_ppm_c (ppm/℃)
  - 輸出結果: loss_temp_coefficient_db_c (dB/℃), insertion_loss_drift_db (dB), final_insertion_loss_db (dB), phase_drift_deg (°), final_phase_deg (°), delay_drift_ps (ps), electrical_length_change_ppm (ppm), phase_stability_ppm_c (ppm/℃), stability_ratio (-)
  - 標準依據: `EXT5-IEC60339` · 原始碼: `src/e5-rf_passive-02-012--lt-3940.js`, `src/e5-rf_passive-02-012--lt-3940.py`
- **[BV 2.5mm² 銅芯線 · 穿管填充率校核](https://www.supercalculator.top/zh-tw/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 輸入參數: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 輸出結果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 標準依據: `AUTH-LT-GB50217` · 原始碼: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/zh-tw/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
