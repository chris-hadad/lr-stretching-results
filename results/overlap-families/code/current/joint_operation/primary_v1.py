if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json, math
import sys
ROOT=Path(sys.argv[1]).resolve()
NVAR=3
ONE={(0,0,0):Q(1)}
def add(*ps):
 o={}
 for p in ps:
  for k,v in p.items():o[k]=o.get(k,Q(0))+v
 return {k:v for k,v in o.items() if v}
def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
def mul(p,q):
 o={}
 for a,x in p.items():
  for b,y in q.items():
   k=tuple(i+j for i,j in zip(a,b));o[k]=o.get(k,Q(0))+x*y
 return {k:v for k,v in o.items() if v}
def linear(vec,c=0):return add(scale(ONE,Q(c)),{tuple(int(i==j) for i in range(3)):Q(v) for j,v in enumerate(vec) if v})
@lru_cache(None)
def rise(n,vec,c=0):
 if n<0:return {}
 p=ONE
 for k in range(n):p=scale(mul(p,linear(vec,c+k)),Q(1,k+1))
 return p
def deriv(p,vec):
 o={}
 for a,c in p.items():
  for i,v in enumerate(vec):
   if a[i] and v:
    b=list(a);b[i]-=1;b=tuple(b);o[b]=o.get(b,Q(0))+c*a[i]*v
 return {k:v for k,v in o.items() if v}
def encode(p):return [[*k,str(v)] for k,v in sorted(p.items())]
def make(n,r,eps):
 D=n+r+1
 z=(1,1,1);a=(1,0,1);b=(1,1,0);x=(0,1,0);y=(0,0,1)
 q=add(scale(rise(D,z),r+1),scale(rise(D-1,z),-r))
 singles=[]
 for width,excess,ep in ((a,x,eps[0]),(b,y,eps[1])):
  R=r-ep;s={}
  for i in range(R+1):s=add(s,scale(mul(rise(i,width),add(rise(D-i,excess),scale(rise(D-i-1,excess),-1))),R-i+1))
  singles.append(s);q=add(q,scale(s,-1))
 return q,deriv(q,(-1,1,1)),singles
fields=[]
for n in range(2,7):
 for r in range(n+1):
  for eps in ((1,1),(1,0)):
   p,f,s=make(n,r,eps)
   assert all(v>=0 for v in f.values()),(n,r,eps)
   fields.append({'n':n,'r':r,'epsilon':eps,'primitive':encode(p),'derivative':encode(f),'single1':encode(s[0]),'single2':encode(s[1])})
out={'schema':'a86-independent-direct-primitive-fields/v1','method':'direct rising products of each full single primitive then physical derivative','fields':fields}
(ROOT/'PRIMARY-FULL-FIELDS-v1.json').write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps({'fields':len(fields),'primitive_slots':sum(len(f['primitive']) for f in fields),'derivative_slots':sum(len(f['derivative']) for f in fields),'all_derivatives_nonnegative':True}))
