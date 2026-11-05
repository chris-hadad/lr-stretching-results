if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import json
import sys
ROOT=Path(sys.argv[1]).resolve()
@lru_cache(None)
def rising(n):
 c=[Q(1)]
 for j in range(n):
  z=[Q(0)]*(len(c)+1)
  for k,v in enumerate(c):z[k]+=v*j/(j+1);z[k+1]+=v/(j+1)
  c=z
 return tuple(c)
def add_term(out,l,i,j,c):
 if not c:return
 for a,u in enumerate(rising(l)):
  for b,v in enumerate(rising(i)):
   for d,w in enumerate(rising(j)):
    if u*v*w:out[a,b,d]=out.get((a,b,d),Q(0))+c*u*v*w

def enc(p):return [[*k,str(v)] for k,v in sorted(p.items()) if v]
def alpha(r,ep,l,i,j):return r+1-max(r-ep[0]-l-j+1,0)-max(r-ep[1]-l-i+1,0)
fields=[];budgets=[]
for n in range(2,7):
 for r in range(n+1):
  D=n+r+1;T=D-1
  for ep in ((1,1),(1,0)):
   p={};f={};top={};low={};neg=0
   for sig in range(D+1):
    for l in range(sig+1):
     for i in range(sig-l+1):
      j=sig-l-i;al=alpha(r,ep,l,i,j)
      if sig==D:add_term(p,l,i,j,al)
      if sig==D-1:add_term(p,l,i,j,1-al)
      if sig==T:
       add_term(f,l,i,j,al);add_term(top,l,i,j,al)
      elif sig<T:
       q=D-sig;c=Q(q-al,q*(q-1));add_term(f,l,i,j,c)
       if c<0:neg+=1
       if q>=r+1:add_term(low,l,i,j,c)
   assert all(v>=0 for v in f.values()),(n,r,ep)
   S=sum((Q(T*(r+1-q),(D-q)*(r+1)*q*(q-1)) for q in range(2,r+1)),Q(0))
   assert S<1
   # The proof's complete polynomial remainder is nonnegative.
   remainder=dict(f)
   for k,v in top.items():remainder[k]=remainder.get(k,Q(0))-(1-S)*v
   for k,v in low.items():remainder[k]=remainder.get(k,Q(0))-v
   assert all(v>=0 for v in remainder.values()),(n,r,ep,'payment remainder')
   fields.append({'n':n,'r':r,'epsilon':ep,'primitive':enc(p),'derivative':enc(f),'terminal':enc(top),'retained_low':enc(low),'payment_remainder':enc(remainder),'negative_rising_weights':neg})
   budgets.append({'n':n,'r':r,'epsilon':ep,'S':str(S),'retained_terminal_fraction':str(1-S)})
(ROOT/'SECONDARY-FULL-FIELDS-v1.json').write_text(json.dumps({'schema':'a86-independent-total-layer-fields/v1','method':'complete rising-addition weights expanded by independent univariate arrays','fields':fields,'budgets':budgets},sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps({'fields':len(fields),'negative_rising_weights':sum(f['negative_rising_weights'] for f in fields),'all_complete_derivatives_and_payment_remainders_nonnegative':True}))
