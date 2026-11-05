"""Root-authored complete Pro058 content-gain verification; no provider code."""

if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,sys,time,hashlib,signal
from sage.libs.lrcalc.lrcalc import lrcoef
L=(31,26,21,16,2);MU=(16,11,6,1,0)
CONTENTS={'A':(29,15,11,7),'B':(29,16,10,7),'C':(29,16,11,6)}
BETAS={'A':(1,0,0),'B':(0,1,0),'C':(0,0,1)}

def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def newton(values):
 c=[F(0)]*len(values);rows=list(map(F,values));basis=[F(1)]
 for k in range(len(values)):
  for j,x in enumerate(basis):c[j]+=rows[0]*x
  rows=[rows[i+1]-rows[i] for i in range(len(rows)-1)]
  basis=[x/F(k+1) for x in mul(basis,[-k,1])]
 return c

def lagrange(values):
 c=[F(0)]*len(values)
 for i,v in enumerate(values):
  basis=[F(v)];den=1
  for j in range(len(values)):
   if j!=i:basis=mul(basis,[-j,1]);den*=i-j
  for k,b in enumerate(basis):c[k]+=b/den
 return c

def value(poly,t):return sum(x*t**i for i,x in enumerate(poly))
def interval(t,beta):
 if t==0:return (1,1,0)
 total=0;shell=0;loss=0;bshift,cshift,eshift=[x*t for x in beta]
 for tail in range(t,2*t+1):
  top=3*t-tail
  for b in range(tail+1):
   for c in range(tail-b+1):
    e=tail-b-c;B=b+bshift;C=c+cshift;E=e+eshift
    for x in range(top+1):
     for y in range(top-x+1):
      z=top-x-y
      lo=max(0,y-x,t-C-x,y+C-t,t-x-B+y-z,y-2*t+E)
      hi=min(y-x,t-x-B,y-2*t+E)
      assert 0<=lo-hi<=5*t
      shell+=1;loss+=lo-hi;total+=5*t+1+hi-lo
 return total,shell,loss

def alarm(*_):raise TimeoutError('Individual lrcalc call exceeded 15 seconds')

out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False);started=time.monotonic();results={};calls=0
with (out/'sites.jsonl').open('x') as stream:
 for name,nu in CONTENTS.items():
  assert sum(L)==sum(MU)+sum(nu)
  assert all(a>=b for a,b in zip(nu,nu[1:]))
  sites=[];shells=[];losses=[]
  for t in range(9):
   s=time.monotonic();signal.signal(signal.SIGALRM,alarm);signal.setitimer(signal.ITIMER_REAL,15)
   try:
    count=1 if t==0 else int(lrcoef([a*t for a in L],[a*t for a in MU],[a*t for a in nu]))
   finally:signal.setitimer(signal.ITIMER_REAL,0)
   calls+=int(t>0);other,q,l=interval(t,BETAS[name]);assert count==other
   assert q==sum(comb(h+2,2)*comb(3*t-h+2,2) for h in range(t,2*t+1))
   assert count==(5*t+1)*q-l
   row={'name':name,'t':t,'bare_lrcalc':count,'complete_interval':other,'complete_shell':q,'complete_loss':l,'seconds':time.monotonic()-s}
   stream.write(json.dumps(row)+'\n');stream.flush();sites.append(count);shells.append(q);losses.append(l)
  poly=newton(sites[:7]);assert poly==lagrange(sites[:7]);assert all(value(poly,t)==sites[t] for t in (7,8));assert all(x>0 for x in poly)
  Q=newton(shells[:6]);Loss=newton(losses[:7]);assert mul(Q,[1,5])==[a+b for a,b in zip(poly,Loss)]
  results[name]={'lambda':L,'mu':MU,'nu':nu,'physical_rank':5,'prior_actual_degree':6,'coefficients':list(map(str,poly)),'shell':list(map(str,Q)),'loss':list(map(str,Loss)),'sites':sites,'holdouts':[7,8]}
A=list(map(F,results['A']['coefficients']));B=list(map(F,results['B']['coefficients']));gain=[a-b for a,b in zip(A,B)]
shift=[sum(gain[j]*comb(j,k) for j in range(k,7)) for k in range(7)]
assert gain==list(map(F,['0','-1/5','-5/12','13/24','47/24','199/120','11/24']))
assert all(x>0 for x in shift)
res={'schema':'a89-complete-original-content-gain/v1','status':'PASS_COMPLETE_ORIGINALS_AND_SAME_COEFFICIENT_GAIN','originals':results,'gain_A_minus_B':list(map(str,gain)),'gain_at_z_plus_1':list(map(str,shift)),'new_named_originals':0,'reused_physical_originals':3,'positive_grade_bare_lrcalc_calls':calls,'complete_interval_sites':27,'determining_grades':list(range(7)),'independent_from_fit_checks':[7,8],'historical_grades_previously_used':True,'provider_code_imported_or_executed':False,'classification':'Negative complete content gain with all complete parent compensation. Not a negative ordinary LR original.','seconds':time.monotonic()-started,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(out/'RESULT.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({'status':res['status'],'calls':calls,'seconds':res['seconds']}))
