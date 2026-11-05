if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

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

rows=[]
for n in range(5,10):
 sectors=[];summed={}
 for s,B,C,W in ((0,1,2,1),(1,2,4,2),(2,3,3,0),(3,1,0,0)):
  N=n-s;M=n-6+s;E={}
  for NN,mult in ((N,B),(N-1,-C),(N-2,W)):
   if mult:
    for (i,j),v in primitive(NN,M).items():accumulate(E,i,j,mult*v)
  E={ij:v for ij,v in E.items() if v};df=deriv_sub(E)
  for (i,j),v in E.items():accumulate(summed,i,j,v)
  sectors.append({'s':s,'N':N,'M':M,'B':B,'C':C,'W':W,'E_A_z':serial(E),'F_x_z':serial(df),'constant':str(df.get((0,0),Q(0)))})
 full={ij:v for ij,v in summed.items() if v}
 rows.append({'indices':[n,2,2,2],'sectors':sectors,'whole_E_A_z':serial(full),'whole_F_x_z':serial(deriv_sub(full))})
p=OUT/'COMPLETE-SECTOR-OBSTRUCTION-FIELDS-v1.json'
p.write_text(json.dumps({'method':'complete four B-C+W sectors, all primitive constants retained','rows':rows},sort_keys=True,separators=(',',':'))+'\n')
# The entire newly reconstructed sector fields are frozen above, before the join.
source=json.loads((OUT/'PRIMARY-FULL-FIELDS-v1.json').read_text())
parents={tuple(r['indices']):r for r in source['rows']}
for row in rows:
 n=row['indices'][0];parent=parents[tuple(row['indices'])]
 assert row['whole_E_A_z']==parent['E_A_z']
 assert row['whole_F_x_z']==parent['F_x_z']
 sec=row['sectors'];adverse=-Q(6*(n-4),(n-3)*(n-2)*(n-1));terminal=Q(1,n-3)+Q(1,n-2)
 assert Q(sec[2]['constant'])==adverse<0
 assert Q(sec[3]['constant'])==terminal
 assert terminal+adverse==Q(2*n*n-13*n+29,(n-3)*(n-2)*(n-1))>0
 assert Q(sec[0]['constant'])>=0 and Q(sec[1]['constant'])>=0
 assert all(Q(c)>=0 for i,j,c in row['whole_F_x_z'])
result={'all_five_complete_parents_and_all_sectors_match':True,'all_adverse_s2_constants_negative':True,'actual_terminal_alone_pays_s2_constant':True,'unbounded_terminal_residual_n_eq_5_plus_v_numerator':[14,7,2],'complete_finite_parent_derivatives_nonnegative':True,'n6_same_slot':[s['constant'] for s in rows[1]['sectors']],'fields_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(OUT/'COMPLETE-SECTOR-OBSTRUCTION-CHECKS-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
