"""A85 complete connected reconstruction. No SOURCE programs/arrays imported.
Generic sparse arithmetic copied from the inspected accepted A84 helper.
All result files are create-exclusive; each run has its own identity.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as F
from itertools import product as cartesian
from math import comb, factorial
from pathlib import Path
import argparse, datetime, hashlib, json, time
from exact_polynomial_v1 import Poly, X, Y, Z, product, rising, falling, choose_polynomial as binpoly, self_check

def put(path,data):
    with path.open('x') as f:json.dump(data,f,indent=2);f.write('\n')
def encode(P):return [[*e,str(c)] for e,c in sorted(P.terms.items())]
def decode(rows):return Poly({tuple(row[:3]):F(row[3]) for row in rows})
def affine(v):return v[0]+v[1]*X+v[2]*Y
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def deriv(P,i):
    out={}
    for e,c in P.terms.items():
        if e[i]:
            q=list(e);q[i]-=1;out[tuple(q)]=c*e[i]
    return Poly(out)
def layouts():
    rows=[]
    for moment in (0,1):
        for l in (0,1):
            for k in range(3-l):
                params=[(0,0,1) if l==0 else (1,1,2)]+[(1,1,1)]*k
                for choices in cartesian(range(4),repeat=k+1):
                    a,b,c=4+2*k,2*3+2,3+1
                    alpha=(-1,1,1+moment);beta=(-k-l,3-k-l,3-k-l)
                    pref=[];sign=(-1)**(k+l)
                    for ell,ch in zip(params,choices):
                        if ch==0:a-=1;c-=1
                        elif ch==1:a-=1;b-=1;c-=1;pref.append(ell)
                        elif ch==2:b-=1;c-=1;alpha=sub(alpha,(1,0,0));sign=-sign
                        else:b-=2;alpha=sub(alpha,(ell[0]+2,ell[1],ell[2]))
                    row=dict(id=len(rows),moment=moment,k=k,l=l,choices=choices,pref=pref,sign=sign,raw_alpha=alpha,raw_beta=beta,raw_abc=(a,b,c))
                    if alpha[0]<0 and alpha[1]<=0 and alpha[2]<=0:
                        row['empty']=True;rows.append(row);continue
                    diff=sub(beta,alpha);swapped=False
                    if not (min(alpha[1:])>=0 and min(diff[1:])>=0):
                        alpha,beta=beta,alpha;a,b=b,a;swapped=True;diff=sub(beta,alpha)
                    slopes=(2,0,1) if swapped else (0,2,1)
                    assert min(alpha[1:])>=0 and min(diff[1:])>=0
                    assert min(a,b,c)>0 and alpha[0]+a+c-1>=0 and diff[0]+b-1>=0
                    assert 1<=-alpha[0]<=6 and -2<=diff[0]<=4
                    assert max(beta[1:])<=3 and alpha[0]<0 and beta[0]<=0
                    assert a+b+c-2+len(pref)<=12
                    row.update(empty=False,alpha=alpha,beta=beta,abc=(a,b,c),slopes=slopes,swapped=swapped)
                    rows.append(row)
    assert len(rows)==208 and sum(r['empty'] for r in rows)==56
    assert sum(r.get('swapped',False) for r in rows)==36
    return rows

def kernel(row,m,version):
    a,b,c=[v+s*(m-3) for v,s in zip(row['abc'],row['slopes'])]
    A=affine(row['alpha']);B=affine(row['beta'])
    if version=='forward':
        return sum(binpoly(B-A+b-1,b-1-j)*comb(a+j-1,j)*binpoly(A+a+c-1,a+c+j-1) for j in range(b))
    if version=='inverse':
        return sum((-1)**j*comb(c+j-1,j)*binpoly(B+b-1-j,b-1-j)*binpoly(A+a+c-1,a+c+j-1) for j in range(b))
    assert version=='lift'
    M=a+b+c-2
    return sum(binpoly(B-A+ell-1,ell)*sum(comb(a-1,k)*comb(b-ell-1,k)*binpoly(A+M-ell-k,M-ell) for k in range(min(a-1,b-ell-1)+1)) for ell in range(b))

def finite_moment(rows,m,version):
    out=[Poly(),Poly()]
    for row in rows:
        if row['empty']:continue
        p=product(affine(t) for t in row['pref'])*row['sign']*comb(m-1,row['k'])
        out[row['moment']]+=p*kernel(row,m,version)
    return out

def mixed(m,r,S):
    N=3*m+r
    single=lambda g:sum(binpoly(S+g,g-1-j)*binpoly(2*S+N-g-1,N-g+j) for j in range(g))
    pair=lambda g,h:sum(binpoly(S+g,g-1-j)*binpoly(S+h,h-1-k)*binpoly(S+N-g-h-1,N-g-h+1+j+k) for j in range(g) for k in range(h))
    return binpoly(3*S+N-1,N-1)-(m-1)*single(3)-single(r)+comb(m-1,2)*pair(3,3)+(m-1)*pair(3,r)

def direct_kernel(a,b,c,alpha,beta):
    if min(alpha,beta)<0:return 0
    return sum(comb(alpha-j+a-1,a-1)*comb(beta-j+b-1,b-1)*comb(j+c-1,c-1) for j in range(min(alpha,beta)+1))
def direct_moments(m,S,D):
    # Auxiliary exact shell convolution, not an LR/table/backend call.
    state={(0,0):1}
    groups=[[(i,j,1) for i in range(3*S+D+1) for j in [i]],[(i,0,i+1) for i in range(3*S+D+1)]]
    groups += [[(b+c+e,b,1) for b in range(S+D+1) for c in range(S+D-b+1) for e in range(S+D-b-c+1) if D<=b+c+e]]
    groups += [[(b+c+e,b,1) for b in range(S+1) for c in range(S-b+1) for e in range(S-b-c+1)]]*(m-1)
    for group in groups:
        new={}
        for (total,b),value in state.items():
            for t,z,w in group:
                if total+t<=3*S+D:new[total+t,b+z]=new.get((total+t,b+z),0)+value*w
        state=new
    return [sum(value*max(a-b,0) for (total,b),value in state.items() if total==3*S+D) for a in (S,S+D)]

# Univariate exact rational functions of m, implemented separately from Poly.
def trim(a):
    a=list(map(F,a))
    while len(a)>1 and not a[-1]:a.pop()
    return tuple(a)
def ua(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def um(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return trim(out)
def ud(a,b):
    a=list(trim(a));b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
    while any(a) and len(a)>=len(b):
        i=len(a)-len(b);v=a[-1]/b[-1];q[i]=v
        for j,c in enumerate(b):a[i+j]-=v*c
        a=list(trim(a))
    return trim(q),trim(a)
def ugcd(a,b):
    while any(b):a,b=b,ud(a,b)[1]
    return tuple(c/a[-1] for c in a)
class RF:
    def __init__(self,n=0,d=1):
        if isinstance(n,RF):self.n,self.d=n.n,n.d;return
        n=trim(n if isinstance(n,(list,tuple)) else [n]);d=trim(d if isinstance(d,(list,tuple)) else [d]);assert any(d)
        g=ugcd(n,d);n,rem=ud(n,g);assert not any(rem);d,rem=ud(d,g);assert not any(rem)
        self.n=tuple(c/d[-1] for c in n);self.d=tuple(c/d[-1] for c in d)
    def __add__(self,o):
        o=RF(o);return RF(ua(um(self.n,o.d),um(o.n,self.d)),um(self.d,o.d))
    __radd__=__add__
    def __neg__(self):return RF(tuple(-c for c in self.n),self.d)
    def __sub__(self,o):return self+-RF(o)
    def __rsub__(self,o):return RF(o)+-self
    def __mul__(self,o):
        o=RF(o);return RF(um(self.n,o.n),um(self.d,o.d))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=RF(o);return RF(um(self.n,o.d),um(self.d,o.n))
    def __rtruediv__(self,o):return RF(o)/self
    def __pow__(self,n):
        assert n>=0;out=RF(1)
        for _ in range(n):out=out*self
        return out
    def __eq__(self,o):
        o=RF(o);return self.n==o.n and self.d==o.d
    def dump(self):return dict(numerator=[str(c) for c in self.n],denominator=[str(c) for c in self.d])
    def at(self,m):return sum(c*m**i for i,c in enumerate(self.n))/sum(c*m**i for i,c in enumerate(self.d))
MVAR=RF([0,1])
def rprod(items):
    out=RF(1)
    for t in items:out=out*t
    return out
def rfchoose(v,n):return rprod(v-j for j in range(n))/factorial(n)
def rfup(v,n):return rprod(v+j for j in range(n))
def rfbeta(v,n):assert n>0;return factorial(n-1)/rfup(v,n)
def shifted(a):
    out=[F(0)]*len(a)
    for i,c in enumerate(a):
        for j in range(i+1):out[j]+=c*comb(i,j)*3**(i-j)
    return out
def certificate(v,strict=False):
    n,d=shifted(v.n),shifted(v.d)
    assert all(c>=0 for c in n) and n[0]>=0 and all(c>0 for c in d)
    if strict:assert n[0]>0
    return dict(rational=v.dump(),shifted_numerator=list(map(str,n)),shifted_denominator=list(map(str,d)))

def symbolic(rows):
    bounds=[];linears=[];C=RF(0);mom=[RF(0),RF(0)]
    for row in rows:
        if row['empty']:continue
        a,b,c=[RF(v)+s*(MVAR-3) for v,s in zip(row['abc'],row['slopes'])]
        f=len(row['pref']);K=a+b+c-2
        bottom=row['abc'][1]-1 if row['slopes'][1]==0 else row['abc'][0]+3
        cb=rfchoose(a+b+2,bottom)
        cap=rfchoose(MVAR-1,row['k'])
        bound=cap*3/(a+c-1)*cb*rfup(K,f)*F(2,3)**f
        C+=(3 if row['moment']==0 else 1)*bound
        bounds.append(dict(id=row['id'],bound=bound.dump()))
        pc=product(t[0] for t in row['pref']).evaluate([0,0,0])
        if not pc:continue
        r=-row['alpha'][0];q=-row['beta'][0]
        if row['slopes'][1]==0:
            bv=row['abc'][1]
            terms=[]
            for j in range(bv):
                top=bv-1+r-q;bt=bv-1-j
                v=comb(top,bt) if 0<=bt<=top else 0
                if v:terms.append(v*rfchoose(a+j-1,j)*(-1)**(r+j-1)*rfbeta(a+c-r,r+j))
            kernel=sum(terms,RF(0))
        else:
            av=row['abc'][0];k=r-q;Nv=b-1+k;terms=[]
            assert k<=av-1
            for h in range(av):
                top=av-k-1;bt=av-1-h
                v=comb(top,bt) if 0<=bt<=top else 0
                if v:
                    assert q+h>0
                    terms.append((-1)**(q-1+h)*v*rfchoose(Nv,h)*rfbeta(a+c-r+Nv-h,q+h))
            kernel=sum(terms,RF(0))
        scale=pc*row['sign']*cap
        width=row['alpha'][2]-row['alpha'][1]
        mom[row['moment']]+=scale*width*kernel
        linears.append(dict(id=row['id'],kernel=kernel.dump(),full_width=(scale*width*kernel).dump()))
    assert len(bounds)==152 and len(linears)==119
    gamma=F(7,6)-3*mom[0]-mom[1]
    n=3*MVAR+2;d=n+1
    L=(1+7*MVAR+49*rfchoose(MVAR,2))*(n+3)*(n+5)/18
    kap=2*d*(d+1)*(2*d+1)/3
    output=dict(bound_rows=bounds,linear_rows=linears,C=C.dump(),C_upper=certificate(5*MVAR**12-C,True),moment_width=[p.dump() for p in mom],gamma=gamma.dump(),gamma_lower=certificate(gamma-F(27187,39366),True),R_upper=certificate(500*MVAR**15-L/3-5*MVAR**12*kap,True))
    print('symbolic shell and linear complete',flush=True)
    return output

PB={1:[F(2),F(13,7),F(10,21)],2:[F(2),F(28,15),F(9,20)],3:[F(2),F(2),F(1,2)]}
QB={1:[F(1,2),F(5,6),F(11339,20160),F(391,2016),F(101,4032)],2:[F(1,2),F(5,6),F(3209,5600),F(1157,6300),F(17,800)],3:[F(1411,1320),F(4457,2520),F(40049,36960),F(1009,3465),F(51,1760)]}
def interpolation_rf(values):
    out=[RF(0)]*len(values)
    for i,v in enumerate(values):
        p=(F(1),);den=1
        for j in range(len(values)):
            if i!=j:p=um(p,(-j,1));den*=i-j
        for k,c in enumerate(p):out[k]+=v*(c/den)
    return out

def mixed_symbolic():
    result={}
    for r in (1,2,3):
        N=3*MVAR+r
        def ell(g,S):
            return rfup(2*S+N-3,3-g)/rfup(N-3,3-g)*sum((F(comb(S+g,g-1-j))*2*product(2*S-1-z for z in range(j)).evaluate([0,0,0])/rfup(N-g,j+1) for j in range(g)),RF(0))
        def pair(g,h,S):
            return rfup(S+N-6,6-g-h)/rfup(N-6,6-g-h)*sum((F(comb(S+g,g-1-j)*comb(S+h,h-1-k))*product(S-2-z for z in range(j+k)).evaluate([0,0,0])/rfup(N-g-h,j+k+2) for j in range(g) for k in range(h)),RF(0))
        pp=interpolation_rf([(MVAR-1)*ell(3,S)+ell(r,S) for S in range(3)])
        qq=interpolation_rf([rfchoose(MVAR-1,2)*pair(3,3,S)+(MVAR-1)*pair(3,r,S) for S in range(5)])
        # Full prior degrees 2 and 4 come from displayed products, no original fit.
        pcert=[certificate(PB[r][j]-p) for j,p in enumerate(pp)]
        qcert=[dict(lower=certificate(q,True),upper=certificate(QB[r][j]-q)) for j,q in enumerate(qq)]
        Nv=9+r
        E=product(1+3*X/j for j in range(1,Nv))
        G=E-X*sum(c*X**j for j,c in enumerate(PB[r]))*product(1+2*X/j for j in range(1,Nv-3))-X*sum(c*X**j for j,c in enumerate(QB[r]))*product(1+X/j for j in range(1,Nv-6))
        start=G-(E/4 if r in (2,3) else 0)
        assert len(start.terms)==Nv and all(c>0 for c in start.terms.values())
        result[str(r)]=dict(p=[p.dump() for p in pp],q=[q.dump() for q in qq],p_certificate=pcert,q_certificate=qcert,starting_residual=encode(start))
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['finite','symbolic'],required=True);p.add_argument('--id',required=True);args=p.parse_args()
    dest=Path(args.id).resolve();dest.mkdir(parents=True,exist_ok=False);start=time.monotonic();self_check();rows=layouts();put(dest/'SUPPORT.json',rows)
    if args.mode=='symbolic':
        out=symbolic(rows);out['mixed_groups']=mixed_symbolic();put(dest/'SYMBOLIC.json',out)
    else:
        fields={};checks=0
        for m in (3,4):
            full=finite_moment(rows,m,'forward');other=finite_moment(rows,m,'inverse');assert full==other
            print('full moments reconstructed',m,flush=True)
            S=X+Y;D=Y;V=[mixed(m,r,S) for r in (1,2,3)];Q=V[2]+D*V[1]+D*(D+1)*V[0]/2
            B=(3*S+F(5,3)*D+1)*Q-3*full[0]-full[1]
            H=-deriv(B,0)+deriv(B,1)-2*Q
            d=3*m+3
            for P,degree in ((B,d),(H,d-1)):
                assert len(P.terms)==(degree+1)*(degree+2)//2 and all(c>0 for c in P.terms.values())
                assert all(e[2]==0 and sum(e)<=degree for e in P.terms)
            for s in range(4):
                for delta in range(s+1):
                    assert [p.evaluate([s-delta,delta,0]) for p in full]==direct_moments(m,s,delta);checks+=2
            fields[str(m)]={key:encode(P) for key,P in [('MS',full[0]),('MSD',full[1]),('Q',Q),('B',B),('H',H),('V1',V[0]),('V2',V[1]),('W',V[2])]}
            print('complete field positive',m,flush=True)
        put(dest/'FIELDS.json',fields);put(dest/'CHECKS.json',dict(direct_moment_slots=checks,full_field_algorithms=['forward','inverse'],positive_B_H_slots=425,source_arrays_read=False,new_original_calls=0))
    files=[dict(path=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(dest.iterdir()) if f.is_file()]
    put(dest/'FREEZE.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,source_arrays_read=False,seconds=time.monotonic()-start,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
    print('PASS',args.mode,time.monotonic()-start,flush=True)
if __name__=='__main__':main()
