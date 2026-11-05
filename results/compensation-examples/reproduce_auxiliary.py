"""Two complete lattice counts for the auxiliary integral Ehrhart examples."""
from fractions import Fraction as Q
from math import comb
import json

def poly(k,l):return [Q(1),2*l-Q(34*k,3),40*k*k+Q(140*k*l,3),Q(400*k**3,3)+400*k*k*l,Q(4000*k**3*l,3)]
def value(p,t):return sum(x*t**i for i,x in enumerate(p))
def transformed(k,l,t,coset=0):
 K=k*t;L=l*t
 return sum(((10*K+1)**2-4*v*v)*sum((b-2*v)%5==coset for b in range(-5*L,5*L+1)) for v in range(-5*K,5*K+1))
def original(k,l,t):
 K=k*t;L=l*t;total=0
 for x in range(-2*K-L,2*K+L+1):
  for y in range(-K-2*L,K+2*L+1):
   v=2*x+y;b=-x+2*y
   if abs(v)<=5*K and abs(b)<=5*L:
    total+=(2*(5*K+v)+1)*(2*(5*K-v)+1)
 return total
def multiply(a,b):
 out=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def run():
 checks=0
 for k in (1,2,3):
  for l in (1,2,3):
   for t in range(6):
    a=original(k,l,t);b=transformed(k,l,t);c=value(poly(k,l),t)
    if not a==b==c:raise ValueError('complete lattice count disagreement')
    checks+=1
 base=poly(1,1);seven=multiply(base,[1,6,12,8])
 if base!=list(map(Q,['1','-28/3','260/3','1600/3','4000/3'])):raise ValueError('Z4 polynomial differs')
 if seven!=list(map(Q,['1','-10/3','128/3','2848/3','16496/3','45280/3','60800/3','32000/3'])):raise ValueError('Z7 polynomial differs')
 for t in range(6):
  if transformed(1,1,t,1)==original(1,1,t):raise ValueError('wrong-coset control failed')
  K=t;larger=sum(((10*K+1)**2-4*v*v)*(10*t+1) for v in range(-5*K,5*K+1))
  if Q(larger,5)==original(1,1,t):raise ValueError('index-only control failed')
 if value(poly(1,6),1)<=0 or poly(1,6)[1]<=0:raise ValueError('positive control failed')
 return {'status':'PASS','two_model_counts':checks,'dimension_four_coefficients':list(map(str,base)),'dimension_seven_coefficients':list(map(str,seven)),'counts_at_one':[int(value(base,1)),int(value(seven,1))],'wrong_coset_and_index_only_refused':True,'LR_identification':False}
if __name__=='__main__':print(json.dumps(run(),indent=2))
