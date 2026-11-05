from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
import json,time,hashlib
import sys
OUT=Path(sys.argv[1]).resolve()
N=4; zero=(0,)*N

def add(a,b,scale=1):
 c=dict(a)
 for m,v in b.items():
  c[m]=c.get(m,0)+scale*v
  if not c[m]:del c[m]
 return c

def mul(a,b):
 c={}
 for m,v in a.items():
  for n,w in b.items():
   q=tuple(x+y for x,y in zip(m,n));c[q]=c.get(q,0)+v*w
 return {q:v for q,v in c.items() if v}

def scale(a,v):return {m:c*v for m,c in a.items() if c*v}
def linear(vals,const=0):
 p={zero:Q(const)} if const else {}
 for i,v in enumerate(vals):
  if v:p[tuple(int(k==i) for k in range(N))]=Q(v)
 return p

def rising(vals,const,n):
 p={zero:Q(1)}
 for k in range(n):p=scale(mul(p,linear(vals,const+k)),Q(1,k+1))
 return p

def F(p,X,cx,Y,cy):
 out={}
 for k in range(p+1):
  r=p-k
  out=add(out,mul(rising(X,cx,k),add(scale(rising(Y,cy+1,2*p+2-k),r+1),rising(Y,cy+1,2*p+1-k),-r)))
 return out

def field(p,kind):
 A=(1,0,0,0);U=(0,1,1,1);AH=(1,1,1,0);AG=(1,1,0,1);x=(0,0,1,0);y=(0,0,0,1)
 full=add(F(p,A,1,U,-1),F(p,AH,1,y,-1),-1)
 return add(full,F(p,AG,1 if kind=='HH' else 2,x,-1 if kind=='HH' else -2),-1)

start=time.time();records=[]
for p in range(1,8):
 for kind in ('HH','HD'):
  f=field(p,kind);negative=[(m,str(c)) for m,c in f.items() if c<0]
  record={'p':p,'kind':kind,'variables':['A','e','x','y'],'coefficients':[[list(m),str(v)] for m,v in sorted(f.items())],'negative':[[list(m),v] for m,v in negative],'degree':max(map(sum,f),default=0)}
  name=f'field-{kind}-p{p}.json';(OUT/name).write_text(json.dumps(record,indent=2)+'\n')
  brief={'p':p,'kind':kind,'terms':len(f),'negative_count':len(negative),'first_negatives':negative[:5],'degree':record['degree'],'path':name,'sha256':hashlib.sha256((OUT/name).read_bytes()).hexdigest()};records.append(brief);print(json.dumps(brief),flush=True)
(OUT/'FIELDS-SUMMARY-v1.json').write_text(json.dumps({'records':records,'seconds':time.time()-start},indent=2)+'\n')
