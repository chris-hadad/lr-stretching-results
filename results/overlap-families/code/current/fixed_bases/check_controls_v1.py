"""Whole t-fields for endpoint/pair controls; abstract coefficients only."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json,time
import sys
OUT=Path(sys.argv[1]).resolve()

def norm(a):
 while a and a[-1]==0:a.pop()
 return a or [Q(0)]
def add(a,b,m=1):
 c=[Q(0)]*max(len(a),len(b))
 for i,v in enumerate(a):c[i]+=v
 for i,v in enumerate(b):c[i]+=m*v
 return norm(c)
def mul(a,b):
 c=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return norm(c)
def scale(a,m):return norm([v*m for v in a])
def d(n,s,c=0):
 a=[Q(1)]
 for i in range(n):a=scale(mul(a,[Q(c+i),Q(s)]),Q(1,i+1))
 return a
def F(p,X,cX,Y,cY):
 a=[Q(0)]
 for k in range(p+1):a=add(a,mul(d(k,X,cX),add(scale(d(2*p+2-k,Y,cY+1),p-k+1),d(2*p+1-k,Y,cY+1),-(p-k))))
 return a
def G(p,X,cX,Y,cY):
 a=[Q(0)]
 for k in range(p+1):a=add(a,mul(d(k,X,cX),d(2*p+1-k,Y,cY+1)))
 return a
def full(p,A,H,Gw,de,U,omitted=None,wrong_shift=False):
 a=[Q(0)]
 for label,R,sgn in [('empty',0,1),('H',H,-1),('G',Gw,-1),('HG',H+Gw,1)]:
  if label==omitted:continue
  if U>R:a=add(a,F(p,A+R,1,U-R,-1),sgn)
  if U>de+R and omitted!='reflection':
   sh=1 if wrong_shift else 2
   a=add(a,F(p,A+de+R,sh,U-de-R,-sh),-sgn)
 return a
def at(a,t):return sum(v*t**i for i,v in enumerate(a))
def direct(p,A,H,Gw,de,U,t,omit_endpoint=False):
 a=0
 for q in range(H*t-int(omit_endpoint)):
  for r in range(Gw*t):
   Y=U*t-1-q-r
   if Y>=0:a+=comb(A*t+1+q+r+p,p)*comb(Y+p,p)
   Y=(U-de)*t-2-q-r
   if Y>=0:a-=comb((A+de)*t+2+q+r+p,p)*comb(Y+p,p)
 return a

def vec(a,degree):return [str(a[i] if i<len(a) else 0) for i in range(degree+1)]
start=time.time();out=[]
for p in range(1,5):
 degree=2*p+2
 # At U=H+G the last q endpoint is this complete unweighted convolution
 # minus its last r endpoint, with no reflected term in the actual support.
 A,H,Gw,de,U=1,2,3,8,5
 correct=full(p,A,H,Gw,de,U)
 endpoint=add(G(p,A+H,0,Gw,0),d(p,A+H+Gw,1),-1)
 mutant=add(correct,endpoint,-1)
 assert endpoint!=[0]
 for t in range(7):
  assert at(correct,t)==direct(p,A,H,Gw,de,U,t)
  assert at(mutant,t)==direct(p,A,H,Gw,de,U,t,omit_endpoint=True)
 out.append({'name':'omitted-last-q-endpoint','p':p,'parameters':[A,H,Gw,de,U],'complete_correct':vec(correct,degree),'complete_mutant':vec(mutant,degree),'complete_difference':vec(add(mutant,correct,-1),degree)})
 # A pair strictly beyond its wall is retained solely as an omission control.
 A,H,Gw,de,U=1,2,3,20,6
 correct=full(p,A,H,Gw,de,U);mutant=full(p,A,H,Gw,de,U,omitted='HG')
 assert correct!=mutant
 for t in range(7):assert at(correct,t)==direct(p,A,H,Gw,de,U,t)
 out.append({'name':'omitted-pair-after-birth-control-only','p':p,'parameters':[A,H,Gw,de,U],'complete_correct':vec(correct,degree),'complete_mutant':vec(mutant,degree),'complete_difference':vec(add(mutant,correct,-1),degree)})
 # True zero continuation of each complete shifted birth, all coefficients.
 for shift in (1,2):
  zero=F(p,7,shift,0,-shift);assert zero==[0]
  out.append({'name':'full-born-continuation-zero','p':p,'shift':shift,'complete_coefficients':vec(zero,degree)})
result={'status':'PASS','coefficient_order':'ordinary t degrees from zero through 2p+2, including every zero slot','parameter_order':['A','H','G','delta','U'],'records':out,'note':'The pair-after-birth records test a deliberately wrong omission; they do not extend the proof domain or assert a new original.','seconds':time.time()-start}
(OUT/'FULL-ENDPOINT-PAIR-CONTROLS-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(out),'seconds':result['seconds']}),flush=True)
