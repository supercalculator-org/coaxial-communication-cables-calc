# Auto-exported from items_workspaces/LT-3940.json -> implementation.python_code
# Calculator LT-3940 | slug e5-rf_passive-02-012--lt-3940 | https://www.supercalculator.top/calc/e5-rf_passive-02-012--lt-3940
# Standard ref: EXT5-IEC60339
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    IN = inputs if isinstance(inputs, dict) else {}
    U = units if isinstance(units, dict) else {}
    CONV = {
        'length_m': {'m': 1.0, 'cm': 0.01, 'mm': 0.001, 'ft': 0.3048, '_d': 1.0},
        'frequency_ghz': {'GHz': 1.0, 'MHz': 0.001, 'kHz': 1e-06, '_d': 1.0},
        'temp_change_c': {'℃': 1.0, 'K': 1.0, '℉': 0.5555555555555556, '_d': 1.0},
        'loss_temp_coeff_db_m_c': {'dB/(m·℃)': 1.0, 'dB/(m·K)': 1.0, 'dB/(ft·℃)': 3.280839895013123, '_d': 1.0},
        'phase_temp_coeff_ppm_c': {'ppm/℃': 1.0, 'ppm/K': 1.0, '_d': 1.0},
        'insertion_loss_db': {'dB': 1.0, '_d': 1.0},
        'reference_phase_deg': {'°': 1.0, 'rad': 57.29577951308232, '_d': 1.0},
        'phase_stability_limit_ppm_c': {'ppm/℃': 1.0, 'ppm/K': 1.0, '_d': 1.0}
    }

    def read(key, fallback):
        raw = IN.get(key, fallback)
        if isinstance(raw, bool) or not isinstance(raw, (int, float)) or not math.isfinite(raw):
            raw = fallback
        tbl = CONV.get(key, {})
        un = U.get(key)
        if isinstance(un, str) and isinstance(tbl.get(un), (int, float)):
            f = tbl[un]
        else:
            f = tbl.get('_d', 1.0)
        return float(raw) * float(f)

    def rnd(x, n):
        return float(format(x, '.' + str(n) + 'f'))

    L = max(read('length_m', 1.0), 1e-09)
    fGHz = max(read('frequency_ghz', 10.0), 1e-09)
    dT = abs(read('temp_change_c', 25.0))
    alpha = max(read('loss_temp_coeff_db_m_c', 0.0005), 0.0)
    beta = max(read('phase_temp_coeff_ppm_c', 150.0), 0.0)
    IL0 = max(read('insertion_loss_db', 1.5), 0.0)
    phi0 = max(read('reference_phase_deg', 360.0), 1e-09)
    limit = max(read('phase_stability_limit_ppm_c', 200.0), 1e-09)

    lossCoeff = alpha * L
    lossDrift = lossCoeff * dT
    ILFinal = IL0 + lossDrift
    phaseDrift = beta * 1e-06 * phi0 * dT
    phaseFinal = phi0 + phaseDrift
    delayDriftPs = (1000.0 / 360.0) * phaseDrift / fGHz
    elecLenPpm = beta * dT
    ratio = beta / limit

    status = 'safe'
    idx = 0
    if ratio > 1.0:
        status = 'critical'
        idx = 2
    elif ratio > 0.8:
        status = 'warning'
        idx = 1

    steps = [
        {'step_no': 1, 'key': 'length_m', 'formula': 'L[m]=L*k_L ; f[GHz]=f*k_f ; dT[K]=|dT|*k_T', 'substituted': 'L=' + str(rnd(L, 6)) + ' m, f=' + str(rnd(fGHz, 6)) + ' GHz, dT=' + str(rnd(dT, 4)) + ' K', 'value': rnd(L, 6), 'unit': 'm'},
        {'step_no': 2, 'key': 'loss_temp_coefficient_db_c', 'formula': 'alpha_c = alpha * L', 'substituted': 'alpha_c = ' + str(rnd(alpha, 8)) + ' x ' + str(rnd(L, 6)) + ' = ' + str(rnd(lossCoeff, 8)) + ' dB/℃', 'value': rnd(lossCoeff, 8), 'unit': 'dB/℃'},
        {'step_no': 3, 'key': 'insertion_loss_drift_db', 'formula': 'dIL = alpha_c * dT', 'substituted': 'dIL = ' + str(rnd(lossCoeff, 8)) + ' x ' + str(rnd(dT, 4)) + ' = ' + str(rnd(lossDrift, 6)) + ' dB', 'value': rnd(lossDrift, 6), 'unit': 'dB'},
        {'step_no': 4, 'key': 'final_insertion_loss_db', 'formula': 'IL_final = IL0 + dIL', 'substituted': 'IL_final = ' + str(rnd(IL0, 4)) + ' + ' + str(rnd(lossDrift, 6)) + ' = ' + str(rnd(ILFinal, 6)) + ' dB', 'value': rnd(ILFinal, 6), 'unit': 'dB'},
        {'step_no': 5, 'key': 'phase_drift_deg', 'formula': 'dPhi = beta * 1e-6 * phi0 * dT', 'substituted': 'dPhi = ' + str(rnd(beta, 4)) + ' x 1e-6 x ' + str(rnd(phi0, 4)) + ' x ' + str(rnd(dT, 4)) + ' = ' + str(rnd(phaseDrift, 6)) + ' deg', 'value': rnd(phaseDrift, 6), 'unit': '°'},
        {'step_no': 6, 'key': 'delay_drift_ps', 'formula': 'dTau_ps = (1000/360) * dPhi / f_GHz', 'substituted': 'dTau_ps = (1000/360) x ' + str(rnd(phaseDrift, 6)) + ' / ' + str(rnd(fGHz, 6)) + ' = ' + str(rnd(delayDriftPs, 6)) + ' ps', 'value': rnd(delayDriftPs, 6), 'unit': 'ps'},
        {'step_no': 7, 'key': 'stability_ratio', 'formula': 'R = beta / beta_limit', 'substituted': 'R = ' + str(rnd(beta, 4)) + ' / ' + str(rnd(limit, 4)) + ' = ' + str(rnd(ratio, 4)), 'value': rnd(ratio, 4), 'unit': ''}
    ]

    outputs = {
        'loss_temp_coefficient_db_c': rnd(lossCoeff, 6),
        'insertion_loss_drift_db': rnd(lossDrift, 6),
        'final_insertion_loss_db': rnd(ILFinal, 6),
        'phase_drift_deg': rnd(phaseDrift, 6),
        'final_phase_deg': rnd(phaseFinal, 6),
        'delay_drift_ps': rnd(delayDriftPs, 6),
        'electrical_length_change_ppm': rnd(elecLenPpm, 4),
        'phase_stability_ppm_c': rnd(beta, 4),
        'stability_ratio': rnd(ratio, 4)
    }

    return {'outputs': outputs, 'steps': steps, 'status': status, 'triggered_threshold_index': idx}


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'length_m': 1, 'frequency_ghz': 10, 'temp_change_c': 25, 'loss_temp_coeff_db_m_c': 0.0005, 'phase_temp_coeff_ppm_c': 150, 'insertion_loss_db': 1.5, 'reference_phase_deg': 360, 'phase_stability_limit_ppm_c': 200}, {'length_m': 'm', 'frequency_ghz': 'GHz', 'temp_change_c': '℃', 'loss_temp_coeff_db_m_c': 'dB/(m·℃)', 'phase_temp_coeff_ppm_c': 'ppm/℃', 'insertion_loss_db': 'dB', 'reference_phase_deg': '°', 'phase_stability_limit_ppm_c': 'ppm/℃'}), ensure_ascii=False, indent=2))
