[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 100 → 5000 ppm/℃：同軸ケーブルの温度位相安定度に現れた 50 倍の断崖

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**IEC 60339 / GB/T 11450 の同一ルックアップ論理で、工况強度だけを 100 ppm/℃ から 5000 ppm/℃ へ押し上げると、出力の位相安定度は 50 倍に拡大。一方、判定しきい値は 200 ppm/℃ のまま。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| サブカテゴリ | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-02813` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 再現可能な 4 組のパラメータで 100〜5000 ppm/℃ の幅を実測。200 ppm/℃ のしきい値内に収まったのは下限境界（100 ppm/℃）のみで、残り 3 組はすべて critical、最大で基準比 +4900%。

### 本レポートで回答するよくある質問

- **4 組のうち safe が 1 組だけなのはなぜですか？**
- **100 から 5000 ppm/℃ の 50 倍は実機の差ですか？**
- **ケーブル長の変化は結果に影響しますか？**
- **実測が 2000 ppm/℃ だった場合は？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e5-rf_passive-02-012--lt-3940` | — |
| `lt-03-013--lt-1137` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[IEC 60339 / GB/T 11450 同軸通信ケーブル · 位相安定型低損失テストケーブル集合体の温度係数と位相安定度計算機](https://www.supercalculator.top/ja/calc/e5-rf_passive-02-012--lt-3940)** — `LT-3940` / `e5-rf_passive-02-012--lt-3940`
  - 入力パラメータ: length_m (m), frequency_ghz (GHz), temp_change_c (℃), loss_temp_coeff_db_m_c (dB/(m·℃)), phase_temp_coeff_ppm_c (ppm/℃), insertion_loss_db (dB), reference_phase_deg (°), phase_stability_limit_ppm_c (ppm/℃)
  - 出力結果: loss_temp_coefficient_db_c (dB/℃), insertion_loss_drift_db (dB), final_insertion_loss_db (dB), phase_drift_deg (°), final_phase_deg (°), delay_drift_ps (ps), electrical_length_change_ppm (ppm), phase_stability_ppm_c (ppm/℃), stability_ratio (-)
  - 準拠規格: `EXT5-IEC60339` · ソース: `src/e5-rf_passive-02-012--lt-3940.js`, `src/e5-rf_passive-02-012--lt-3940.py`
- **[BV 2.5mm² 銅芯線・管路充填率検証](https://www.supercalculator.top/ja/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 入力パラメータ: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 出力結果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 準拠規格: `AUTH-LT-GB50217` · ソース: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/ja/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e5-rf_passive-02-012--lt-3940.js"); console.log(calculate({"length_m":1,"frequency_ghz":10,"temp_change_c":25,"loss_temp_coeff_db_m_c":0.0005,"phase_temp_coeff_ppm_c":150,"insertion_loss_db":1.5,"reference_phase_deg":360,"phase_stability_limit_ppm_c":200}, {"length_m":"m","frequency_ghz":"GHz","temp_change_c":"℃","loss_temp_coeff_db_m_c":"dB/(m·℃)","phase_temp_coeff_ppm_c":"ppm/℃","insertion_loss_db":"dB","reference_phase_deg":"°","phase_stability_limit_ppm_c":"ppm/℃"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e5-rf_passive-02-012--lt-3940.py'); print(m['calculate']({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
