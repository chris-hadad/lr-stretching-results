if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import json,math,itertools,hashlib
import sys
R=Path(sys.argv[1]).resolve()
def add(*ps):
 m=max(map(len,ps),default=0);o=[Q(0)]*m
 for p in ps:
  for i,v in enumerate(p):o[i]+=v
 return trim(o)
def trim(p):
 while p and not p[-1]:p.pop()
 return p
def scale(p,c):return trim([v*c for v in p])
def mul(p,q):
 o=[Q(0)]*(len(p)+len(q)-1) if p and q else []
 for i,a in enumerate(p):
  for j,b in enumerate(q):o[i+j]+=a*b
 return trim(o)
def rise(n,slope,shift=0):
 if n<0:return []
 p=[Q(1)]
 for i in range(n):p=scale(mul(p,[Q(shift+i),Q(slope)]),Q(1,i+1))
 return p
def A(n,slope,shift=0):return rise(n,slope,shift+1)
def F(a,b,X,Y,k):
 # X=(A+R)t+k, Y=(Z-R)t-k-1; complete weighted Vandermonde.
 o=[]
 for j in range(a+1):
  inner=add(scale(A(a+b+2-j,Y,-k-1),a-j+1),scale(A(a+b+1-j,Y,-k-1),-(a-j)))
  o=add(o,mul(rise(j,X,k),inner))
 return o
def prefix(n,A0,H,G,delta,Z):
 o=[]
 for hs,gs,ds in itertools.product(range(2),repeat=3):
  m=hs+gs;k=m+ds;shift=hs*H+gs*G+ds*delta
  if Z>shift:o=add(o,scale(F(n-m,n-1+m,A0+shift,Z-shift,k),(-1)**k))
 return o
def finiteF(a,b,X,Y):
 if Y<0:return 0
 return sum((v+1)*math.comb(X+v+a,a)*math.comb(Y-v+b,b) for v in range(Y+1))
def finiteprefix(n,A0,H,G,delta,Z,t):
 total=0
 for hs,gs,ds in itertools.product(range(2),repeat=3):
  m=hs+gs;k=m+ds;shift=hs*H+gs*G+ds*delta
  if Z>shift:total+=(-1)**k*finiteF(n-m,n-1+m,(A0+shift)*t+k,(Z-shift)*t-k-1)
 return total
def ev(p,t):return sum(c*t**i for i,c in enumerate(p))
# Whole eight-mask continuation fields, frozen before reading either prior array.
physical=[]
params=[(1,1,2,0,1),(2,1,3,1,0),(0,2,3,2,0),(2,0,3,0,2),(2,3,0,1,0),(2,0,0,0,0),(0,1,1,0,2)]
for n in range(2,7):
 for ep in ((1,1),(1,0)):
  for e,x,y,A0,unused in params:
   if not e+x or not e+y:continue
   aa=e+y;bb=e+x;Z=e+x+y
   H,G,delta=(aa,bb,Z+unused) if ep==(1,1) else (aa,Z+unused,bb)
   p=prefix(n,A0,H,G,delta,Z)
   vals=[]
   for t in range(0,5):
    direct=finiteprefix(n,A0,H,G,delta,Z,t);assert ev(p,t)==direct
    vals.append(str(direct))
   physical.append({'n':n,'epsilon':ep,'coordinates':[e,x,y,A0,unused],'H_G_delta':[H,G,delta],'Z':Z,'prefix':[str(v) for v in p],'finite_grades_0_to_4':vals})
(R/'PHYSICAL-PREFIX-FIELDS-v1.json').write_text(json.dumps({'fields':physical},sort_keys=True,separators=(',',':'))+'\n')
# Independent direct r rectangle and four-sector control; sparse (A,z) first.
def badd(*ps):
 o={}
 for p in ps:
  for k,v in p.items():o[k]=o.get(k,Q(0))+v
 return {k:v for k,v in o.items() if v}
def bscale(p,c):return {k:v*c for k,v in p.items() if v*c}
def bmul(p,q):
 o={}
 for (i,j),v in p.items():
  for (k,l),w in q.items():o[i+k,j+l]=o.get((i+k,j+l),Q(0))+v*w
 return {k:v for k,v in o.items() if v}
def outer(p,q):return {(i,j):a*b for i,a in enumerate(p) for j,b in enumerate(q) if a*b}
def dz(p):return {(i,j-1):j*v for (i,j),v in p.items() if j}
def subst(p):
 o={}
 for (i,j),v in p.items():
  for k in range(i+1):o[k,i-k+j]=o.get((k,i-k+j),Q(0))+v*math.comb(i,k)
 return {k:v for k,v in o.items() if v}
def benc(p):return [[*k,str(v)] for k,v in sorted(p.items())]
r2={(2,0):Q(1),(1,1):Q(1),(0,2):Q(1),(2,1):Q(-1),(1,2):Q(-1)}
prod=bmul(bmul(r2,r2),r2);prod=bmul(prod,{(0,1):Q(1),(1,0):Q(-1)})
def qr(N,M):
 if M<0 or N<M or N<0:return {}
 if M==0:return outer(A(N,1),[Q(1)])
 return badd(outer(A(N,1),rise(M,1)),bscale(outer(A(M-1,1,1),add(rise(N+1,1),scale(rise(N,1),-1))),-1))
