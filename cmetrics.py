import json,sys,glob,os
run=sys.argv[1]; out={}
for d in sorted(glob.glob(f'/data/work/ple/runs/{run}/attempt1/jobs/dev/*__*')):
    t=d.split('/')[-1].split('__')[0]; v=d+'/verifier/'; m=None; kind=None
    if os.path.exists(v+'paper_score.json'):
        m=json.load(open(v+'metrics.json')) if os.path.exists(v+'metrics.json') else {}; kind='constraint'
        m['_reward']=json.load(open(v+'paper_score.json')).get('reward')
    elif os.path.exists(v+'grade.json'):
        g=json.load(open(v+'grade.json'))
        if 'scoring' in g: m=g.get('metrics') or {}; m['_reward']=g.get('reward'); kind='constraint'
        else: m={'_reward':g.get('reward'),'score':g.get('score')}; kind='rubric'
    elif os.path.exists(v+'metrics.json'):
        m=json.load(open(v+'metrics.json')); kind='programmatic'
        try: m['_reward']=json.load(open(v+'reward.json')).get('reward')
        except Exception: pass
    if m is None: continue
    keep={k:m.get(k) for k in ('_reward','score','mean_p','hard_pass_rate','hard_rate','mean_objective_prime','mean_O','combined_score','exec_status','register_recall_hard','feasible_all_scenarios','frac_gated') if k in m}
    keep['kind']=kind
    out[t if not t.startswith('pre-application') else 'pre-application-capacity-response']=keep
print(json.dumps(out))
