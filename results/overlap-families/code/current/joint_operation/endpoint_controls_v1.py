if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
from pathlib import Path
import json,math,itertools
import sys
R=Path(sys.argv[1]).resolve()
def clean(p):
 while p and not p[-1]:p.pop()
 return p
def add(*ps):
 o=[Q(0)]*max(map(len,ps),default=0)
 for p in ps:
  for i,v in enumerate(p):o[i]+=v
 return clean(o)
def sc(p,c):return clean([v*c for v in p])
def mul(p,q):
 if not p or not q:return []
 o=[Q(0)]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):o[i+j]+=a*b
 return clean(o)
def rise(n,a,b):
 p=[Q(1)]
 for i in range(n):p=sc(mul(p,[Q(b+i),Q(a)]),Q(1,i+1))
 return p
def F(a,b,X,Y,c,d):
 o=[]
 for i in range(a+1):o=add(o,mul(rise(i,X,c),add(sc(rise(a+b+2-i,Y,d+1),a-i+1),sc(rise(a+b+1-i,Y,d+1),-(a-i)))))
 return o
def prefix(n,A,H,G,delta,Z,wrong_delta_shift=False,omit_delta=False):
 p=[]
 for hs,gs,ds in itertools.product(range(2),repeat=3):
  m=hs+gs;k=m+ds;w=hs*H+gs*G+ds*delta
  if Z>w:
   if omit_delta and (hs,gs,ds)==(0,0,1):continue
   shift=1 if wrong_delta_shift and (hs,gs,ds)==(0,0,1) else 0
   p=add(p,sc(F(n-m,n-1+m,A+w,Z-w,k,-k-1+shift),(-1)**k))
 return p
def finite(n,A,H,G,delta,Z,t):
 ans=0
 for hs,gs,ds in itertools.product(range(2),repeat=3):
  m=hs+gs;k=m+ds;w=hs*H+gs*G+ds*delta
  if Z>w:
   X=(A+w)*t+k;Y=(Z-w)*t-k-1
   ans+=(-1)**k*sum((v+1)*math.comb(n-m+X+v,n-m)*math.comb(n-1+m+Y-v,n-1+m) for v in range(max(0,Y+1)))
 return ans
def ev(p,t):return sum(v*t**i for i,v in enumerate(p))
rows=[]
for n in range(2,7):
 for H,G,delta in ((2,3,9),(2,9,3),(2,2,9),(2,9,2),(2,3,4),(2,4,3),(2,2,2)):
  a,b,c=sorted((H,G,delta));U=min(c,a+b)
  for A in (0,1):
   for V in sorted(set((0,a,b,U-1,U))):
    if not 0<=V<=U:continue
    pu=prefix(n,A,H,G,delta,U);pv=prefix(n,A,H,G,delta,V);gain=add(pu,sc(pv,-1))
    if U>V:
     assert len(gain)==2*n+2 and gain[0]==0 and all(v>0 for v in gain[1:])
    else:assert not gain
    grades=[]
    for t in range(4):
     d=finite(n,A,H,G,delta,U,t)-finite(n,A,H,G,delta,V,t)
     assert ev(gain,t)==d;grades.append(str(d))
    rows.append({'n':n,'A_H_G_delta':[A,H,G,delta],'U_V':[U,V],'upper':[str(v) for v in pu],'lower':[str(v) for v in pv],'gain':[str(v) for v in gain],'finite_grades_0_to_3':grades})
correct=prefix(2,0,2,9,3,4);wrong=prefix(2,0,2,9,3,4,wrong_delta_shift=True);omit=prefix(2,0,2,9,3,4,omit_delta=True)
assert correct!=wrong and correct!=omit
out={'status':'PASS','whole_gain_fields':len(rows),'finite_gain_comparisons':4*len(rows),'all_positive_moving_degrees':'1 through 2n+1, exact degree 2n+1; equality gains zero','fields':rows,'scalar_reflection_control':{'abstract_prefix_parameters':[2,0,2,9,3,4],'correct_full_prefix':[str(v) for v in correct],'wrong_delta_scalar_Y_minus1_instead_of_minus2':[str(v) for v in wrong],'omitted_complete_delta':[str(v) for v in omit]}}
(R/'ENDPOINT-AND-SCALAR-CONTROLS-v1.json').write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('fields','scalar_reflection_control')}))
