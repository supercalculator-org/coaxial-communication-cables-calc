/* eslint-disable */
// Auto-exported from items_workspaces/LT-3940.json -> implementation.js_code
// Calculator LT-3940 | slug e5-rf_passive-02-012--lt-3940 | https://www.supercalculator.top/calc/e5-rf_passive-02-012--lt-3940
// Standard ref: EXT5-IEC60339
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const IN = inputs || {};
  const U = units || {};
  const CONV = {
    length_m: { m: 1.0, cm: 0.01, mm: 0.001, ft: 0.3048, _d: 1.0 },
    frequency_ghz: { GHz: 1.0, MHz: 0.001, kHz: 1e-6, _d: 1.0 },
    temp_change_c: { '℃': 1.0, 'K': 1.0, '℉': 0.5555555555555556, _d: 1.0 },
    loss_temp_coeff_db_m_c: { 'dB/(m·℃)': 1.0, 'dB/(m·K)': 1.0, 'dB/(ft·℃)': 3.280839895013123, _d: 1.0 },
    phase_temp_coeff_ppm_c: { 'ppm/℃': 1.0, 'ppm/K': 1.0, _d: 1.0 },
    insertion_loss_db: { dB: 1.0, _d: 1.0 },
    reference_phase_deg: { '°': 1.0, rad: 57.29577951308232, _d: 1.0 },
    phase_stability_limit_ppm_c: { 'ppm/℃': 1.0, 'ppm/K': 1.0, _d: 1.0 }
  };
  function read(key, fallback) {
    const raw = IN[key];
    const v = (typeof raw === 'number' && isFinite(raw)) ? raw : fallback;
    const tbl = CONV[key] || {};
    const un = U[key];
    let f = 1.0;
    if (typeof un === 'string' && typeof tbl[un] === 'number') { f = tbl[un]; }
    else if (typeof tbl._d === 'number') { f = tbl._d; }
    return v * f;
  }
  const r = (x, n) => Number(x.toFixed(n));
  const L = Math.max(read('length_m', 1.0), 1e-9);
  const fGHz = Math.max(read('frequency_ghz', 10.0), 1e-9);
  const dT = Math.abs(read('temp_change_c', 25.0));
  const alpha = Math.max(read('loss_temp_coeff_db_m_c', 0.0005), 0);
  const beta = Math.max(read('phase_temp_coeff_ppm_c', 150.0), 0);
  const IL0 = Math.max(read('insertion_loss_db', 1.5), 0);
  const phi0 = Math.max(read('reference_phase_deg', 360.0), 1e-9);
  const limit = Math.max(read('phase_stability_limit_ppm_c', 200.0), 1e-9);
  const lossCoeff = alpha * L;
  const lossDrift = lossCoeff * dT;
  const ILFinal = IL0 + lossDrift;
  const phaseDrift = beta * 1e-6 * phi0 * dT;
  const phaseFinal = phi0 + phaseDrift;
  const delayDriftPs = (1000.0 / 360.0) * phaseDrift / fGHz;
  const elecLenPpm = beta * dT;
  const ratio = beta / limit;
  let status = 'safe';
  let idx = 0;
  if (ratio > 1.0) { status = 'critical'; idx = 2; }
  else if (ratio > 0.8) { status = 'warning'; idx = 1; }
  const steps = [
    { step_no: 1, key: 'length_m', formula: 'L[m]=L*k_L ; f[GHz]=f*k_f ; dT[K]=|dT|*k_T', substituted: 'L=' + r(L, 6) + ' m, f=' + r(fGHz, 6) + ' GHz, dT=' + r(dT, 4) + ' K', value: r(L, 6), unit: 'm' },
    { step_no: 2, key: 'loss_temp_coefficient_db_c', formula: 'alpha_c = alpha * L', substituted: 'alpha_c = ' + r(alpha, 8) + ' x ' + r(L, 6) + ' = ' + r(lossCoeff, 8) + ' dB/℃', value: r(lossCoeff, 8), unit: 'dB/℃' },
    { step_no: 3, key: 'insertion_loss_drift_db', formula: 'dIL = alpha_c * dT', substituted: 'dIL = ' + r(lossCoeff, 8) + ' x ' + r(dT, 4) + ' = ' + r(lossDrift, 6) + ' dB', value: r(lossDrift, 6), unit: 'dB' },
    { step_no: 4, key: 'final_insertion_loss_db', formula: 'IL_final = IL0 + dIL', substituted: 'IL_final = ' + r(IL0, 4) + ' + ' + r(lossDrift, 6) + ' = ' + r(ILFinal, 6) + ' dB', value: r(ILFinal, 6), unit: 'dB' },
    { step_no: 5, key: 'phase_drift_deg', formula: 'dPhi = beta * 1e-6 * phi0 * dT', substituted: 'dPhi = ' + r(beta, 4) + ' x 1e-6 x ' + r(phi0, 4) + ' x ' + r(dT, 4) + ' = ' + r(phaseDrift, 6) + ' deg', value: r(phaseDrift, 6), unit: '°' },
    { step_no: 6, key: 'delay_drift_ps', formula: 'dTau_ps = (1000/360) * dPhi / f_GHz', substituted: 'dTau_ps = (1000/360) x ' + r(phaseDrift, 6) + ' / ' + r(fGHz, 6) + ' = ' + r(delayDriftPs, 6) + ' ps', value: r(delayDriftPs, 6), unit: 'ps' },
    { step_no: 7, key: 'stability_ratio', formula: 'R = beta / beta_limit', substituted: 'R = ' + r(beta, 4) + ' / ' + r(limit, 4) + ' = ' + r(ratio, 4), value: r(ratio, 4), unit: '' }
  ];
  const outputs = {
    loss_temp_coefficient_db_c: r(lossCoeff, 6),
    insertion_loss_drift_db: r(lossDrift, 6),
    final_insertion_loss_db: r(ILFinal, 6),
    phase_drift_deg: r(phaseDrift, 6),
    final_phase_deg: r(phaseFinal, 6),
    delay_drift_ps: r(delayDriftPs, 6),
    electrical_length_change_ppm: r(elecLenPpm, 4),
    phase_stability_ppm_c: r(beta, 4),
    stability_ratio: r(ratio, 4)
  };
  return { outputs: outputs, steps: steps, status: status, triggered_threshold_index: idx };
}

module.exports = { calculate };
