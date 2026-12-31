# Auto-exported from items_workspaces/LT-1137.json -> implementation.python_code
# Calculator LT-1137 | slug lt-03-013--lt-1137 | https://www.supercalculator.top/calc/lt-03-013--lt-1137
# Standard ref: AUTH-LT-GB50217
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inputs = inputs if isinstance(inputs, dict) else {}
    units = units if isinstance(units, dict) else {}

    LEN_FACTORS = {'mm': 1.0, 'cm': 10.0, 'm': 1000.0, 'in': 25.4}

    def fmt(x):
        try:
            return '{:.4f}'.format(float(x))
        except (TypeError, ValueError):
            return '0.0000'

    def to_num(v, d):
        try:
            n = float(v)
        except (TypeError, ValueError):
            return d
        if n != n or n == float('inf') or n == float('-inf'):
            return d
        return n

    def to_mm(key, fallback):
        raw = to_num(inputs.get(key, fallback), fallback)
        uname = units.get(key, 'mm')
        if not isinstance(uname, str) or uname not in LEN_FACTORS:
            uname = 'mm'
        return raw, LEN_FACTORS[uname], uname

    raw_od, k_od, _u_od = to_mm('wire_od_mm', 4.0)
    raw_id, k_id, _u_id = to_mm('conduit_id_mm', 15.8)
    wire_od = raw_od * k_od
    conduit_id = raw_id * k_id

    raw_n = to_num(inputs.get('wire_count', 3), 3.0)
    wire_count = int(math.floor(raw_n + 0.5))
    if wire_count < 1:
        wire_count = 1
    if wire_count > 200:
        wire_count = 200

    limit_pct = to_num(inputs.get('fill_limit_pct', 40), 40.0)
    if not (10.0 <= limit_pct <= 100.0):
        limit_pct = 40.0

    if not (wire_od > 0):
        wire_od = 0.001
    if not (conduit_id > 0):
        conduit_id = 0.000001

    a_wire = math.pi * wire_od * wire_od / 4.0
    a_conduit = math.pi * conduit_id * conduit_id / 4.0
    a_total = a_wire * wire_count
    fill_ratio = a_total / a_conduit * 100.0
    id_od = conduit_id / wire_od

    max_count = int(math.floor((limit_pct / 100.0) * a_conduit / a_wire))
    if max_count < 0:
        max_count = 0

    remaining = a_conduit * (limit_pct / 100.0) - a_total
    margin = limit_pct - fill_ratio

    if fill_ratio > limit_pct or id_od < 1.3:
        status = 'critical'
        idx = 2
    elif fill_ratio > 0.8 * limit_pct or id_od < 1.5:
        status = 'warning'
        idx = 1
    else:
        status = 'safe'
        idx = 0

    steps = []
    steps.append({'step_no': 1, 'key': 'wire_od_mm', 'formula': 'd = d_raw × k_len',
                  'substituted': fmt(raw_od) + ' × ' + fmt(k_od) + ' = ' + fmt(wire_od) + ' mm',
                  'value': wire_od, 'unit': 'mm'})
    steps.append({'step_no': 2, 'key': 'conduit_id_mm', 'formula': 'D = D_raw × k_len',
                  'substituted': fmt(raw_id) + ' × ' + fmt(k_id) + ' = ' + fmt(conduit_id) + ' mm',
                  'value': conduit_id, 'unit': 'mm'})
    steps.append({'step_no': 3, 'key': 'wire_count', 'formula': 'n = round(n_raw)',
                  'substituted': 'round(' + fmt(raw_n) + ') = ' + str(wire_count),
                  'value': wire_count, 'unit': 'pcs'})
    steps.append({'step_no': 4, 'key': 'single_wire_area_mm2', 'formula': 'a = π·d²/4',
                  'substituted': 'π × ' + fmt(wire_od) + '² / 4 = ' + fmt(a_wire) + ' mm²',
                  'value': a_wire, 'unit': 'mm²'})
    steps.append({'step_no': 5, 'key': 'conduit_area_mm2', 'formula': 'A = π·D²/4',
                  'substituted': 'π × ' + fmt(conduit_id) + '² / 4 = ' + fmt(a_conduit) + ' mm²',
                  'value': a_conduit, 'unit': 'mm²'})
    steps.append({'step_no': 6, 'key': 'total_wire_area_mm2', 'formula': 'Σa = n·a',
                  'substituted': str(wire_count) + ' × ' + fmt(a_wire) + ' = ' + fmt(a_total) + ' mm²',
                  'value': a_total, 'unit': 'mm²'})
    steps.append({'step_no': 7, 'key': 'fill_ratio_pct', 'formula': 'κ = Σa / A × 100%',
                  'substituted': fmt(a_total) + ' / ' + fmt(a_conduit) + ' × 100 = ' + fmt(fill_ratio) + ' %',
                  'value': fill_ratio, 'unit': '%'})
    steps.append({'step_no': 8, 'key': 'id_od_ratio', 'formula': 'R = D / d',
                  'substituted': fmt(conduit_id) + ' / ' + fmt(wire_od) + ' = ' + fmt(id_od),
                  'value': id_od, 'unit': ''})
    steps.append({'step_no': 9, 'key': 'max_wire_count', 'formula': 'n_max = floor(κ_lim/100 × A / a)',
                  'substituted': 'floor(' + fmt(limit_pct / 100.0) + ' × ' + fmt(a_conduit) + ' / ' + fmt(a_wire) + ') = ' + str(max_count),
                  'value': max_count, 'unit': 'pcs'})
    steps.append({'step_no': 10, 'key': 'status', 'formula': 'κ ≤ κ_lim ∧ R ≥ 1.5 → safe',
                  'substituted': 'κ=' + fmt(fill_ratio) + '%, κ_lim=' + fmt(limit_pct) + '%, R=' + fmt(id_od),
                  'value': idx, 'unit': ''})

    return {
        'outputs': {
            'fill_ratio_pct': fill_ratio,
            'total_wire_area_mm2': a_total,
            'conduit_area_mm2': a_conduit,
            'single_wire_area_mm2': a_wire,
            'remaining_area_mm2': remaining,
            'max_wire_count': max_count,
            'id_od_ratio': id_od,
            'fill_margin_pct': margin
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'wire_od_mm': 4, 'conduit_id_mm': 15.8, 'wire_count': 3, 'fill_limit_pct': 40}, {'wire_od_mm': 'mm', 'conduit_id_mm': 'mm', 'wire_count': 'pcs', 'fill_limit_pct': '%'}), ensure_ascii=False, indent=2))
