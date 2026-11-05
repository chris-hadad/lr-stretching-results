"""Selected methods replay, serial and create-exclusive. --list executes no science."""
from __future__ import annotations
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse,hashlib,json,os,signal,subprocess,sys,time
from pathlib import Path


def steps(base,out,python,sage):
 code=base/'code';plan=[]
 def add(name,file,args,math=False,deadline=300):
  command=([sage,'-python'] if math else [python,'-B'])+[str(code/file)]+[str(x) for x in args]
  plan.append({'name':name,'command':command,'deadline_seconds':deadline})
 add('P16-complete-terminal-product','terminal_control.py',['--output',out/'terminal-product.json'],deadline=60)
 add('P18-literal-mass','mass_controls.py',['--output',out/'mass.json'],deadline=120)
 add('P18-correlated-coset-producer','cosets/derive_gluing.py',['--output',out/'coset-primary'],math=True)
 add('P18-complete-coset-independent','cosets/verify_gluing.py',['--source',out/'coset-primary','--output',out/'coset-independent'],math=True)
 add('P19-complete-single-chart-map-api','affine/run_controls.py',['--output',out/'affine-control.json'],math=True)
 add('P21-closed-margin-sign-controls','sign_controls.py',['--output',out/'sign-controls'],deadline=60)
 add('P21-diagonal-d0-through6','diagonal_controls.py',['--output',out/'diagonal-controls.json'],deadline=60)
 for mask in [158621,580341]:
  add('P23-fan-'+str(mask),'fans/a99_science_v3.py',['--mask',mask,'--stage','fan','--out',out/'fans'/('fan-'+str(mask)+'-result-v3.json')],math=True)
  add('P23-whole-boundary-controls-'+str(mask),'fans/a99_verify_v1.py',['--mask',mask,'--results',out/'fans','--out',out/'fans'/('verify-'+str(mask)+'-result-v1.json')],math=True)
 add('P23-regenerated-exact-readback','fans/a99_readback_v2.py',['--results',out/'fans','--out',out/'fresh-fan-readback.json'],deadline=60)
 add('P23-frozen-complete-certificate-readback','fans/a99_readback_v2.py',['--results',base/'data/fans','--out',out/'frozen-fan-readback.json'],deadline=60)
 return plan


def authenticate(base):
 d=json.loads((base/'SOURCE-MAP.json').read_text())
 for r in d['files']:
  b=(base/r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],r['path']
 return len(d['files'])

def group_exists(pgid):
    try:os.killpg(pgid,0)
    except ProcessLookupError:return False
    return True

def stop_group(proc):
    if group_exists(proc.pid):
        os.killpg(proc.pid,signal.SIGTERM)
    try:proc.wait(timeout=3)
    except subprocess.TimeoutExpired:
        if group_exists(proc.pid):os.killpg(proc.pid,signal.SIGKILL)
        proc.wait(timeout=3)
    if group_exists(proc.pid):
        os.killpg(proc.pid,signal.SIGKILL)
        for _ in range(30):
            if not group_exists(proc.pid):break
            time.sleep(0.1)
    assert not group_exists(proc.pid),'Owned child process group remains'

def run_step(step,out,env):
    started=time.monotonic()
    stdout=out/(step['name']+'.stdout.txt');stderr=out/(step['name']+'.stderr.txt')
    with stdout.open('x') as log,stderr.open('x') as err:
        proc=subprocess.Popen(step['command'],stdout=log,stderr=err,env=env,start_new_session=True)
        try:
            code=proc.wait(timeout=step['deadline_seconds'])
        except BaseException:
            stop_group(proc)
            raise
        leftovers=group_exists(proc.pid)
        if leftovers:stop_group(proc)
    row={**step,'returncode':code,'wall_seconds':time.monotonic()-started,
        'child_pid':proc.pid,'child_exit_verified':proc.poll() is not None,'owned_group_remaining':group_exists(proc.pid),
        'leftover_group_was_cleaned':leftovers,'stdout':stdout.name,'stderr':stderr.name}
    assert row['child_exit_verified'] and not row['owned_group_remaining']
    return row


def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--sage',default='sage');p.add_argument('--list',action='store_true');a=p.parse_args()
 base=Path(__file__).resolve().parent;out=a.output.resolve();plan=steps(base,out,sys.executable,a.sage)
 if a.list:print(json.dumps({'scientific_children_started':0,'steps':plan},indent=2));return 0
 out.mkdir(parents=True,exist_ok=False);(out/'fans').mkdir();count=authenticate(base)
 env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1',DOT_SAGE=str(out/'sage-home'))
 report={'status':'RUNNING','source_files_authenticated':count,'steps':[]}
 try:
  for step in plan:
   row=run_step(step,out,env);report['steps'].append(row);print(json.dumps({'stage':row['name'],'returncode':row['returncode'],'wall_seconds':row['wall_seconds']}),flush=True)
   assert row['returncode']==0,'Failed selected stage: '+row['name']
  report['status']='PASS'
 except BaseException as error:report.update(status='FAILED',error=type(error).__name__+': '+str(error));raise
 finally:(out/'RUN.json').write_text(json.dumps(report,indent=2)+'\n')
 return 0
if __name__=='__main__':raise SystemExit(main())
