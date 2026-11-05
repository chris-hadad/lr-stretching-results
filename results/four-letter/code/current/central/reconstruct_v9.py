"""Independent A89 reconstruction. Source JSON is arithmetic data only; no provider code imported."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import ast, json, pathlib, hashlib, itertools, time, sys
from fractions import Fraction
from functools import lru_cache
from sage.all import QQ, PolynomialRing, binomial, prod
import argparse
_parser=argparse.ArgumentParser();_parser.add_argument('--data',type=pathlib.Path,required=True);_parser.add_argument('--output',type=pathlib.Path,required=True);_args=_parser.parse_args()
SRC=_args.data.resolve()
OUT=_args.output.resolve()
EXPECTED_PINS=json.loads((SRC/'SOURCE-PINS.json').read_text())
assert len(EXPECTED_PINS)==79
OUT.mkdir(exist_ok=False)
P=PolynomialRing(QQ,'m');m=P.gen();K=P.fraction_field()
R=PolynomialRing(K,names=('H1','H2','H3','H12','H22','H32','TP','TN')); hg=R.gens()
W=PolynomialRing(R,names=('X','Y'));X,Y=W.gens();S=X+Y;D=Y
pins={};counts={};start=time.monotonic()
def read(path):
 p=SRC/path;b=p.read_bytes();observed={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};assert observed==EXPECTED_PINS[path],path;pins[path]=observed;return json.loads(b)
def write(name,obj):
 (OUT/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def log(s):print(s,flush=True)
@lru_cache(None)
def rf(s):
 tree=ast.parse(str(s),mode='eval')
 def rec(n):
  if isinstance(n,ast.Expression):return rec(n.body)
  if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)):return K(QQ(Fraction(str(n.value))))
  if isinstance(n,ast.Name) and n.id=='m':return K(m)
  if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):return rec(n.operand)*(1 if isinstance(n.op,ast.UAdd) else -1)
  if isinstance(n,ast.BinOp):
   a,b=rec(n.left),rec(n.right)
   if isinstance(n.op,ast.Add):return a+b
   if isinstance(n.op,ast.Sub):return a-b
   if isinstance(n.op,ast.Mult):return a*b
   if isinstance(n.op,ast.Div):return a/b
   if isinstance(n.op,ast.Pow) and b in QQ and b.denominator()==1 and abs(int(b))<=100:return a**int(b)
  raise ValueError(('unsafe/nonarithmetic JSON expression',ast.dump(n)))
 return rec(tree)
def harmonic_data(d):
 assert d.get('basis',list(R.variable_names()))==list(R.variable_names())
 assert len({tuple(v['exponents']) for v in d['terms']})==len(d['terms'])
 return R({tuple(v['exponents']):rf(v['coefficient']) for v in d['terms']})
def field(d):return W({tuple(map(int,k.split(','))):harmonic_data(v) for k,v in d.items()})
def slots(d):return W({tuple(v['powers']):R(QQ(v['coefficient'])) for v in d})
def trunc(p,n):return p.parent()({e:c for e,c in p.dict().items() if sum(e)<=n})
def homogeneous(p,n):return p.parent()({e:c for e,c in p.dict().items() if sum(e)==n})
def choose_poly(v,k,n=3):
 ans=v.parent().one()
 for j in range(k):ans=trunc(ans*(v-j),n)/(j+1)
 return ans

def organizer():
 rows=[]
 for th in range(2):
  for f,k in [(0,0),(0,1),(0,2),(1,0),(1,1)]:
   ls=[(f,1+f,f)]+[(1,1,1)]*k
   for choices in itertools.product(range(4),repeat=k+1):
    a,b,c=K(4+2*k),K(2*m+2),K(m+1);al=[1,1+th,-1];be=[3-f-k,3-f-k,-f-k];prefs=[];sign=(-1)**(f+k)
    for l,ch in zip(ls,choices):
     if ch in (0,1):a-=1;c-=1
     if ch==1:b-=1;prefs.append(list(l))
     if ch==2:c-=1;b-=1;al[2]-=1;sign*=-1
     if ch==3:
      b-=2
      for i in range(3):al[i]-=l[i]
      al[2]-=2
    empty=al[0]<=0 and al[1]<=0 and al[2]<0
    row=dict(threshold=th,distinguished_cap=f,ordinary_caps=k,choices=list(choices),sign=sign,multiplicity=K(1 if k==0 else m-1 if k==1 else (m-1)*(m-2)/2),prefactors=prefs,empty=empty,raw=dict(a=a,b=b,c=c,alpha=al,beta=be))
    if not empty:
     swap=any(be[i]-al[i]<0 for i in range(2))
     aa,bb,aaa,bbb=(b,a,be,al) if swap else (a,b,al,be)
     assert all(z>=0 for z in aaa[:2]) and all(bbb[i]-aaa[i]>=0 for i in range(2))
     for val in [aa,bb,c,aaa[2]+aa+c-1,bbb[2]-aaa[2]+bb-1]:
      assert val.denominator()==1 and val.numerator().degree()<=1
      assert val(3)>=0 and val.numerator()[1]>=0
     assert min(aa(3),bb(3),c(3))>0
     row['orientation']=dict(a=aa,b=bb,c=c,alpha=aaa,beta=bbb,r=-aaa[2],q=-bbb[2],swap=swap)
    rows.append(row)
 assert len(rows)==208 and sum(r['empty'] for r in rows)==56 and sum(r.get('orientation',{}).get('swap',False) for r in rows)==36
 return rows

def compare_row(a,b):
 for key in ('threshold','distinguished_cap','ordinary_caps','choices','sign','prefactors','empty'):assert a[key]==b[key],(key,a,b)
 assert a['multiplicity']==rf(b['multiplicity'])
 for part in ['raw']+([] if a['empty'] else ['orientation']):
  for key,value in a[part].items():assert value==(rf(b[part][key]) if key in ('a','b','c') else b[part][key]),(part,key,a,b)

def kernel_finite(layout,mi,inverse=False):
 a,b,c,r,q=layout;a,b,c=[int(v(mi)) for v in (a,b,c)]
 A,B=X,Y;ans=W.zero()
 for j in range(b):
  right=choose_poly(A+a+c-r-1,a+c+j-1)
  if inverse:left=choose_poly(B+b-1-j-q,b-1-j);fac=(-1)**j*binomial(c+j-1,j)
  else:left=choose_poly(B-A+b-1+r-q,b-1-j);fac=binomial(a+j-1,j)
  ans+=fac*trunc(left*right,3)
 assert ans[0,0]==0
 return ans

def rowpoly(row,jet):
 if row['empty']:return W.zero()
 o=row['orientation'];a=o['alpha'];b=o['beta'];p=W.one()
 for u,v,w in row['prefactors']:p=trunc(p*(u*X+v*Y+w),3)
 return trunc(row['sign']*R(row['multiplicity'])*p*jet(a[0]*X+a[1]*Y,b[0]*X+b[1]*Y),3)

def shell_finite(mi):
 vv={}
 for r in (1,2,3):
  n=3*mi+r
  def single(g):return sum((trunc(choose_poly(S+g,g-1-i)*choose_poly(2*S+n-g-1,n-g+i),3) for i in range(g)),W.zero())
  def pair(g,h):return sum((trunc(choose_poly(S+g,g-1-i)*choose_poly(S+h,h-1-j)*choose_poly(S+n-g-h-1,n-g-h+i+j+1),3) for i in range(g) for j in range(h)),W.zero())
  vv[r]=choose_poly(3*S+n-1,n-1)-(mi-1)*single(3)-single(r)+binomial(mi-1,2)*pair(3,3)+(mi-1)*pair(3,r)
 return trunc(vv[3]+D*vv[2]+D*(D+1)*vv[1]/2,3)

def finite_bridge(rows):
 summaries=[]
 for mi in range(3,11):
  bridge=read(f'UNIT11/DATA/FINITE-BRIDGE/m{mi:02d}.json');assert len(bridge['all_208_rows'])==208;cache={};mom=[W.zero(),W.zero()]
  for i,row in enumerate(rows):
   if row['empty']:p=W.zero()
   else:
    o=row['orientation'];key=tuple(o[k] for k in ['a','b','c','r','q'])
    if key not in cache:
     a=kernel_finite(key,mi);b=kernel_finite(key,mi,True);assert a==b;cache[key]=a
    rr=dict(row,multiplicity=QQ(row['multiplicity'](mi)));p=rowpoly(rr,cache[key])
   assert p==slots(bridge['all_208_rows'][i]['full_selected_slots']),(mi,i,'finite row')
   mom[row['threshold']]+=p
  q=shell_finite(mi);b=trunc((1+3*S+QQ(5)/3*D)*q-3*mom[0]-mom[1],3);h=trunc(-b.derivative(X)+b.derivative(Y)-2*q,2)
  for name,val in [('Q',q),('M_S',mom[0]),('M_SD',mom[1]),('B',b),('H',h)]:assert val==slots(bridge['full_fields_through_selected_degrees'][name]),(mi,name)
  for e,target in [((0,0),QQ(27187)/39366),((1,0),2),((0,1),2),((2,0),4),((1,1),8),((0,2),4)]:assert h[e]>=target
  summary={'m':mi,'layouts':len(cache),'signed_rows':208,'H':{str(e):str(c) for e,c in h.dict().items()}}
  summaries.append(summary);write(f'finite-m{mi:02d}.json',summary);log(f'finite m={mi}: all 208 rows and complete fields agree')
 counts['finite_signed_rows']=208*8;counts['finite_kernel_identities']=65*8*2
 return summaries

def symbolic_join(rows):
 kernels={}
 for i in range(1,66):
  d=read(f'UNIT11/DATA/MASTER-KERNELS/kernel-{i:03d}.json');a,b,c,r,q=d['layout'];key=(rf(a),rf(b),rf(c),int(r),int(q));co={k:harmonic_data(v) for k,v in d['coefficients'].items()}
  kernels[key]=sum((W(co[k])*m0 for k,m0 in [('f',X),('g',X**2),('h',X*Y),('u',X**3),('v',X**2*Y),('w',X*Y**2)]),W.zero())
 actualkeys={tuple(r['orientation'][k] for k in ['a','b','c','r','q']) for r in rows if not r['empty']};assert actualkeys==set(kernels)
 signed=read('UNIT11/DATA/ALL-SIGNED-CUBIC-OCCURRENCES.json');assert len(signed['rows'])==208;mom=[W.zero(),W.zero()]
 for i,row in enumerate(rows):
  compare_row(row,signed['rows'][i]['row'])
  p=W.zero() if row['empty'] else rowpoly(row,kernels[tuple(row['orientation'][k] for k in ['a','b','c','r','q'])])
  assert p==field(signed['rows'][i]['full_selected_coefficients']),(i,'symbolic row')
  mom[row['threshold']]+=p
 d=read('UNIT11/DATA/ENTIRE-CENTRAL-CUBIC-FIELD.json');assert mom[0]==field(d['M_S']) and mom[1]==field(d['M_SD'])
 v={int(k):harmonic_data(x) for k,x in d['V_linear'].items()};w={int(k):harmonic_data(x) for k,x in d['V_quadratic'].items()};G=v[2]+v[1]/2
 shell=(w[2]+w[1]/2-w[3]/3+3*G)*S**2+(v[1]+3+QQ(4)/3*G)*S*D+QQ(3)/2*D**2
 assert shell==field(d['whole_shell_part_degree2'])
 n=homogeneous(3*mom[0]+mom[1],3);h=shell+n.derivative(X)-n.derivative(Y);assert h==field(d['whole_width_degree2_two_masters'])
 A=hg[2]-hg[0]+K(2)/(3*m);B=hg[5]-hg[3]+K(8)/(9*m**2)
 tn=K(2)/(3*m)*hg[1]-(A*A-B)/2-A/(3*m)-hg[6]
 red=W({e:c(*hg[:7],tn) for e,c in h.dict().items()});assert red==field(d['whole_width_degree2_one_master'])
 counts['symbolic_signed_rows']=208;counts['kernel_layouts']=65
 log('symbolic complete 208-row assembly and two-master reduction agree')
 return kernels,d,red

def reverse_cert(cert,shift):
 ns=list(map(QQ,cert['numerator_ascending']));ds=list(map(QQ,cert['denominator_ascending']));assert all(x>=0 for x in ns+ds) and ds[0]>0
 n=P(ns)(m-shift);d=P(ds)(m-shift);val=K(n)/d
 if 'rational' in cert:assert val==rf(cert['rational'])
 return val,len(ns)+len(ds)

def certificate(red):
 d=read('UNIT11/DATA/CENTRAL-CUBIC-SIGN-v1.json');T,db,eb,jb,ab,bb=hg[:6];H0=sum(QQ(1)/i for i in range(1,31));J0=sum(QQ(1)/i**2 for i in range(1,31));H=H0+T;delta=QQ(5)/12*db;eps=QQ(3)/4*eb;J=J0+(QQ(5)/3-J0)*jb
 sub=[H-delta-eps,H-delta,H,J-ab/(6*m)-bb/(2*m),J-ab/(6*m),J,(H-delta)*(delta+eps+K(2)/(3*m)),R.zero()]
 total=0;ns=0
 for key,part in d['fields'].items():
  e=ast.literal_eval(key);original=red[e];assert original==harmonic_data(part['entire_target'])
  neg,n=reverse_cert(part['negative_master_certificate'],10);assert R(neg)==-original.monomial_coefficient(hg[6]);assert neg!=0
  lower=original(*sub)-QQ(part['target']);assert lower==harmonic_data(part['substituted_complete_lower_residual'])
  rebuilt=R.zero();seen=set()
  for row in part['rows']:
   idx=tuple(row['bernstein_index']);tr=int(row['T_degree']);assert (tr,idx) not in seen;seen.add((tr,idx));val,n=reverse_cert(row,10);ns+=n;basis=T**tr
   for z,deg,k in zip(hg[1:6],[2,2,1,1,1],idx):basis*=binomial(deg,k)*z**k*(1-z)**(deg-k)
   rebuilt+=val*basis;total+=1
  assert seen==set(itertools.product(range(3),itertools.product(range(3),range(3),range(2),range(2),range(2))))
  assert rebuilt==lower,(key,'Bernstein reconstruction')
  log(f'Bernstein {key}: all 216 rows reverse exactly')
 assert total==648 and ns==18720
 counts['Bernstein_rows']=total;counts['Bernstein_scalar_coefficients']=ns
 bound=read('UNIT11/DATA/COMPLETE-SHELL-DERIVATIVE-LINEAR-BOUND.json');write('shell-bound-schema.json',bound)


# Independent finite-sum reduction over Q(m), written from the displayed identities.
Jring=PolynomialRing(K,'j');j=Jring.gen();JF=Jring.fraction_field()
def affine(x):
 x=K(x);assert x.denominator()==1 and x.numerator().degree()<=1,x
 return int(x.numerator()[1]),int(x.numerator()[0])
@lru_cache(None)
def H(n,p=1):
 a,b=affine(n)
 if a==0:
  assert b>=0,(n,p)
  return R(sum(QQ(1)/i**p for i in range(1,b+1)))
 assert a in (1,2,3),(n,p)
 val=hg[a-1+(3 if p==2 else 0)]
 if b>=0:val+=sum((K(1)/(a*m+i)**p for i in range(1,b+1)),K.zero())
 else:val-=sum((K(1)/(a*m+i)**p for i in range(b+1,1)),K.zero())
 return val

def positive_aff(x):
 a,b=affine(x);return a>=0 and (a*10+b)>0

def recip_sum(z,p,lo,hi):
 if hi-lo in QQ:
  nn=int(hi-lo);assert nn>=-1
  return R(sum((K(1)/(lo+i+z)**p for i in range(nn+1)),K.zero()))
 assert positive_aff(hi-lo+1)
 if positive_aff(lo+z) and positive_aff(hi+z):return H(hi+z,p)-H(lo+z-1,p)
 assert positive_aff(-lo-z) and positive_aff(-hi-z),(z,p,lo,hi)
 return (-1)**p*(H(-lo-z,p)-H(-hi-z-1,p))

def partials(rat):
 rat=JF(rat);num,den=rat.numerator(),rat.denominator();quo,rem=num.quo_rem(den);assert quo==0,rat
 ans=[]
 for factor,order in den.factor():
  assert factor.degree()==1,(rat,factor)
  pole=-factor[0]/factor[1];g=rat*(j-pole)**order
  for k in range(order,0,-1):
   h=g
   for n in range(order-k):h=h.derivative()
   coef=h(pole)/prod(range(1,order-k+1))
   if coef:ans.append((K(coef),K(-pole),k))
 assert sum((JF(c)/(j+z)**k for c,z,k in ans),JF.zero())==rat
 return ans
@lru_cache(None)
def sumrat(rat,lo,hi):
 rat=JF(rat);lo=K(lo);hi=K(hi)
 if hi-lo in QQ:
  return R(sum((rat(lo+i) for i in range(int(hi-lo)+1)),K.zero()))
 return sum((c*recip_sum(z,k,lo,hi) for c,z,k in partials(rat)),R.zero())

def Tshift(L,z):
 la,lb=affine(L);za,zb=affine(z)
 if la==0:
  return sum((H(i)/(i+z) for i in range(lb)),R.zero())
 if za==-2:
  assert la==2 and zb+lb<=0,(L,z)
  val=-(H(L)**2-H(L,2));z0=-L
  for ii in range(zb+lb,0):
   zz=z0+ii
   val-=H(L)/(L+zz)-(H(L)-recip_sum(zz,1,K(1),L))/zz
  return val
 assert la==2 and za in (1,-3),(L,z)
 z0=za*m;val=hg[6 if za==1 else 7]
 def step(zz):return H(2*m)/(2*m+zz)-(H(2*m)-recip_sum(zz,1,K(1),K(2*m)))/zz
 if zb>0:val+=sum((step(z0+i) for i in range(zb)),R.zero())
 elif zb<0:val-=sum((step(z0+i) for i in range(zb,0)),R.zero())
 if lb>0:val+=sum((H(2*m+i)/(2*m+i+z) for i in range(lb)),R.zero())
 elif lb<0:val-=sum((H(2*m+i)/(2*m+i+z) for i in range(lb,0)),R.zero())
 return val

def weighted_pole(z,lo,hi):
 if hi-lo in QQ:return sum((H(lo+i)/(lo+i+z) for i in range(int(hi-lo)+1)),R.zero())
 za,zb=affine(z)
 if za==0:
  assert positive_aff(lo+z) and positive_aff(hi+z),(z,lo,hi)
  ans=(H(hi+z)**2+H(hi+z,2)-H(lo+z-1)**2-H(lo+z-1,2))/2
  if zb>0:
   for k in range(1,zb+1):ans-=sumrat(JF(1)/((j+z)*(j+k)),lo,hi)
  elif zb<0:
   for k in range(zb+1,1):ans+=sumrat(JF(1)/((j+z)*(j+k)),lo,hi)
  return ans
 return Tshift(hi+1,z)-Tshift(lo,z)
@lru_cache(None)
def sumH(rat,lo,hi,slope=1,offset=0):
 # Change summation variable to the actual harmonic index before partial fractions.
 lo=K(lo);hi=K(hi);offset=K(offset);rat=JF(rat)
 if slope==1:rat=JF(rat(j-offset));lo+=offset;hi+=offset
 else:rat=JF(rat(offset-j));lo,hi=offset-hi,offset-lo
 if hi-lo in QQ:return sum((H(lo+i)*rat(lo+i) for i in range(int(hi-lo)+1)),R.zero())
 ans=R.zero()
 for c,z,k in partials(rat):
  assert k==1,('unexpected harmonic double pole',rat,z,k)
  ans+=c*weighted_pole(z,lo,hi)
 return ans

def rise(x,n):return prod(x+i for i in range(n))
def beta(x,n):return K(prod(range(1,n)))/rise(x,n)

def kernel_derived(key):
 a,b,c,r,q=key
 if b in QQ:
  b=int(b);L=b-1+r-q;C=a+c-r-1
  f=g=h=u=v=w=R.zero()
  Z=PolynomialRing(QQ,'z').gen()
  for jj in range(b):
   # Direct left falling product, not harmonic endpoint shortcuts.
   lp=Z.parent()(prod(Z+L-i for i in range(b-1-jj))/prod(range(1,b-jj)))
   l0,l1,l2=[lp[i] for i in range(3)]
   pi=prod(a+i for i in range(jj))/prod(range(1,jj+1))*(-1)**(r+jj-1)*beta(a+c-r,r+jj)
   ell=H(C)-H(r+jj-1);ee=(ell**2-H(C,2)-H(r+jj-1,2))/2
   f+=pi*l0;g+=pi*(l0*ell-l1);h+=pi*l1
   u+=pi*(l0*ee-l1*ell+l2);v+=pi*(l1*ell-2*l2);w+=pi*l2
  return f,g,h,u,v,w
 assert a in QQ;a=int(a);N=b-1;C=a+c-r-1;eps=(-1)**(r-1)
 weight=JF(rise(c,a-r)*rise(j+1,r-1)/rise(c+j,a))
 def ell(k):return H(C)-H(r+k-1)
 def ee(k):return (ell(k)**2-H(C,2)-H(r+k-1,2))/2
 if q==0:
  # Construct the discrete antiderivative from actual residues and verify it.
  parts=partials(weight);rho={z-c:cc for cc,z,k in parts};assert all(k==1 for cc,z,k in parts)
  assert sum(rho.values())==0
  sigma=K.zero();V=JF.zero()
  for l in range(a-1):sigma+=rho.get(K(l),0);V+=sigma/(j+c+l)
  assert V-V(j+1)==weight
  f=sumrat(weight,0,N)
  g=H(C)*f-sumH(weight,0,N,1,r-1)
  h=sumH(weight,0,N,-1,N)
  u=V(0)*ee(0)-V(b)*ee(N)-H(C)*sumrat(V/(j+r-1),1,N)+sumH(V/(j+r-1),1,N,1,r-2)
  v=V(0)*ell(0)*H(N)-H(C)*sumrat(V/(N-j+1),1,N)+sumH(V/(N-j+1),1,N,1,r-2)-sumH(V/(j+r-1),1,N,-1,N)
  w=V(0)*(H(N)**2-H(N,2))/2-sumH(V/(N-j+1),1,N,-1,N)
 elif q==1:
  f=R(weight(N));g=weight(N)*ell(N);h=sumrat(weight/(N-j),0,N-1)
  u=weight(N)*ee(N);v=H(C)*h-sumH(weight/(N-j),0,N-1,1,r-1);w=sumH(weight/(N-j),0,N-1,-1,N-1)
 elif q==2:
  weight2=weight/((N-j)*(N-j-1));ss=sumrat(weight2,0,N-2)
  f=R(weight(N)-weight(N-1));g=weight(N)*ell(N)-weight(N-1)*ell(N-1);h=weight(N-1)-ss
  u=weight(N)*ee(N)-weight(N-1)*ee(N-1);v=weight(N-1)*ell(N-1)-H(C)*ss+sumH(weight2,0,N-2,1,r-1);w=ss-sumH(weight2,0,N-2,-1,N-2)
 else:raise AssertionError(q)
 return tuple(eps*val for val in (f,g,h,u,v,w))

def verify_derived_kernels(kernels):
 for i,(key,source) in enumerate(kernels.items(),1):
  vals=kernel_derived(key)
  actual=sum((W(v)*p for v,p in zip(vals,[X,X**2,X*Y,X**3,X**2*Y,X*Y**2])),W.zero())
  assert actual==source,('independent symbolic kernel mismatch',i,key,str(actual-source))
  write(f'derived-kernel-{i:03d}.json',{'layout':list(map(str,key)),'coefficients':{name:str(v) for name,v in zip(['f','g','h','u','v','w'],vals)},'match':'EXACT_Qm_HARMONIC_IDENTITY'})
  log(f'independent symbolic kernel {i}/65 matches')
 counts['independently_derived_six_coefficient_kernels']=65

def shell_symbolic(data):
 vv={}
 for r in (1,2,3):
  n=3*m+r
  def zero_binom(slope,L,h):
   first=slope*(-1)**(h-1)*beta(L+1,h)
   return first*S+first*slope*(H(L)-H(h-1))*S**2
  def single(g):
   return sum((trunc(choose_poly(S+g,g-1-i,2)*zero_binom(2,n-g-1,i+1),2) for i in range(g)),W.zero())
  def pair(g,h):
   return sum((trunc(choose_poly(S+g,g-1-i,2)*choose_poly(S+h,h-1-jj,2)*zero_binom(1,n-g-h-1,i+jj+2),2) for i in range(g) for jj in range(h)),W.zero())
  sec={'unrestricted':3*H(n-1)*S+QQ(9)/2*(H(n-1)**2-H(n-1,2))*S**2,'ordinary_single':single(3),'distinguished_single':single(r),'ordinary_pair':pair(3,3),'distinguished_pair':pair(3,r)}
  for name,p in sec.items():
   for degree in (1,2):assert p[degree,0]==harmonic_data(data['all_V_sector_coefficients'][str(r)][name][degree-1]),(r,name,degree)
  vv[r]=sec['unrestricted']-(m-1)*sec['ordinary_single']-sec['distinguished_single']+(m-1)*(m-2)/2*sec['ordinary_pair']+(m-1)*sec['distinguished_pair']
  assert vv[r][1,0]==harmonic_data(data['V_linear'][str(r)])
  assert vv[r][2,0]==harmonic_data(data['V_quadratic'][str(r)])
 G=vv[2][1,0]+vv[1][1,0]/2
 d=read('UNIT11/DATA/COMPLETE-SHELL-DERIVATIVE-LINEAR-BOUND.json');assert G==harmonic_data(d['complete_G'])
 assert G.monomial_coefficient(hg[2])==QQ(9)/2
 val,num=reverse_cert(d['residual_certificate'],3)
 h9=sum(QQ(1)/i for i in range(1,10));assert G(*[R(0),R(0),R(h9),R(0),R(0),R(0),R(0),R(0)])-4==val
 counts['independent_shell_sector_coefficients']=30
 log('all 30 shell coefficients and complete G>=4 certificate independently reconstructed')
 return vv

def master_proof():
 # Finite master relation: free-variable c-step algebra, with the convolution base derived in REPORT.
 PR=PolynomialRing(QQ,names=('n','c','A','B','Hn'));n,c,A,B,Hn=PR.gens();F=PR.fraction_field()
 rhs=F(Hn)*(1/c-1/(n+c))-(A*A-B)/2-A/(n+c)
 ap=A+1/(n+c)-1/c;bp=B+1/(n+c)**2-1/c**2
 nxt=rhs(n,c+1,ap,bp,Hn)
 # H_(n+c)-H_c = A + 1/(n+c)-1/c = ap.
 plus_step=Hn/(n+c)-(Hn-ap)/c
 neg_magnitude_step=(Hn+ap)/(n+c+1)-Hn/(c+1)
 assert nxt-rhs==plus_step-neg_magnitude_step
 samples=0
 for nn in range(1,13):
  for cc in range(1,13):
   hh=lambda k,p=1:sum(QQ(1)/i**p for i in range(1,k+1))
   a=hh(nn+cc-1)-hh(cc-1);b=hh(nn+cc-1,2)-hh(cc-1,2)
   left=sum((hh(k)*(QQ(1)/(k+cc)+QQ(1)/(k-nn-cc)) for k in range(nn)),QQ.zero())
   right=hh(nn)*(QQ(1)/cc-QQ(1)/(nn+cc))-(a*a-b)/2-a/(nn+cc)
   assert left==right;samples+=1
 write('MASTER-PROOF-CHECK.json',{'free_variable_c_step':'EXACT_IDENTITY','finite_controls':samples,'base':'finite convolution in independent REPORT; no interpolation'})
 counts['master_finite_controls']=samples
 log('master free-variable c-step and 144 finite corroborations agree')

def lower_orders(data):
 mom=3*field(data['M_S'])+field(data['M_SD'])
 n1=homogeneous(mom,1);n2=homogeneous(mom,2)
 h0=R(QQ(7)/6+(n1.derivative(X)-n1.derivative(Y))[0,0])
 v={r:harmonic_data(data['V_linear'][str(r)]) for r in (1,2,3)}
 L=QQ(9)/2+v[2]+v[1]/2-v[3]/3
 h1=L*S+3*D+n2.derivative(X)-n2.derivative(Y)
 assert h1==field(data['whole_width_degree1'])
 linear_floor=QQ(27187)/39366
 q=K(h0)-linear_floor
 nn=P(q.numerator()(m+3));dd=P(q.denominator()(m+3))
 if dd[0]<0:nn=-nn;dd=-dd
 assert all(c>=0 for c in nn.list()+dd.list()) and dd[0]>0
 write('LINEAR-RESERVE.json',{'complete_constant_field':str(h0),'floor':str(linear_floor),'numerator_ascending':list(map(str,nn.list())),'denominator_ascending':list(map(str,dd.list())),'shift':3})
 cert=read('UNIT10/DATA/CENTRAL-QUADRATIC-SIGN-CERTIFICATE.json');n=0;scalars=0
 for trial in cert['all_trials']:
  key=tuple(map(int,trial['field'].split(',')));co=h1[key]
  aa=sum((co.monomial_coefficient(z) for z in hg[:3]),K.zero());bb=co.monomial_coefficient(hg[0])+co.monomial_coefficient(hg[1]);cc=co.monomial_coefficient(hg[0]);rr=co.constant_coefficient()
  expected={'A':aa,'Bsign':bb,'Csign':cc,'residual':aa*QQ(7129)/2520-bb*QQ(5)/12-cc*QQ(3)/4+rr-2}
  for name,value in expected.items():
   old=trial[name];one={'numerator_ascending':old['numerator'],'denominator_ascending':old['denominator'],'rational':old['expression']}
   actual,sc=reverse_cert(one,3);assert actual==value,(key,name);n+=1;scalars+=sc
 assert n==8 and scalars==120
 counts['quadratic_certificate_pairs']=n;counts['quadratic_scalar_coefficients']=scalars
 log('complete linear reserve and all eight quadratic certificates reverse exactly')


def omission_controls(rows,kernels,data,red):
 # Direct complete finite field reconstruction at an existing index, with deliberate omissions.
 mi=3;cache={};mom=[W.zero(),W.zero()];pair=[W.zero(),W.zero()]
 for row in rows:
  if row['empty']:continue
  o=row['orientation'];key=tuple(o[k] for k in ['a','b','c','r','q'])
  if key not in cache:cache[key]=kernel_finite(key,mi)
  p=rowpoly(dict(row,multiplicity=QQ(row['multiplicity'](mi))),cache[key]);mom[row['threshold']]+=p
  if row['distinguished_cap']+row['ordinary_caps']==2:pair[row['threshold']]+=p
 Q=shell_finite(mi);B=trunc((1+3*S+QQ(5)/3*D)*Q-3*mom[0]-mom[1],3);fixed=trunc(-B.derivative(X)+B.derivative(Y)-2*Q,2)
 moving=trunc(-B.derivative(X)+B.derivative(Y),2)
 assert moving-fixed==trunc(2*Q,2) and homogeneous(moving-fixed,2)!=0
 lostmoment=3*pair[0]+pair[1];omitted=trunc(lostmoment.derivative(X)-lostmoment.derivative(Y),2);assert homogeneous(omitted,2)!=0
 # Both q=2 endpoint constants matter, even though the whole kernel has zero constant.
 key=next(k for k in kernels if k[4]==2 and k[0] in QQ);a,b,c,r,q=key
 aa,bb,cc=[int(x(mi)) for x in (a,b,c)];jj=bb-2
 endpoint=(-1)**jj*binomial(cc+jj-1,jj)*trunc(choose_poly(Y-1,1)*choose_poly(X+aa+cc-r-1,aa+cc+jj-1),3)
 assert endpoint!=0 and homogeneous(endpoint,3)!=0
 # A missing affine prefactor partner is detectably different in a complete signed occurrence.
 victim=next(row for row in rows if not row['empty'] and row['prefactors'] and row['prefactors'][0][:2]!=[0,0])
 vo=victim['orientation'];key=tuple(vo[k] for k in ['a','b','c','r','q']);good=rowpoly(victim,kernels[key]);badrow=dict(victim,prefactors=[[0,0,p[2]] for p in victim['prefactors']]);bad=rowpoly(badrow,kernels[key]);assert homogeneous(good-bad,3)!=0
 # Master deletion is not cancellation: its exact complete coefficients are nonzero and negative.
 masters={str(e):str(c.monomial_coefficient(hg[6])) for e,c in red.dict().items()};assert all(c.monomial_coefficient(hg[6])!=0 for c in red.dict().values())
 write('OMISSION-CONTROLS.json',{'moving_height_minus_fixed_height_degree2':str(homogeneous(moving-fixed,2)),'missing_both_pair_moments_field_degree2':str(homogeneous(omitted,2)),'q2_penultimate_endpoint_cubic':str(homogeneous(endpoint,3)),'affine_prefactor_omission_cubic_nonzero':True,'surviving_complete_master_coefficients':masters,'scope':'each deliberate omission changes the complete tested object; these are not LR negatives'})
 counts['omission_controls']=5
 log('five exact omission controls reject altered full expressions')

rows=organizer();src=read('UNIT10/DATA/COMPLETE-SYMBOLIC-SUPPORT.json')
for a,b in zip(rows,src['rows']):compare_row(a,b)
log('organizer: 208 occurrences, 56 zero, 152 live, 36 swaps')
finite_bridge(rows)
kernels,data,red=symbolic_join(rows)
certificate(red)
shell_symbolic(data)
master_proof()
verify_derived_kernels(kernels)
lower_orders(data)
omission_controls(rows,kernels,data,red)
write('SUMMARY.json',dict(status='PASS_INDEPENDENT_LOW_THREE_ARITHMETIC',counts=counts,seconds=time.monotonic()-start,remaining=['original geometry written derivation','base acceptance linkage and independent review']))
assert pins==EXPECTED_PINS, 'Incomplete 79-file arithmetic input closure'
write('SOURCE-PINS.json',pins)