controls=[]
for n in range(5,10):
 direct={}
 for (i,j),v in prod.items():
  if n>=i and n+1>=j:direct=badd(direct,bscale(outer(rise(n-i,1,2),rise(n+1-j,1)),v))
 sectors=[]
 for s,(B,C,W) in enumerate(((1,2,1),(2,4,2),(3,3,0),(1,0,0))):
  N=n-s;M=n-6+s
  sectors.append(badd(bscale(qr(N,M),B),bscale(qr(N-1,M),-C),bscale(qr(N-2,M),W)))
 secondary=badd(*sectors);assert direct==secondary
 F= subst(dz(direct));assert all(v>=0 for v in F.values())
 constants=[subst(dz(p)).get((0,0),Q(0)) for p in sectors]
 assert constants[2]==Q(-6*(n-4),(n-3)*(n-2)*(n-1))
 assert constants[2]+constants[3]==Q(2*n*n-13*n+29,(n-3)*(n-2)*(n-1))
 controls.append({'n':n,'primitive':benc(subst(direct)),'derivative':benc(F),'sector_primitives':[benc(subst(p)) for p in sectors],'sector_derivatives':[benc(subst(dz(p))) for p in sectors],'sector_constants':list(map(str,constants))})
(R/'MANDATORY-SECTOR-CONTROL-v1.json').write_text(json.dumps({'fields':controls},sort_keys=True,separators=(',',':'))+'\n')
# Both independent prior arrays have now been frozen; this is the first join.
p=json.loads((R/'PRIMARY-FULL-FIELDS-v1.json').read_text())['fields'];s=json.loads((R/'SECONDARY-FULL-FIELDS-v1.json').read_text())['fields']
def key(f):return f['n'],f['r'],tuple(f['epsilon'])
lookup={key(f):f for f in p};neg_rising=0
for f in s:
 other=lookup[key(f)]
 assert other['primitive']==f['primitive'];assert other['derivative']==f['derivative']
 neg_rising+=f['negative_rising_weights']
def ray(field,e,x,y):
 out=[]
 for i,j,k,v in field:
  d=i+j+k
  while len(out)<=d:out.append(Q(0))
  out[d]+=Q(v)*e**i*x**j*y**k
 return trim(out)
for f in physical:
 n=f['n'];e,x,y,A0,_=f['coordinates'];reconstruct=[]
 for K in range(n+1):reconstruct=add(reconstruct,mul(rise(K,A0),ray(lookup[n,n-K,tuple(f['epsilon'])]['primitive'],e,x,y)))
 assert reconstruct==list(map(Q,f['prefix']))
# Complete omission/wrong-direction controls use whole frozen primitive fields.
ex=lookup[2,2,(1,1)];ex10=lookup[2,2,(1,0)]
def sparse(field):return {(i,j,k):Q(v) for i,j,k,v in field}
def direction(p,vec):
 o={}
 for a,v in p.items():
  for i,c in enumerate(vec):
   if a[i] and c:
    b=list(a);b[i]-=1;b=tuple(b);o[b]=o.get(b,Q(0))+v*a[i]*c
 return {k:v for k,v in o.items() if v}
def senc(p):return [[*k,str(v)] for k,v in sorted(p.items()) if v]
full=sparse(ex['derivative']);omit=[]
for name in ('single1','single2'):
 d=direction(sparse(ex[name]),(-1,1,1));o=dict(full)
 for k,v in d.items():o[k]=o.get(k,Q(0))+v
 assert any(o.get(k,0)!=full.get(k,0) for k in set(o)|set(full))
 omit.append({'omission':name,'whole_wrong_field':senc(o)})
wrong=direction(sparse(ex['primitive']),(1,1,1));assert wrong!=full
assert ex10['derivative']!=ex['derivative']
sec=next(f for f in s if key(f)==(2,2,(1,1)));no_terminal=dict(full)
for k,v in sparse(sec['terminal']).items():no_terminal[k]=no_terminal.get(k,Q(0))-v
assert any(v<0 for v in no_terminal.values())
check={'status':'PASS','whole_fields_joined':len(p),'primitive_slots':sum(len(f['primitive']) for f in p),'derivative_slots':sum(len(f['derivative']) for f in p),'negative_rising_weights_retained_and_paid':neg_rising,'whole_physical_prefix_fields':len(physical),'finite_prefix_comparisons':len(physical)*5,'mandatory_complete_sector_parents':5,'controls':{'single_omissions':omit,'wrong_physical_direction':senc(wrong),'delta_reflection_shift_epsilon11_instead_of10':ex['derivative'],'correct_reflected_delta_field':ex10['derivative'],'terminal_omission':senc(no_terminal)},'pins':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in R.glob('*FIELDS-v1.json')}}
(R/'CHECKS-v1.json').write_text(json.dumps(check,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps({k:v for k,v in check.items() if k not in ('controls','pins')}))
