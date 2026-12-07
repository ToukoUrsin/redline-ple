
import json,sys,glob,os,re
from datetime import datetime
run=sys.argv[1]
root=sys.argv[2] if len(sys.argv)>2 else 'runs'
out=[]
for d in sorted(glob.glob(f'{root}/{run}/attempt*/jobs/dev/*__*')):
    rp=os.path.join(d,'result.json')
    if not os.path.exists(rp): continue
    try: r=json.load(open(rp))
    except Exception: continue
    vr=(r.get('verifier_result') or {}).get('rewards') or {}
    if 'reward' not in vr: continue
    ar=r.get('agent_result') or {}
    def t(x):
        try: return datetime.fromisoformat(x.replace('Z','+00:00'))
        except Exception: return None
    s,f=t(r.get('started_at') or ''),t(r.get('finished_at') or '')
    stats=None
    lp=os.path.join(d,'agent','redline.txt')
    if os.path.exists(lp):
        for line in open(lp,errors='replace'):
            if line.startswith('harness: redline stats '):
                try: stats=json.loads(line[len('harness: redline stats '):])
                except Exception: pass
    md=ar.get('metadata') or {}
    out.append(dict(task=r['task_name'].split('/')[-1],reward=vr['reward'],inp=ar.get('n_input_tokens'),cache=ar.get('n_cache_tokens'),out=ar.get('n_output_tokens'),min=round((f-s).total_seconds()/60,1) if s and f else None,requests=md.get('serve_requests'),models=md.get('serve_models'),stats=stats,attempt=d.split('/attempt')[1].split('/')[0]))
print(json.dumps(out))
