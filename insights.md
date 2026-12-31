# 100 → 5000 ppm/℃: a 50× cliff in coax phase stability under temperature

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)

## English

**One IEC 60339 / GB/T 11450 lookup logic, one axis pushed from 100 to 5000 ppm/℃ — the output phase stability scales 50×, while the pass threshold stays at 200 ppm/℃.**

> **Key takeaway**: Four reproducible parameter sets span 100 to 5000 ppm/℃. Only the lower bound (100 ppm/℃) lands inside the 200 ppm/℃ threshold; the other three are all flagged critical, with the worst case 4900% above baseline.

## The one-line finding

Run the same IEC 60339 / GB/T 11450 coaxial cable lookup and push a single axis — load intensity — from 100 ppm/℃ to 5000 ppm/℃. The output phase stability scales **50×**, while the pass threshold never moves from 200 ppm/℃.

## How the four cases were run

Fixed inputs: 10 GHz, 25 ℃ temperature change, loss temperature coefficient 0.0005 dB/(m·℃), insertion loss 1.5 dB, reference phase 360°, phase stability limit 200 ppm/℃. The only swept axis is the phase temperature coefficient (100 / 2000 / 4250 / 5000 ppm/℃) paired with cable length (164.008 / 430.006 / 745.003 / 850.002 m).

| Case | Length (m) | Phase temp. coeff. (ppm/℃) | Output phase stability (ppm/℃) | Verdict | Delta vs baseline |
| --- | --- | --- | --- | --- | --- |
| Lower bound | 164.008 | 100 | 100 | safe | 0% |
| Standard baseline | 430.006 | 2000 | 2000 | critical | +1900% |
| Upper bound | 745.003 | 4250 | 4250 | critical | +4150% |
| Out-of-range stress | 850.002 | 5000 | 5000 | critical | +4900% |

## Where the contrast lives

**First, threshold and measurement are not on the same scale.** The limit is 200 ppm/℃; the three failing cases are 10×, 21.25× and 25× that limit. Past the standard baseline, the verdict is not "near the edge" — it is "far beyond it."

**Second, the safe zone is exactly one cell wide.** Only the lower bound triggers threshold index 0. The other three all trigger index 2. This is a cliff, not a gradient.

**Third, the deviation grows monotonically and steeply.** Against the 100 ppm/℃ baseline, the three higher cases deviate by 1900% / 4150% / 4900%. The lookup logic is highly sensitive to the phase temperature coefficient and transmits it almost linearly.

## Why 200 ppm/℃ is the dividing line

For phase-stable, low-loss test cable assemblies, phase stability describes how much electrical-length phase drifts per 1 ℃ of temperature change, in ppm. 200 ppm/℃ is a common acceptance line for test-grade assemblies. Above 2000 ppm/℃, phase drift is large enough to break vector network analyzer phase-consistency calibration. That is why the 4250 and 5000 ppm/℃ cases are explicitly labelled **extreme-boundary references** — they show how the model behaves outside the normal envelope, not what a purchasable assembly is rated at.

## How to use this

