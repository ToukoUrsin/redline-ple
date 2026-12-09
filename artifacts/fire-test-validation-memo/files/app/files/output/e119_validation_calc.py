"""CFDME-2025-041 - E119 companion-run validation arithmetic (Validation Procedure rev2 s3-s5).
Inputs: Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv (run as it stands)
        RedButte RBFMT-25-0918 s3.4, s5.1-5.3 (ambient 21.0 degC, D = 118 min, avg at 163 min, mean rise ~96 degC at 118 min)
"""
import csv, math, json
P='/app/files/Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv'
rows=[r for r in csv.reader(open(P)) if r and not r[0].startswith('#')]
hdr=rows[0]; data=[[float(x) for x in r] for r in rows[1:]]
col={h:i for i,h in enumerate(hdr)}
t=[r[col['time_min']] for r in data]
T0=data[0][col['T_unexposed_avg_C']]            # 21.0 degC at t = 0 -> columns are absolute temperatures
AMB=21.0                                         # RBFMT-25-0918 s3.4 initial ambient
SP_RISE, AVG_RISE = 181.0, 139.0                 # RBFMT-25-0918 s1 rise criteria
def cross(name, limit):
    y=[r[col[name]] for r in data]
    for i in range(1,len(y)):
        if y[i-1] < limit <= y[i]:
            return t[i-1] + (limit-y[i-1])/(y[i]-y[i-1])*(t[i]-t[i-1]), (t[i-1],y[i-1]),(t[i],y[i])
def interp(name, tt):
    y=[r[col[name]] for r in data]
    for i in range(1,len(t)):
        if t[i-1]<=tt<=t[i]: return y[i-1]+(tt-t[i-1])/(t[i]-t[i-1])*(y[i]-y[i-1])
res={}
res['T_initial_C']=T0
sp=cross('T_unexposed_max_C', AMB+SP_RISE); av=cross('T_unexposed_avg_C', AMB+AVG_RISE)
res['single_point_cross_min']=sp[0]; res['sp_bracket']=sp[1:]
res['average_cross_min']=av[0]; res['avg_bracket']=av[1:]
# mis-reading trap: rises treated as absolute
res['WRONG_sp_if_absolute_min']=cross('T_unexposed_max_C', SP_RISE)[0]
res['WRONG_avg_if_absolute_min']=cross('T_unexposed_avg_C', AVG_RISE)[0]
S=round(sp[0]); D=118.0
res['S_min']=S; res['D_min']=D
res['E_min']=S-D; res['E_unrounded_min']=sp[0]-D
res['criterion_min']=0.10*D
res['u_val_min']=math.sqrt(4**2+6**2+5**2)
res['S_max_clearing_min']=D+0.10*D
res['miss_min']=abs(S-D)-0.10*D
# separations and gaps
res['sep_test_min']=163-118; res['sep_run_min']=av[0]-sp[0]
mean_at_gov=interp('T_unexposed_avg_C', sp[0])-AMB
res['run_mean_rise_at_gov_C']=mean_at_gov
res['run_gap_at_gov_C']=SP_RISE-mean_at_gov
res['test_gap_at_gov_C']=181-96
res['shift_sp_min']=sp[0]-118; res['shift_avg_min']=av[0]-163
res['run_at_118_max_rise_C']=interp('T_unexposed_max_C',118)-AMB
res['run_at_118_mean_rise_C']=interp('T_unexposed_avg_C',118)-AMB
# Client-amended figure (not admissible as D; shown only to state its effect)
res['hyp_D129_band_min']=12.9; res['hyp_D129_E_min']=S-129
print(json.dumps(res,indent=1,default=str))
