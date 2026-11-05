"""Run the selected P09-P12 commands serially into one fresh output directory.

Use --list to inspect commands without starting any mathematical child.
SageMath is required only for the final central-width step. Memory limits belong
to the caller's execution envelope; each child here has a deadline and its own
process group, which is reconciled before the next child starts.
"""
from __future__ import annotations
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


def steps(repo,out,python,sage):
    four=repo/'results/four-letter';over=repo/'results/overlap-families'
    fc=four/'code/current';oc=over/'code/current'
    plan=[]
    def add(name,group,script,args,seconds=120,sage_step=False):
        command=([sage,'-python'] if sage_step else [python,'-B'])+[str(script)]+[str(x) for x in args]
        plan.append({'name':name,'group':group,'command':command,'deadline_seconds':seconds})
    indices=list(range(3,19));idx=','.join(map(str,indices))
    add('P09-primary','four-letter',fc/'primary/reconstruct_v1.py',['--indices',idx,'--include-reserve','--output',out/'primary'])
    add('P09-secondary','four-letter',fc/'secondary/helper_v1.py',['build','--heights',*indices,'--output',out/'secondary'])
    add('P09-secondary-reserve','four-letter',fc/'secondary/helper_v1.py',['reserve','--output',out/'secondary-reserve'])
    add('P09-secondary-controls','four-letter',fc/'secondary/helper_v1.py',['controls','--input',out/'secondary','--output',out/'secondary-controls'])
    add('P09-full-support-controls','four-letter',fc/'secondary/full_support_controls_v1.py',['--input',out/'secondary','--output',out/'full-support-controls'])
    add('P09-endpoints','four-letter',fc/'primary/endpoint_v2.py',['--freeze',out/'primary/FROZEN.json','--output',out/'endpoints'])
    add('P09-primary-readback','four-letter',fc/'primary/verify_frozen_v1.py',['--freeze',out/'primary/FROZEN.json','--output',out/'primary-readback.json'])
    add('P09-symbolic','four-letter',fc/'symbolic/four_letter_symbolic_v1.py',['--mode','full','--id',out/'symbolic'])
    add('P09-peer-join','four-letter',fc/'joins/join_v1.py',['--primary',out/'primary','--secondary',out/'secondary','--reserve',out/'secondary-reserve','--output',out/'peer-join.json'])
    add('P12-connected-finite','four-letter',fc/'connected/reconstruct_v1.py',['--mode','finite','--id',out/'connected-finite'])
    add('P12-connected-symbolic','four-letter',fc/'connected/reconstruct_v1.py',['--mode','symbolic','--id',out/'connected-symbolic'])
    add('P12-connected-third-and-guard','four-letter',fc/'connected/verify_controls_v1.py',['--finite',out/'connected-finite','--symbolic',out/'connected-symbolic','--output',out/'connected-controls'])
    add('P12-connected-final','four-letter',fc/'connected/final_checks_v1.py',['--finite',out/'connected-finite','--symbolic',out/'connected-symbolic','--output',out/'connected-final'])
    add('P09-P12-complete-snapshot-join','four-letter',four/'code/compare_current_exports.py',['--primary',out/'primary','--symbolic',out/'symbolic','--finite',out/'connected-finite','--connected-symbolic',out/'connected-symbolic','--connected-controls',out/'connected-controls','--output',out/'snapshot-join.json'])
    add('P12-central-low-three','four-letter',fc/'central/reconstruct_v9.py',['--data',four/'data/current/central','--output',out/'central-low-three'],seconds=180,sage_step=True)
    fixed=out/'fixed-bases';op=out/'joint-operation';pay=out/'joint-payment'
    add('P10-fixed-fields','overlap-families',oc/'fixed_bases/check_fields_v1.py',[fixed])
    add('P10-fixed-payment-v2','overlap-families',oc/'fixed_bases/check_payment_v2.py',[fixed/'payment-v2'])
    add('P10-fixed-controls','overlap-families',oc/'fixed_bases/check_controls_v1.py',[fixed])
    for name in ('primary_v1.py','secondary_v1.py','checks_v1.py','endpoint_controls_v1.py'):
        add('P10-operation-'+name[:-3],'overlap-families',oc/'joint_operation'/name,[op])
    for name in ('full_fields_primary_v1.py','full_fields_secondary_v1.py','join_and_proof_v1.py','sector_obstruction_v1.py'):
        add('P11-payment-'+name[:-3],'overlap-families',oc/'joint_payment'/name,[pay])
    return plan


def authenticate_modules(repo,selected):
    checked=0
    for module in selected:
        base=repo/'results'/module
        mapping=json.loads((base/'SOURCE-MAP.json').read_text())
        for row in mapping['files']:
            data=(base/row['path']).read_bytes()
            assert len(data)==row['bytes'] and hashlib.sha256(data).hexdigest()==row['sha256'],(module,row['path'])
            checked+=1
    return checked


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
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--select',choices=('all','four-letter','overlap-families'),default='all')
    p.add_argument('--sage',default='sage')
    p.add_argument('--list',action='store_true')
    a=p.parse_args();repo=Path(__file__).resolve().parents[3];out=a.output.resolve()
    selected=['four-letter','overlap-families'] if a.select=='all' else [a.select]
    plan=[s for s in steps(repo,out,sys.executable,a.sage) if s['group'] in selected]
    if a.list:
        print(json.dumps({'scientific_children_started':0,'steps':plan},indent=2));return 0
    out.mkdir(parents=True,exist_ok=False)
    verified=authenticate_modules(repo,selected)
    if 'overlap-families' in selected:
        for name in ('fixed-bases','joint-operation','joint-payment'):(out/name).mkdir()
    env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',DOT_SAGE=str(out/'sage-home'))
    report={'status':'RUNNING','source_files_authenticated':verified,'selected_modules':selected,'steps':[]}
    target=out/'RUN.json'
    try:
        for step in plan:
            row=run_step(step,out,env);report['steps'].append(row)
            print(json.dumps({'step':row['name'],'returncode':row['returncode'],'wall_seconds':row['wall_seconds']}),flush=True)
            assert row['returncode']==0,'Step failed: '+row['name']
        report['status']='PASS'
    except BaseException as error:
        report.update(status='FAILED',error=type(error).__name__+': '+str(error));raise
    finally:target.write_text(json.dumps(report,indent=2)+'\n')
    return 0
if __name__=='__main__':raise SystemExit(main())
