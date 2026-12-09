import json, math
R = json.load(open('final_design_values.json'))
g = 32.2  # HGL workbook
q = 88.4/150
for lab, E in [('C=2.6 head', R['H']), ('Cmax head', R['H_Cmax'])]:
    Et = E + (2858.5-2853.0)
    # solve y + q^2/(2 g y^2) = Et, supercritical root
    lo, hi = 1e-6, ((q*q/g)**(1/3))
    for _ in range(200):
        m = (lo+hi)/2
        if m + q*q/(2*g*m*m) > Et: lo = m
        else: hi = m
    y = (lo+hi)/2; V = q/y
    print(lab, 'E_total', Et, 'y', y, 'V', V)
    R['toe_'+lab.split()[0].replace('=','').replace('.','p')] = [Et, y, V]
json.dump(R, open('final_design_values.json','w'), indent=1)
