[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 100 → 5000 ppm/℃：同轴稳相电缆温度相位漂移的 50 倍断层

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**同一套 IEC 60339 / GB/T 11450 查表逻辑，只把工况强度从 100 ppm/℃ 推到 5000 ppm/℃，输出相位稳定度放大 50 倍，而判定阈值只有 200 ppm/℃。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| 二级子类 | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-02813` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 4 组真实参数跑出 100 ~ 5000 ppm/℃ 的相位稳定度跨度：只有下限边界（100 ppm/℃）落在 200 ppm/℃ 阈值之内，其余 3 组全部判为 critical，最大偏离基准 4900%。

### 完整报告中的高频问题

- **为什么 4 组参数里只有 1 组是 safe？**
- **100 到 5000 ppm/℃ 的 50 倍差距是真实器件差异吗？**
- **长度变化对结果有影响吗？**
- **如果我的电缆实测是 2000 ppm/℃ 该怎么办？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e5-rf_passive-02-012--lt-3940` | — |
| `lt-03-013--lt-1137` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[IEC 60339 / GB/T 11450 同轴通信电缆 · 稳相低损耗测试电缆组件温度系数与相位稳定度计算器](https://www.supercalculator.top/zh-cn/calc/e5-rf_passive-02-012--lt-3940)** — `LT-3940` / `e5-rf_passive-02-012--lt-3940`
  - 输入参数: length_m (m), frequency_ghz (GHz), temp_change_c (℃), loss_temp_coeff_db_m_c (dB/(m·℃)), phase_temp_coeff_ppm_c (ppm/℃), insertion_loss_db (dB), reference_phase_deg (°), phase_stability_limit_ppm_c (ppm/℃)
  - 输出结果: loss_temp_coefficient_db_c (dB/℃), insertion_loss_drift_db (dB), final_insertion_loss_db (dB), phase_drift_deg (°), final_phase_deg (°), delay_drift_ps (ps), electrical_length_change_ppm (ppm), phase_stability_ppm_c (ppm/℃), stability_ratio (-)
  - 标准依据: `EXT5-IEC60339` · 源码: `src/e5-rf_passive-02-012--lt-3940.js`, `src/e5-rf_passive-02-012--lt-3940.py`
- **[BV 2.5mm² 铜芯线 · 穿管填充率校核](https://www.supercalculator.top/zh-cn/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 输入参数: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 输出结果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 标准依据: `AUTH-LT-GB50217` · 源码: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/zh-cn/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
