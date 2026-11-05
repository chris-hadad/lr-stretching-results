"""Run the complete selected 63-stage ambient-band finite gate, serially."""
from pathlib import Path
import argparse,json,subprocess,sys,time
ROOT=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('output',type=Path);ap.add_argument('--stop-after',type=int);args=ap.parse_args()
out=args.output.resolve();out.mkdir(parents=True,exist_ok=False)
roster=json.loads((ROOT/'COMMANDS.json').read_text())['commands'];results=[];started=time.monotonic()
for row in roster[:args.stop_after]:
 cmd=[sys.executable,'-B',str(ROOT/'verify.py'),*row['args'],'--manifest',str(ROOT/'INPUTS.json'),'--output',str(out/row['identity'])]
 if row['needs_evidence']:cmd+=['--evidence',str(out)]
 result=subprocess.run(cmd,text=True,capture_output=True,timeout=row['timeout_seconds'],cwd=ROOT)
 (out/(row['identity']+'.stdout.log')).write_text(result.stdout);(out/(row['identity']+'.stderr.log')).write_text(result.stderr)
 if result.returncode:raise SystemExit(result.stderr or result.stdout)
 receipt=json.loads((out/row['identity']/'RESULT.json').read_text())
 if receipt['status']!='PASS':raise ValueError('stage failed')
 for k,v in row['expected'].items():
  if k=='status':actual=receipt[k]
  elif k=='binary_sha256':actual=receipt['input_bindings'].get(row['identity']+'-binary')
  elif k in ('rank13_independent','rank14_independent'):
   rank=int(k[4:6]);actual=next(r['independent'] for r in receipt['details']['ranks'] if r['rank']==rank)
  elif k=='scope':
   boundary=receipt['details'].get('claim_boundary','').lower()
   actual=v if boundary.startswith(v+'.') else boundary
  elif k=='dependent' and k not in receipt['details']:
   actual=receipt['details']['constructors']-receipt['details']['independent']
  else:actual=receipt['details'].get(k)
  if actual!=v:raise ValueError('expected stage result mismatch: '+row['identity']+' '+k)
 results.append({'identity':row['identity'],'elapsed_seconds':receipt['elapsed_seconds']})
 print(result.stdout.strip(),flush=True)
summary={'status':'PASS_COMPLETE' if len(results)==63 else 'PASS_PARTIAL_PRICING_ONLY','stages':len(results),'elapsed_seconds':time.monotonic()-started,'results':results,'fresh_laurent_recomputation':False}
(out/'REPLAY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
