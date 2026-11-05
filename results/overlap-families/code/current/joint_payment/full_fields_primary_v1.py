from fractions import Fraction as F
from math import comb
from functools import lru_cache
from pathlib import Path
import json,time,hashlib
import sys
OUT=Path(sys.argv[1]).resolve()
def rising(n,shift):
 if n<0:return ()
 a=[F(1)]
 for i in range(n):
  b=[F(0)]*(len(a)+1)
  for j,v in enumerate(a):b[j]+=(shift+i)*v/(i+1);b[j+1]+=v/(i+1)
  a=b
 return tuple(a)
def add(d,key,val):
 if val:d[key]=d.get(key,F(0))+val
@lru_cache(None)
def rr(k,l,m):
 ans={(0,0):1}
 for n in (k,l,m):
  factor={(i,n-i):1 for i in range(n+1)}
  for i in range(n):factor[i+1,n-i]=-1
  new={}
  for (a,b),c in ans.items():
   for (i,j),v in factor.items():add(new,(a+i,b+j),c*v)
  ans={q:v for q,v in new.items() if v}
 return ans
@lru_cache(None)
def outer(p,q):
 return {(i,j):v*w for i,v in enumerate(rising(p,2)) for j,w in enumerate(rising(q,0)) if v*w}
def one(n,k,l,m):
 E={}
 for (a,b),c in rr(k,l,m).items():
  for p,q,sgn in ((n-a,n-b,1),(n-a-1,n-b+1,-1)):
   if p<0 or q<0:continue
   for ij,v in outer(p,q).items():add(E,ij,sgn*c*v)
 E={ij:v for ij,v in E.items() if v}
 df={}
 for (a,b),c in E.items():
  if b:
   for i in range(a+1):add(df,(i,a-i+b-1),b*c*comb(a,i))
 df={ij:v for ij,v in df.items() if v}
 return E,df
def serial(d):return [[a,b,str(v)] for (a,b),v in sorted(d.items())]
t0=time.monotonic(); rows=[];bad=[];layerbad=[]
for n in range(25):
 for k in range(n+1):
  for l in range(k,n+1):
   for m in range(l,n+1):
    d=2*n-k-l-m
    if k+l>n or k+m>n or l+m>n or not 0<=d<=12:continue
    E,df=one(n,k,l,m)
    neg=[(a,b,str(v)) for (a,b),v in df.items() if v<0]
    if neg:bad.append({'indices':[n,k,l,m],'negative':neg})
    if any(v<0 and a+b==d-3 for (a,b),v in df.items()):layerbad.append([n,k,l,m])
    rows.append({'indices':[n,k,l,m],'d':d,'E_A_z':serial(E),'F_x_z':serial(df)})
res={'schema':'a85-whole-three-factor-fields/v1','method':'direct rectangle full r product; derivative at fixed A; then A=x+z','domain':'canonical 0<=k<=l<=m<=n<=24, every pair sum<=n, 0<=2n-k-l-m<=12','rows':rows}
p=OUT/'PRIMARY-FULL-FIELDS-v1.json';p.write_text(json.dumps(res,sort_keys=True,separators=(',',':'))+'\n')
checks={'count':len(rows),'negative_fields':bad,'negative_d_minus_3':layerbad,'seconds':time.monotonic()-t0,'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(OUT/'PRIMARY-CHECKS-v1.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps({**checks,'negative_fields_count':len(bad),'negative_fields':bad[:3]},indent=2))