1. Enter your real length and temperature coefficient into the [coaxial cable phase stability lookup](https://www.supercalculator.top/calc/e5-rf_passive-02-012--lt-3940) to get your own verdict band.
2. If the result is critical, shorten the run or move to a lower-coefficient phase-stable cable before raising test power.
3. For the wiring side of the same rack, pair it with the [BV 2.5 mm² copper conductor conduit fill check](https://www.supercalculator.top/calc/lt-03-013--lt-1137).

## Data notes

Every number here comes from a reproducible parameter sweep with no manual adjustment. The upper-bound and out-of-range cases are deliberate stress points and are provided as extreme-boundary references only; they should not be read as component selection guidance.

## FAQ

### Why is only one of the four cases safe?

The acceptance threshold is 200 ppm/℃. The lower-bound case uses 100 ppm/℃ and stays inside it (threshold index 0). The other three use 2000 / 4250 / 5000 ppm/℃, all of which cross the threshold and trigger the critical branch at index 2.

### Is the 100 to 5000 ppm/℃ spread a real hardware difference?

No. It is the same lookup logic swept along a deliberately constructed load-intensity axis. 100 ppm/℃ represents a high-grade phase-stable assembly; 5000 ppm/℃ is a pushed-to-the-limit stress point used only as an extreme-boundary reference.

### Does cable length change the result?

In this sweep, length moves together with the phase temperature coefficient (164.008 m to 850.002 m). The primary output is driven by the phase temperature coefficient; length is recorded alongside so the run can be reproduced exactly.

### What if my measured cable is 2000 ppm/℃?

2000 ppm/℃ is 10× the limit and is flagged critical. Shorten the run, switch to a lower-coefficient phase-stable cable, or apply temperature compensation to phase consistency — raising test power will not fix it.

---

## 简体中文

**同一套 IEC 60339 / GB/T 11450 查表逻辑，只把工况强度从 100 ppm/℃ 推到 5000 ppm/℃，输出相位稳定度放大 50 倍，而判定阈值只有 200 ppm/℃。**

> **核心结论**：4 组真实参数跑出 100 ~ 5000 ppm/℃ 的相位稳定度跨度：只有下限边界（100 ppm/℃）落在 200 ppm/℃ 阈值之内，其余 3 组全部判为 critical，最大偏离基准 4900%。

## 一句话结论

同一套 IEC 60339 / GB/T 11450 同轴通信电缆查表逻辑，只把「工况强度」这一根轴从 100 ppm/℃ 推到 5000 ppm/℃，输出相位稳定度直接放大 **50 倍**——而判定阈值只有 200 ppm/℃。

## 四组参数是怎么跑的

固定项：频率 10 GHz、温变 25 ℃、损耗温度系数 0.0005 dB/(m·℃)、插入损耗 1.5 dB、参考相位 360°、相位稳定度限值 200 ppm/℃。唯一被扫描的是相位温度系数（100 / 2000 / 4250 / 5000 ppm/℃）与配套长度（164.008 / 430.006 / 745.003 / 850.002 m）。

| 组别 | 长度 (m) | 相位温度系数 (ppm/℃) | 输出相位稳定度 (ppm/℃) | 判定 | 相对基准偏离 |
| --- | --- | --- | --- | --- | --- |
| 下限边界 | 164.008 | 100 | 100 | safe | 0% |
| 常规基准 | 430.006 | 2000 | 2000 | critical | +1900% |
| 上限边界 | 745.003 | 4250 | 4250 | critical | +4150% |
| 越界压力测试 | 850.002 | 5000 | 5000 | critical | +4900% |

## 反差感在哪

第一，**阈值与实测值不在一个量级**。限值 200 ppm/℃，而三组实测值分别是它的 10 倍、21.25 倍、25 倍。也就是说，只要工况强度越过「常规基准」这一档，判定结果就不再是「接近临界」，而是「远离临界」。

第二，**安全区只有一格**。4 组里只有下限边界落在 safe，触发阈值索引为 0；其余 3 组全部触发索引 2 的 critical 分支。这不是渐变，是断崖。

第三，**偏离幅度是单调放大的**。以 100 ppm/℃ 为基准，2000 / 4250 / 5000 三档分别偏离 1900% / 4150% / 4900%，越往上越陡，说明该查表逻辑对相位温度系数高度敏感，几乎线性传导。

## 200 ppm/℃ 为什么是分水岭

在稳相低损耗测试电缆组件的工程语境里，相位稳定度描述的是「温度每变化 1 ℃，电长度相位漂移多少 ppm」。200 ppm/℃ 是常见测试级组件的验收线；一旦进入 2000 ppm/℃ 以上，相位漂移已经足以让矢量网络分析仪的相位一致性校准失效。因此本报告把 4250 与 5000 ppm/℃ 两组明确标注为**极端工况边界参考**——它们用于观察模型在越界区的行为，不代表常规可采购器件的标称水平。

## 怎么用这份数据

1. 先用 [同轴通信电缆相位稳定度查表](https://www.supercalculator.top/zh-cn/calc/e5-rf_passive-02-012--lt-3940) 输入你手上的真实长度与温度系数，拿到自己的判定档位；
2. 若结果落在 critical，优先缩短线缆长度或改用更低温度系数的稳相电缆，而不是提高测试功率；
3. 若你同时在做布线侧校核，可配合 [BV 2.5mm² 铜芯线穿管填充率](https://www.supercalculator.top/zh-cn/calc/lt-03-013--lt-1137) 完成电气通道的配套核算。

## 数据说明

本报告全部数值来自可复现的参数扫描，未做任何人工修饰。上限边界与越界压力测试两组属于人为推至极值的压力测试，仅作极端工况边界参考，不应直接用于器件选型结论。

## 常见问题

### 为什么 4 组参数里只有 1 组是 safe？

因为判定阈值是 200 ppm/℃，而下限边界组的相位温度系数正好取 100 ppm/℃，落在阈值之内（触发阈值索引 0）。其余三组取 2000 / 4250 / 5000 ppm/℃，全部越过阈值，触发索引 2 的 critical 分支。

### 100 到 5000 ppm/℃ 的 50 倍差距是真实器件差异吗？

不是。这是同一套查表逻辑在人为设定的工况强度轴上扫描出的结果。100 ppm/℃ 对应高等级稳相电缆，5000 ppm/℃ 属于人为推至极值的压力测试点，仅作极端工况边界参考。

### 长度变化对结果有影响吗？

本组扫描中长度与相位温度系数同步变化（164.008 m → 850.002 m），输出主指标由相位温度系数直接决定，长度作为配套工况参数一并记录，便于复现。

### 如果我的电缆实测是 2000 ppm/℃ 该怎么办？

2000 ppm/℃ 已是限值的 10 倍，判定为 critical。建议缩短线缆长度、改用更低温度系数的稳相电缆，或对相位一致性做温度补偿校准，而不是单纯提高测试功率。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm](https://www.supercalculator.top/insights/coax-cable-phase-stability-extreme-100-to-5000-ppm)
