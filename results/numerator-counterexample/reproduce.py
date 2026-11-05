"""Reconstruct the complete rank-eight numerator witness with two raw-input models."""
from pathlib import Path
import json,subprocess,sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'anc'))
import witnesses
certificate=json.loads((ROOT/'anc/rank8-dimension-certificate.json').read_text())
result=witnesses.raw_lr(certificate,12)
subprocess.run([sys.executable,'-I','-B',str(ROOT/'anc/check_r8_certificate.py')],check=True)
print(json.dumps({'status':'PASS','dimension':result['dimension'],'ordinary_coefficients':list(map(str,result['ordinary_coefficients'])),'numerator':result['numerator'],'determining_stretches':list(range(7)),'unused_check_stretches':list(range(7,13))}))
