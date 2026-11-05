"""Exact complete auxiliary fields; no LR/original/table calls or source reads."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Fr
from math import comb
from pathlib import Path
import json,time,hashlib
import sys
OUT=Path(sys.argv[1]).resolve()
OUT.mkdir(exist_ok=False)

def plus(P,Q,mult=1):
 R=P.copy()
 for term,co in Q.items():
  R[term]=R.get(term,Fr(0))+mult*co
  if not R[term]:R.pop(term)
 return R

def times(P,Q):
 R={}
 for a,b in P.items():
  for c,d in Q.items():
   term=tuple(a[i]+c[i] for i in range(len(a)))
   R[term]=R.get(term,Fr(0))+b*d
 return {a:b for a,b in R.items() if b}

def by(P,a):return {m:v*a for m,v in P.items() if v*a}
def lin(V,c=0):
 R={tuple(0 for v in V):Fr(c)} if c else {}
 for i,v in enumerate(V):
  if v:R[tuple(int(i==j) for j in range(len(V)))]=Fr(v)
 return R

def rise(V,c,n):
 R={tuple(0 for v in V):Fr(1)}
 for i in range(n):R=by(times(R,lin(V,c+i)),Fr(1,i+1))
 return R

def g(V,D,r):return plus(by(rise(V,0,D),r+1),rise(V,0,D-1),-r)
def serialize(P):return [[list(k),str(v)] for k,v in sorted(P.items())]
def save(name,obj):
 target=OUT/name;target.write_text(json.dumps(obj,indent=2)+'\n')
 return {'path':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}

def residual(p,r):
 D=p+r+2;R=g((1,1,1),D,r)
 for a in range(r+1):
  R=plus(R,times(rise((1,1,0),0,a),g((0,0,1),D-a,r-a)),-1)
  R=plus(R,times(rise((1,0,1),0,a),g((0,1,0),D-a,r-a)),-1)
 return R

def paid(p,r,omit_terminal=False):
 D=p+r+2;s=D-1;R={}
 for l in range(s+1):
  for i in range(s-l+1):
   j=s-l-i
   if omit_terminal and (l,i,j)==(s,0,0):continue
   weight=(min(r+1,l+i+1,l+j+1),min(r+1,l+i+1,l+j),min(r+1,l+i,l+j+1))
   E=0 if min(l+i,l+j)<=r else s-r
   phi=times(times(rise((1,0,0),0,l),rise((0,1,0),0,i)),rise((0,0,1),0,j))
   R=plus(R,by(times(phi,lin(weight,E)),Fr(1,D)))
 return R

start=time.time();checks=[]
for p in range(1,9):
 for r in range(p+1):
  lhs=residual(p,r);rhs=paid(p,r)
  # Freeze each independently built complete field before the comparison.
  path=save(f'payment-p{p}-r{r}.json',{'variables':['e','x','y'],'zero_convention':'all unlisted monomials are zero','p':p,'r':r,'lhs':serialize(lhs),'rhs':serialize(rhs)})
  assert lhs==rhs,(p,r,'whole identity')
  assert all(v>=0 for v in rhs.values()),(p,r,'whole sign')
  checks.append({'p':p,'r':r,'terms':len(lhs),**path})

# Independent scalar finite convolution and direct finite rectangle construction.
def aval(n,z):
 R=Fr(1)
 for a in range(1,n+1):R*=Fr(z+a,a)
 return R

def dval(n,z):return aval(n,z-1)
def f_cont(p,X,Y):
 return sum(dval(k,X)*((p-k+1)*aval(2*p+2-k,Y)-(p-k)*aval(2*p+1-k,Y)) for k in range(p+1))
def f_finite(p,X,Y):
 if Y<0:return 0
 return sum((v+1)*comb(X+v+p,p)*comb(Y-v+p,p) for v in range(Y+1))
def rectangle(p,A,H,G,delta,U,t,omit_endpoint=False,omit_reflection=False):
 R=0
 for q in range(H*t-int(omit_endpoint)):
  for v in range(G*t):
   y=U*t-1-q-v
   if y>=0:R+=comb(A*t+1+q+v+p,p)*comb(y+p,p)
   y=(U-delta)*t-2-q-v
   if y>=0 and not omit_reflection:R-=comb((A+delta)*t+2+q+v+p,p)*comb(y+p,p)
 return R

def eight(p,A,H,G,delta,U,t,finite=False,omit_pair=False,omit_duplicate=False,wrong_shift=False):
 R=0
 for label,W,sign in [('empty',0,1),('H',H,-1),('G',G,-1),('HG',H+G,1)]:
  if omit_pair and label=='HG':continue
  if omit_duplicate and label=='G':continue
  fn=f_finite if finite else f_cont
  if U>W:R+=sign*fn(p,(A+W)*t+1,(U-W)*t-1)
  if U>delta+W:
   shift=1 if wrong_shift else 2
   R-=sign*fn(p,(A+delta+W)*t+shift,(U-delta-W)*t-shift)
 return R

cases=[
 ('HH-interior',0,3,5,9,6),('HH-width-tie',1,3,3,8,4),
 ('HH-pair-birth',0,2,3,8,5),('HH-third-birth',1,2,3,4,4),
 ('HH-double-birth',0,2,3,5,5),('HD-interior',0,2,8,3,4),
 ('HD-width-tie',1,2,6,2,3),('HD-pair-birth',0,2,8,3,5),
 ('HD-third-birth',1,2,4,3,4),('HD-double-birth',0,2,5,3,5),
 ('first-simultaneous-birth',0,3,3,3,3),('zero-U',2,2,3,1,0),
 ('point-U-A',0,2,3,1,0),('sole-overlap',1,1,7,5,3),
 ('sole-delta',1,5,7,1,3)]
finite=[]
for name,A,H,G,de,U in cases:
 a=sorted((H,G,de));assert U<=min(a[2],a[0]+a[1])
 assert U<=A+H+G+de
 for p in range(1,5):
  for t in range(7):
   row={'case':name,'p':p,'t':t,'parameters':[A,H,G,de,U]}
   values=[rectangle(p,A,H,G,de,U,t),eight(p,A,H,G,de,U,t),eight(p,A,H,G,de,U,t,finite=True)]
   assert values[0]==values[1]==values[2],row
   row['complete_values']=[str(x) for x in values];finite.append(row)
finite_pin=save('FINITE-RECTANGLE-v1.json',{'order':['A','H','G','delta','U'],'rows':finite})

# Whole-polynomial mutation controls, separately built in four variables.
def Fpoly(p,X,cX,Y,cY):
 R={}
 for k in range(p+1):
  R=plus(R,times(rise(X,cX,k),plus(by(rise(Y,cY+1,2*p+2-k),p-k+1),rise(Y,cY+1,2*p+1-k),-(p-k))))
 return R
p=2;A=(1,0,0,0);U=(0,1,1,1);AH=(1,1,1,0);AD=(1,1,0,1);x=(0,0,1,0);y=(0,0,0,1)
uncut=Fpoly(p,A,1,U,-1);first=Fpoly(p,AH,1,y,-1);second=Fpoly(p,AD,2,x,-2)
HD=plus(plus(uncut,first,-1),second,-1)
HH=plus(plus(uncut,first,-1),Fpoly(p,AD,1,x,-1),-1)
G={}
for k in range(p+1):G=plus(G,times(rise(AD,1,k),rise(x,0,2*p+1-k)))
assert plus(HD,HH,-1)==G
mutants=[('omitted-reflection',plus(uncut,first,-1)),('wrong-reflected-shift-one',HH)]
control_fields=[]
for name,mutant in mutants:
 diff=plus(mutant,HD,-1);assert diff
 control_fields.append({'name':name,'full_correct':serialize(HD),'full_mutant':serialize(mutant),'full_difference':serialize(diff)})
tie_correct=plus(uncut,first,-2);tie_mutant=plus(uncut,first,-1)
# Setting x=y in HH is performed literally; AD then equals AH.
def identify_xy(P):
 R={}
 for (aa,ee,xx,yy),v in P.items():
  m=(aa,ee,xx+yy);R[m]=R.get(m,0)+v
 return {m:v for m,v in R.items() if v}
assert identify_xy(HH)==identify_xy(tie_correct)
control_fields.append({'name':'omitted-labelled-tie-overlap','variables_after_identification':['A','e','x=y'],'full_correct':serialize(identify_xy(tie_correct)),'full_mutant':serialize(identify_xy(tie_mutant)),'full_difference':serialize(plus(identify_xy(tie_mutant),identify_xy(tie_correct),-1))})
terminal=paid(3,3,omit_terminal=True);correct=residual(3,3);assert terminal!=correct
control_fields.append({'name':'omitted-terminal-index','variables':['e','x','y'],'full_correct':serialize(correct),'full_mutant':serialize(terminal),'full_difference':serialize(plus(terminal,correct,-1))})
control_pin=save('WHOLE-FIELD-CONTROLS-v1.json',{'convention':'all unlisted coefficients are zero','variables':['A','e','x','y'],'controls':control_fields,'HD_minus_HH_full_G':serialize(G)})

scalar_controls=[]
def scalar_control(name,correct,mutant):
 assert correct!=mutant,name
 scalar_controls.append({'name':name,'complete_correct':str(correct),'complete_mutant':str(mutant),'difference':str(mutant-correct)})
scalar_control('finite-rectangle-last-q-endpoint',rectangle(2,1,2,3,8,5,2),rectangle(2,1,2,3,8,5,2,omit_endpoint=True))
scalar_control('returning-pair-after-birth-control-only',eight(2,1,2,3,20,6,2),eight(2,1,2,3,20,6,2,omit_pair=True))
# These controls are actual zero identities at walls, not omitted nonzero terms.
wall=[]
for p in range(1,9):
 for X in range(1,6):
  assert f_cont(p,X,-1)==0 and f_cont(p,X,-2)==0
  wall.append({'p':p,'X':X,'Y_minus_one':'0','Y_minus_two':'0'})
wall_pin=save('BOUNDARY-CONTROLS-v1.json',{'nonzero_controls':scalar_controls,'born_full_continuations':wall,'note':'The pair-after-birth entry is a deliberate auxiliary omission control, not an extension of the theorem domain.'})
summary={'status':'PASS','payment_fields':checks,'finite_rectangle_cases':len(finite),'finite_rectangle':finite_pin,'whole_field_controls':control_pin,'boundary_controls':wall_pin,'seconds':time.time()-start}
save('PAYMENT-SUMMARY-v1.json',summary)
print(json.dumps({k:v for k,v in summary.items() if k!='payment_fields'}),flush=True)
