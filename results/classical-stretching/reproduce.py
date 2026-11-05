"""Character reconstruction and exact symbolic certificate checks for C3 and B3."""
from pathlib import Path
import argparse,json,os,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'anc'))
import witnesses,check_symbolic
ap=argparse.ArgumentParser();ap.add_argument('--full',action='store_true');args=ap.parse_args()
result=witnesses.lie_checks(16)
proofs={}
for kind in ['c3','b3']:
 model=witnesses.iscc_source(kind)
 if model!=(ROOT/f'anc/{kind}-model.log').read_text():raise ValueError('raw-model source mismatch')
 text=(ROOT/f'anc/{kind}-symbolic.log').read_text()
 proofs[kind]=check_symbolic.verify(text,kind)
 if args.full:
  binary=os.environ.get('ISCC') or shutil.which('iscc')
  if not binary:raise SystemExit('Full replay needs installed barvinok iscc; set ISCC to its executable.')
  proc=subprocess.run([binary],input=model,text=True,capture_output=True,timeout=120)
  if proc.returncode or proc.stderr.strip():raise ValueError('symbolic engine failed: '+proc.stderr[:1000])
  proofs[kind]['fresh_symbolic']=check_symbolic.verify(proc.stdout,kind)
print(json.dumps({'status':'PASS','character_stretches':list(range(17)),'fresh_symbolic':args.full,'symbolic_proofs':proofs}))
