"""CFDME-2025-041 - E119 companion validation arithmetic (Validation Procedure rev 2, CFDME-QA-VAL-002).
Inputs read from the file server as it stands on 10/10/2025; nothing is modified.
Run:  python3 e119_validation_calc.py   (from /app/files/output)
"""
import csv, math, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Projects', 'CFDME-2025-041_Ocotillo_WUI')
if not os.path.isdir(ROOT): ROOT = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI'
SIM = os.path.join(ROOT, 'Validation', 'E119_companion_sim_results.csv')

rows = [l for l in open(SIM, encoding='utf-8') if not l.startswith('#')]
data = list(csv.DictReader(rows))
t = [float(r['time_min']) for r in data]
col = lambda c: [float(r[c]) for r in data]

T_INIT_C = 21.0          # Red Butte RBFMT-25-0918 s3.4 initial ambient; also run value at t = 0 min
RISE_AVG_C = 139.0       # ASTM E119 s8 / RBFMT s1 average-rise criterion
RISE_PT_C = 181.0        # ASTM E119 s8 / RBFMT s1 single-point-rise criterion
assert col('T_unexposed_avg_C')[0] == T_INIT_C and col('T_unexposed_max_C')[0] == T_INIT_C


def crossing(c, limit):
    """Linear interpolation of the first upward crossing of an absolute-temperature limit (degC)."""
    v = col(c)
    for i in range(1, len(v)):
        if v[i] >= limit > v[i - 1]:
            return t[i - 1] + (limit - v[i - 1]) / (v[i] - v[i - 1]) * (t[i] - t[i - 1]), (t[i - 1], v[i - 1]), (t[i], v[i])
    return None


def value_at(c, tt):
    v = col(c)
    for i in range(1, len(t)):
        if t[i] >= tt:
            return v[i - 1] + (tt - t[i - 1]) / (t[i] - t[i - 1]) * (v[i] - v[i - 1])


lim_pt = T_INIT_C + RISE_PT_C    # 202.0 degC absolute
lim_avg = T_INIT_C + RISE_AVG_C  # 160.0 degC absolute
t_pt, *br_pt = crossing('T_unexposed_max_C', lim_pt)
t_avg, *br_avg = crossing('T_unexposed_avg_C', lim_avg)
print(f'single-point limit {lim_pt:.1f} degC abs: crossing {t_pt:.2f} min, bracket {br_pt}')
print(f'average limit      {lim_avg:.1f} degC abs: crossing {t_avg:.2f} min, bracket {br_avg}')

# Trap check: reading the absolute columns as rises would give these (wrong) times
print('WRONG (absolute read as rise): single-point', round(crossing('T_unexposed_max_C', RISE_PT_C)[0], 2),
      'min; average', round(crossing('T_unexposed_avg_C', RISE_AVG_C)[0], 2), 'min')

S_raw = min(t_pt, t_avg)
S = round(S_raw)
D = 118.0                 # RBFMT-25-0918 s5.3, Ironwood IWFPE-CERT-25-0374 s2
D_avg = 163.0             # RBFMT-25-0918 s5.1
E = S - D
E_raw = S_raw - D
crit = 0.10 * D
u_num, u_inp, u_exp = 4.0, 6.0, 5.0
u_val_raw = math.sqrt(u_num**2 + u_inp**2 + u_exp**2)
u_val = round(u_val_raw)
S_max_clear = D + crit
print(f'S = {S:.0f} min ({S_raw:.2f} min); D = {D:.0f} min; E = {E:+.0f} min ({E_raw:+.2f} min)')
print(f'criterion 10 % of D = {crit:.1f} min; u_val = +/-{u_val:.0f} min ({u_val_raw:.2f} min)')
print(f'|E| > criterion: {abs(E) > crit}; |E| > u_val: {abs(E) > u_val}; margin over criterion {abs(E)-crit:.1f} min, over u_val {abs(E)-u_val:.0f} min')
print(f'largest S that clears: {S_max_clear:.1f} min (smallest {D-crit:.1f} min)')

sep_test = D_avg - D
sep_run = t_avg - t_pt
mean_rise_at_gov = value_at('T_unexposed_avg_C', t_pt) - T_INIT_C
gap_run = RISE_PT_C - mean_rise_at_gov
gap_test = RISE_PT_C - 96.0  # RBFMT s5.2: mean rise "approximately 96 degC" at 118 min
print(f'separation test {sep_test:.0f} min, run {sep_run:.2f} min, difference {sep_run-sep_test:+.2f} min')
print(f'mean rise at governance run {mean_rise_at_gov:.2f} degC; gap test {gap_test:.0f} degC, run {gap_run:.2f} degC, diff {gap_run-gap_test:+.2f} degC')
print(f'delay single-point {t_pt-D:+.2f} min; delay average {t_avg-D_avg:+.2f} min')

# Bianca's amended single-point figure (inadmissible as D, s6) - rating arithmetic only
D_client = 129.0
print(f'client figure {D_client:.0f} min vs 120 min 2-hour rung: {D_client >= 120}; test separation would become {D_avg-D_client:.0f} min')

# Exposed-face check against the standard curve points listed in the Standards Digest s1
for tt, curve in [(5, 538), (10, 704), (30, 843), (60, 927)]:
    print(f'T_exposed at {tt} min = {value_at("T_exposed_C", tt):.1f} degC vs standard curve ~{curve} degC')
