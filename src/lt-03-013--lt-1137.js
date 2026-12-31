/* eslint-disable */
// Auto-exported from items_workspaces/LT-1137.json -> implementation.js_code
// Calculator LT-1137 | slug lt-03-013--lt-1137 | https://www.supercalculator.top/calc/lt-03-013--lt-1137
// Standard ref: AUTH-LT-GB50217
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const IN = (inputs && typeof inputs === 'object') ? inputs : {};
  const UN = (units && typeof units === 'object') ? units : {};
  const LEN_FACTORS = { mm: 1.0, cm: 10.0, m: 1000.0, in: 25.4 };
  const fmt = (x) => (Number.isFinite(x) ? x.toFixed(4) : '0.0000');
  const toNum = (v, d) => {
    const n = (typeof v === 'number') ? v : parseFloat(v);
    return Number.isFinite(n) ? n : d;
  };
  const toMM = (key, fallback) => {
    const raw = toNum(IN[key], fallback);
    const uname = (typeof UN[key] === 'string' && Object.prototype.hasOwnProperty.call(LEN_FACTORS, UN[key])) ? UN[key] : 'mm';
    return { raw: raw, factor: LEN_FACTORS[uname], unit: uname };
  };

  const od = toMM('wire_od_mm', 4.0);
  const idm = toMM('conduit_id_mm', 15.8);
  let wireOD = od.raw * od.factor;
  let conduitID = idm.raw * idm.factor;

  const rawN = toNum(IN.wire_count, 3);
  let wireCount = Math.floor(rawN + 0.5);
  if (!Number.isFinite(wireCount)) wireCount = 3;
  if (wireCount < 1) wireCount = 1;
  if (wireCount > 200) wireCount = 200;

  let limitPct = toNum(IN.fill_limit_pct, 40);
  if (!(limitPct >= 10 && limitPct <= 100)) limitPct = 40;

  if (!(wireOD > 0)) wireOD = 0.001;
  if (!(conduitID > 0)) conduitID = 0.000001;

  const aWire = Math.PI * wireOD * wireOD / 4;
  const aConduit = Math.PI * conduitID * conduitID / 4;
  const aTotal = aWire * wireCount;
  const fillRatio = aTotal / aConduit * 100;
  const idOd = conduitID / wireOD;
  let maxCount = Math.floor((limitPct / 100) * aConduit / aWire);
  if (!Number.isFinite(maxCount) || maxCount < 0) maxCount = 0;
  const remaining = aConduit * (limitPct / 100) - aTotal;
  const margin = limitPct - fillRatio;

  let status = 'safe';
  let idx = 0;
  if (fillRatio > limitPct || idOd < 1.3) {
    status = 'critical'; idx = 2;
  } else if (fillRatio > 0.8 * limitPct || idOd < 1.5) {
    status = 'warning'; idx = 1;
  }

  const steps = [];
  steps.push({ step_no: 1, key: 'wire_od_mm', formula: 'd = d_raw × k_len', substituted: fmt(od.raw) + ' × ' + fmt(od.factor) + ' = ' + fmt(wireOD) + ' mm', value: wireOD, unit: 'mm' });
  steps.push({ step_no: 2, key: 'conduit_id_mm', formula: 'D = D_raw × k_len', substituted: fmt(idm.raw) + ' × ' + fmt(idm.factor) + ' = ' + fmt(conduitID) + ' mm', value: conduitID, unit: 'mm' });
  steps.push({ step_no: 3, key: 'wire_count', formula: 'n = round(n_raw)', substituted: 'round(' + fmt(rawN) + ') = ' + String(wireCount), value: wireCount, unit: 'pcs' });
  steps.push({ step_no: 4, key: 'single_wire_area_mm2', formula: 'a = π·d²/4', substituted: 'π × ' + fmt(wireOD) + '² / 4 = ' + fmt(aWire) + ' mm²', value: aWire, unit: 'mm²' });
  steps.push({ step_no: 5, key: 'conduit_area_mm2', formula: 'A = π·D²/4', substituted: 'π × ' + fmt(conduitID) + '² / 4 = ' + fmt(aConduit) + ' mm²', value: aConduit, unit: 'mm²' });
  steps.push({ step_no: 6, key: 'total_wire_area_mm2', formula: 'Σa = n·a', substituted: String(wireCount) + ' × ' + fmt(aWire) + ' = ' + fmt(aTotal) + ' mm²', value: aTotal, unit: 'mm²' });
  steps.push({ step_no: 7, key: 'fill_ratio_pct', formula: 'κ = Σa / A × 100%', substituted: fmt(aTotal) + ' / ' + fmt(aConduit) + ' × 100 = ' + fmt(fillRatio) + ' %', value: fillRatio, unit: '%' });
  steps.push({ step_no: 8, key: 'id_od_ratio', formula: 'R = D / d', substituted: fmt(conduitID) + ' / ' + fmt(wireOD) + ' = ' + fmt(idOd), value: idOd, unit: '' });
  steps.push({ step_no: 9, key: 'max_wire_count', formula: 'n_max = floor(κ_lim/100 × A / a)', substituted: 'floor(' + fmt(limitPct / 100) + ' × ' + fmt(aConduit) + ' / ' + fmt(aWire) + ') = ' + String(maxCount), value: maxCount, unit: 'pcs' });
  steps.push({ step_no: 10, key: 'status', formula: 'κ ≤ κ_lim ∧ R ≥ 1.5 → safe', substituted: 'κ=' + fmt(fillRatio) + '%, κ_lim=' + fmt(limitPct) + '%, R=' + fmt(idOd), value: idx, unit: '' });

  return {
    outputs: {
      fill_ratio_pct: fillRatio,
      total_wire_area_mm2: aTotal,
      conduit_area_mm2: aConduit,
      single_wire_area_mm2: aWire,
      remaining_area_mm2: remaining,
      max_wire_count: maxCount,
      id_od_ratio: idOd,
      fill_margin_pct: margin
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}


module.exports = { calculate };
