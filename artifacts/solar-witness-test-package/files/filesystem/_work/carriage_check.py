"""Carriage check: installed inverter model per array vs. current CEL-2025-Q2 body (and superseded CEL-2024-Q4 for information only).
Installed models and counts transcribed from the municipal commissioning checklists (PDF, Commissioning/Municipal)."""
import openpyxl, json

CUR = '/filesystem/Standards/CEL-2025-Q2_Certified_Equipment_List.xlsx'
OLD = '/filesystem/Standards/Superseded/CEL-2024-Q4_Certified_Equipment_List.xlsx'

def inverter_rows(path):
    ws = openpyxl.load_workbook(path, data_only=True)['Inverters']
    out = {}
    for i, r in enumerate(ws.iter_rows(values_only=True), 1):
        if i == 1 or not r[1]:
            continue
        out[(str(r[0]).strip(), str(r[1]).strip())] = dict(row=i, kw=r[2], basis=r[3], eff=r[4], notes=r[5])
    return out

cur, old = inverter_rows(CUR), inverter_rows(OLD)

def lookup(table, make, model):
    for (mk, md), v in table.items():
        if md == model and (mk == make or mk.startswith(make) or make.startswith(mk.split()[0])):
            return v
    return None

arrays = [
    # name, checklist, make, model, units, nameplate kW, in scope?
    ('Cravenwood High School Array', 'Checklist_Cravenwood_High.pdf', 'Solmery Power', 'SM-215K-3P', None, 860, True),
    ('Darnwick Elementary School Array', 'Checklist_Darnwick_Elementary.pdf', 'Arvexa', 'PV-750', None, 640, True),
    ('Holcott Public Library Array', 'Checklist_Holcott_Library.pdf', 'Selvix', 'SV-720', None, 510, True),
    ('Lockmere Middle School Array', 'Checklist_Lockmere_Middle.pdf', 'Torvane Electric', 'TE-180K', 4, 720, True),
    ('Marden Falls WRF Array', 'Checklist_Marden_Falls_WRF.pdf', 'Solmery Power', 'SM-245K-3P', 4, 980, True),
    ('Tresbay Community Center Array', 'Checklist_Tresbay_Community_Center.pdf', 'Vexlar Energy', 'VX-140C', 4, 560, False),
]
res = []
for name, ck, make, model, n, kw, scope in arrays:
    c = lookup(cur, make, model); o = lookup(old, make, model)
    chk = None
    if c and n:
        chk = n * c['kw']
    res.append(dict(name=name, checklist=ck, make=make, model=model, units=n, nameplate=kw, in_scope=scope,
                    cur=c, old=o, carried=bool(c), unit_sum=chk))
for r in res:
    print(f"{r['name']:34s} {r['make']} {r['model']:11s} carried_on_Q2={r['carried']!s:5s} "
          f"Q2row={r['cur']['row'] if r['cur'] else '-'} Q4row={r['old']['row'] if r['old'] else '-'} "
          f"units*kW={r['unit_sum']} nameplate={r['nameplate']}")
json.dump(res, open('/filesystem/_work/carriage.json', 'w'), indent=1, default=str)
