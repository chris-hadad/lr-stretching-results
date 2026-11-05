from fractions import Fraction as Q
from math import factorial,comb
from functools import cache
from pathlib import Path
import json,time,hashlib
import sys
OUT=Path(sys.argv[1]).resolve()
@cache
def coeff_product(start,length):
 if length<0:return ()
 out=[1]
 for q in range(start,start+length):
  nxt=[0]*(len(out)+1)
  for i,a in enumerate(out):nxt[i]+=a*q;nxt[i+1]+=a
  out=nxt
 return tuple(Q(a,factorial(length)) for a in out)
def accumulate(d,a,b,v):d[a,b]=d.get((a,b),Q(0))+v
@cache
def primitive(N,M):
 if N<0 or M<0 or M>N:return {}
 out={}
 if M==0:return {(i,0):c for i,c in enumerate(coeff_product(1,N)) if c}
 for i,c in enumerate(coeff_product(1,N)):
  for j,e in enumerate(coeff_product(0,M)):accumulate(out,i,j,c*e)
 for length,sign in ((N+1,-1),(N,1)):
  for i,c in enumerate(coeff_product(2,M-1)):
   for j,e in enumerate(coeff_product(0,length)):accumulate(out,i,j,sign*c*e)
 return {ij:v for ij,v in out.items() if v}
def count(lo,hi):return max(0,hi-lo+1)
def organizer(n,k,l,m,omit=False):
 K=k+l+m;alpha=k+l;out={};terms=[]
 for s in range(K+1):
  B=count(max(0,s-m),min(k,s,alpha-s))
  U=count(max(0,s-m+1),min(k,s,alpha-s-1))
  V=count(max(0,s-m),min(k-1,s,alpha-s-1))
  W=count(max(0,s-m+1),min(k-1,s,alpha-s-2))
  N=n-s;M=n-K+s
  if B or U or V or W:terms.append([s,N,M,B,U,V,W])
  for N1,mult in ((N,B),(N-1,-U-V),(N-2,0 if omit else W)):
   if mult:
    for (i,j),v in primitive(N1,M).items():accumulate(out,i,j,mult*v)
 return {ij:v for ij,v in out.items() if v},terms
def deriv_sub(E,direction='z'):
 out={}
 for (a,b),v in E.items():
  if direction=='z':
   if not b:continue
   aa,bb,vv=a,b-1,v*b
  else:
   if not a:continue
   aa,bb,vv=a-1,b,v*a
  for i in range(aa+1):accumulate(out,i,aa-i+bb,vv*comb(aa,i))
 return {ij:v for ij,v in out.items() if v}
def serial(d):return [[a,b,str(v)] for (a,b),v in sorted(d.items())]
t0=time.monotonic();rows=[];bad=[];degrees={}
for n in range(25):
 for k in range(n+1):
  for l in range(k,n+1):
   for m in range(l,n+1):
    d=2*n-k-l-m
    if any(a+b>n for a,b in ((k,l),(k,m),(l,m))) or d<0 or d>12:continue
    E,terms=organizer(n,k,l,m);df=deriv_sub(E)
    if any(v<0 for v in df.values()):bad.append([n,k,l,m])
    degrees[d]=degrees.get(d,0)+1
    rows.append({'indices':[n,k,l,m],'d':d,'E_A_z':serial(E),'F_x_z':serial(df),'organizer':terms})
p=OUT/'SECONDARY-FULL-FIELDS-v1.json';p.write_text(json.dumps({'schema':'a85-whole-three-factor-fields/v1','method':'complete B-C+W primitive organizer','rows':rows},sort_keys=True,separators=(',',':'))+'\n')
E,terms=organizer(6,2,2,2);noW,_=organizer(6,2,2,2,True)
controls={'indices':[6,2,2,2],'whole_E':serial(E),'no_W_E':serial(noW),'whole_F':serial(deriv_sub(E)),'no_W_F':serial(deriv_sub(noW)),'wrong_direction_extra_partial_A':serial(deriv_sub(E,'A')),'omit_W_changes_E':E!=noW,'omit_W_changes_F':deriv_sub(E)!=deriv_sub(noW)}
checks={'count':len(rows),'counts_by_deficit':degrees,'negative_fields':bad,'seconds':time.monotonic()-t0,'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'controls':controls}
(OUT/'SECONDARY-CHECKS-v1.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps({k:v for k,v in checks.items() if k!='controls'},indent=2))
