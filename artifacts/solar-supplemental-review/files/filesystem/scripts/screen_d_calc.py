"""SRP-3 Rev 3 §4 Screen D recomputation for Feeder ALN-214 (Bramwick Commons Solar).
Source: Studies/ALN-214_AMI_Interval_Load_Export.xlsx, sheet 'AMI Interval Load', rows 5-35044.
"""
import json, datetime as dt
import openpyxl

SRC = '/filesystem/Studies/ALN-214_AMI_Interval_Load_Export.xlsx'
wb = openpyxl.load_workbook(SRC)
ws = wb['AMI Interval Load']
hdr = ws['A2'].value
rows = [(r[0], r[1]) for r in ws.iter_rows(min_row=5, values_only=True)]
ts = [r[0] for r in rows]; kw = [r[1] for r in rows]

res = {'header': hdr, 'n_rows': len(rows), 'first': str(ts[0]), 'last': str(ts[-1])}
res['non_numeric'] = sum(1 for v in kw if not isinstance(v, (int, float)))
res['duplicates'] = len(ts) - len(set(ts))
res['gaps'] = sum(1 for i in range(len(ts) - 1) if ts[i + 1] - ts[i] != dt.timedelta(minutes=15))
res['expected_intervals'] = int((dt.datetime(2025, 7, 1) - dt.datetime(2024, 7, 1)).total_seconds() / 900)

# absolute minimum (the v1 basis - prohibited by SRP-3 §4)
i0 = min(range(len(kw)), key=lambda i: kw[i])
res['abs_min'] = (str(ts[i0]), kw[i0])

# daytime window: interval start 10:00 <= t < 16:00
day = [(t, v) for t, v in rows if 10 <= t.hour < 16]
res['day_n'] = len(day)
res['day_days'] = len({t.date() for t, _ in day})
dmin = min(day, key=lambda a: a[1])
res['day_min'] = (str(dmin[0]), dmin[1])
res['day_lowest10'] = [(str(t), v) for t, v in sorted(day, key=lambda a: a[1])[:10]]

# isolated single-interval dips (drop > 800 kW below mean of neighbours)
dips = []
for i in range(1, len(kw) - 1):
    d = (kw[i - 1] + kw[i + 1]) / 2 - kw[i]
    if d > 800:
        dips.append((str(ts[i]), kw[i - 1], kw[i], kw[i + 1], d))
res['dips'] = dips

# sensitivity 1: exclude the 02/12/2025 11:30 dip
ex = [a for a in day if a[0] != dt.datetime(2025, 2, 12, 11, 30)]
m = min(ex, key=lambda a: a[1]); res['day_min_excl_dip'] = (str(m[0]), m[1])

# sensitivity 2: timestamps treated as standard time, shifted +/-1 h during DST
def isdst(t):
    return (dt.datetime(2024, 3, 10, 2) <= t < dt.datetime(2024, 11, 3, 2)) or \
           (dt.datetime(2025, 3, 9, 2) <= t < dt.datetime(2025, 11, 2, 2))
for s in (1, -1):
    dl = [(t, v) for t, v in rows if 10 <= (t + dt.timedelta(hours=s if isdst(t) else 0)).hour < 16]
    m = min(dl, key=lambda a: a[1]); res[f'dst_shift_{s}'] = (len(dl), str(m[0]), m[1])
# DST evidence: spring-forward hour present / fall-back hour duplicated?
res['spring_0200_present'] = dt.datetime(2025, 3, 9, 2, 30) in set(ts)

# monthly daytime minima
mon = {}
for t, v in day:
    k = (t.year, t.month)
    if k not in mon or v < mon[k][1]:
        mon[k] = (str(t), v)
res['monthly_day_min'] = {f'{k[0]}-{k[1]:02d}': mon[k] for k in sorted(mon)}
res['monthly_counts'] = {}
for t in ts:
    k = f'{t.year}-{t.month:02d}'; res['monthly_counts'][k] = res['monthly_counts'].get(k, 0) + 1
res['monthly_day_counts'] = {}
for t, _ in day:
    k = f'{t.year}-{t.month:02d}'; res['monthly_day_counts'][k] = res['monthly_day_counts'].get(k, 0) + 1

REQ = 1800
res['requested_kw'] = REQ
res['margin_kw'] = dmin[1] - REQ
res['pass'] = REQ <= dmin[1]
json.dump(res, open('/filesystem/scripts/screen_d_results.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('monthly_counts',)}, indent=1))
