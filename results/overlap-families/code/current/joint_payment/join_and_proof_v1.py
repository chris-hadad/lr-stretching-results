if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as F
from math import factorial, comb
import json
class P:
 def __init__(self,a): self.d=a if isinstance(a,dict) else {(0,0):F(a)}
 def __add__(a,b):
  b=b if isinstance(b,P) else P(b); d=a.d.copy()
  for ij,c in b.d.items(): d[ij]=d.get(ij,F(0))+c
  return P({ij:c for ij,c in d.items() if c})
 __radd__=__add__
 def __neg__(a):return P({ij:-c for ij,c in a.d.items()})
 def __sub__(a,b):return a+-b if isinstance(b,P) else a+(-F(b))
 def __rsub__(a,b):return -a+b
 def __mul__(a,b):
  b=b if isinstance(b,P) else P(b); d={}
  for (i,j),c in a.d.items():
   for (k,l),e in b.d.items():d[i+k,j+l]=d.get((i+k,j+l),F(0))+c*e
  return P({ij:c for ij,c in d.items() if c})
 __rmul__=__mul__
 def __truediv__(a,b):return a*F(1,b)
 def __pow__(a,n):
  out=P(1)
  for _ in range(n):out=out*a
  return out
 def sub(a,m,r):return sum((c*m**i*r**j for (i,j),c in a.d.items()),P(0))
 def out(a):return [[*ij,str(c)] for ij,c in sorted(a.d.items())]
 def negative(a):return [[*ij,str(c)] for ij,c in sorted(a.d.items()) if c<0]
M=P({(1,0):F(1)}); R=P({(0,1):F(1)}); N=M+R
p=(M-1)*(M-2)*(3*M**2-7*M+2)/24
q=N*(N-3)*(M-1)**2/4
r=N*(N-1)*(3*N**2-19*N+2)/24
a=-(((M*(M+1)/2-1)**2-(M*(M+1)*(2*M+1)/6-1))/2)
b=-N*(N-6)*(M-1)*(M+2)/4
c=N*(N-1)*(-3*N**2+37*N-82)/24
def choose(a,j):
 out=P(1)
 for i in range(j):out=out*(a-i)
 return out/factorial(j)

from pathlib import Path
import hashlib,time
import sys
OUT=Path(sys.argv[1]).resolve()
rows=[]
for j in range(3):
 e=p*choose(R+3,j)+q*choose(R+2,j)+r*choose(R+1,j)+(a if j==0 else 0)+(b if j<=1 else 0)+c*choose(P(2),j)
 rows.append({'domain':'M>=7,N=M+R,R>=0','j':j,'coefficients':e.sub(M+7,R).out()})
 for m in range(3,7):rows.append({'domain':'M='+str(m)+',N=7+R,R>=0','j':j,'coefficients':e.sub(P(m),R+7-m).out()})
for j in range(2):
 e=q*choose(N-1,j)+r*choose(N-2,j)+(b if j==0 else 0)+c
 rows.append({'domain':'M=2,N=7+R,R>=0','j':j,'coefficients':e.sub(P(2),R+5).out()})
rows.append({'domain':'M=1,N=7+R,R>=0','j':'positive_x','coefficients':r.sub(P(1),R+6).out()})
rows.append({'domain':'M=1,N=7+R,R>=0','j':0,'coefficients':(r+c).sub(P(1),R+6).out()})
assert all(F(c)>=0 for row in rows for _,_,c in row['coefficients'])
(OUT/'UNBOUNDED-SHIFT-CERTIFICATE-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
def rising_poly(n,offset):
 out=[F(1)]
 for t in range(n):
  nxt=[F(0)]*(len(out)+1)
  for j,c0 in enumerate(out):nxt[j]+=(offset+t)*c0/(t+1);nxt[j+1]+=c0/(t+1)
  out=nxt
 return out
def primitive(nn,mm):
 out={}
 def add(i,j,c0):out[i,j]=out.get((i,j),F(0))+c0
 for i,c0 in enumerate(rising_poly(nn,1)):
  for j,c1 in enumerate(rising_poly(mm,0)):add(i,j,c0*c1)
 for length,sign in ((nn+1,-1),(nn,1)):
  for i,c0 in enumerate(rising_poly(mm-1,2)):
   for j,c1 in enumerate(rising_poly(length,0)):add(i,j,sign*c0*c1)
 return {ij:c0 for ij,c0 in out.items() if c0}
def deriv_layer(E,d):return {(i,j-1):j*c0 for (i,j),c0 in E.items() if j and i+j-1==d}
def formula_T(nn,mm):
 aa=F(nn*(nn+1)*(nn-1)*(3*nn+2),24)
 bb=F((mm-1)*(mm-2)*(3*mm*mm-7*mm+2),24)
 cc=F(nn*(nn+1)*(mm-1)**2,4)
 dd=((F(mm*(mm+1),2)-1)**2-(F(mm*(mm+1)*(2*mm+1),6)-1))/2
 ee=F(nn*(nn-2)*(mm-1)*(mm+2),4)
 ff=F(nn*(nn-1)**2*(3*nn-10),24)
 denom=factorial(nn)*factorial(mm-1)
 out={}
 for i,j,c0 in ((nn-2,mm-1,aa),(nn-1,mm-2,cc),(nn,mm-3,bb),(mm-3,nn,-dd),(mm-2,nn-1,-ee),(mm-1,nn-2,-ff)):
  if c0:
   assert i>=0 and j>=0
   out[i,j]=out.get((i,j),F(0))+c0/denom
 return {ij:c0 for ij,c0 in out.items() if c0}
checks=0
for nn in range(1,13):
 for mm in range(1,nn+1):
  assert deriv_layer(primitive(nn,mm),nn+mm-3)==formula_T(nn,mm),(nn,mm)
  checks+=1
primary_path=OUT/'PRIMARY-FULL-FIELDS-v1.json';secondary_path=OUT/'SECONDARY-FULL-FIELDS-v1.json'
primary=json.loads(primary_path.read_text());secondary=json.loads(secondary_path.read_text())
a_rows={tuple(row['indices']):row for row in primary['rows']};b_rows={tuple(row['indices']):row for row in secondary['rows']}
assert a_rows.keys()==b_rows.keys()
slots_E=slots_F=0
for key,arow in a_rows.items():
 brow=b_rows[key]
 assert arow['E_A_z']==brow['E_A_z'],('E',key)
 assert arow['F_x_z']==brow['F_x_z'],('F',key)
 slots_E+=len(arow['E_A_z']);slots_F+=len(arow['F_x_z'])
 assert all(F(c0)>=0 for i,j,c0 in arow['F_x_z'])
controls=json.loads((OUT/'SECONDARY-CHECKS-v1.json').read_text())['controls']
assert controls['omit_W_changes_E'] and controls['omit_W_changes_F'] and controls['wrong_direction_extra_partial_A']
result={'full_rows':len(a_rows),'primitive_nonzero_slots':slots_E,'derivative_nonzero_slots':slots_F,'full_E_and_F_match':True,'entire_band_d_le_12_nonnegative':True,'unbounded_shift_polynomial_domains':len(rows),'unbounded_shift_coefficients':sum(len(row['coefficients']) for row in rows),'all_shift_coefficients_nonnegative':True,'third_layer_formula_checks':checks,'controls_pass':True,'frozen_inputs':{str(p0):hashlib.sha256(p0.read_bytes()).hexdigest() for p0 in (primary_path,secondary_path)}}
(OUT/'JOIN-AND-PROOF-CHECKS-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
