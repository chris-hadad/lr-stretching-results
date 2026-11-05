"""Targeted A99 certificate readback, nonsimplicial controls, boundary counts.

The degree comes from exact geometry. Buch lrcalc only counts raw triples;
it never supplies a degree. Exact chart enumeration is a different model.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from math import gcd,lcm,prod
from pathlib import Path
import time

from sage.all import QQ, matrix, vector, PolynomialRing, Polyhedron, ceil, floor
from sage.libs.lrcalc.lrcalc import lrcoef

HERE=Path(__file__).resolve().parent
RAW=None
spec=importlib.util.spec_from_file_location('a99_own',HERE/'a99_science_v3.py')
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)


def chart_count(N,h,vertices,t):
    lo=[int(ceil(t*min(v[j] for v in vertices))) for j in range(4)]
    hi=[int(floor(t*max(v[j] for v in vertices))) for j in range(4)]
    rows=[];rhs=[]
    for n,a in zip(N.rows(),h):
        den=lcm(*(int(x.denominator()) for x in list(n)+[a]))
        rows.append([int(x*den) for x in n]);rhs.append(int(a*den*t))
    order=sorted(range(4),key=lambda j:hi[j]-lo[j],reverse=True)
    rows=[[r[j] for j in order] for r in rows];lo=[lo[j] for j in order];hi=[hi[j] for j in order]
    future=[[sum(max(r[k]*lo[k],r[k]*hi[k]) for k in range(j+1,4)) for r in rows] for j in range(4)]
    nodes=0
    def rec(j,slacks):
        nonlocal nodes
        nodes+=1
        if j==4:return int(min(slacks)>=0)
        low,high=lo[j],hi[j]
        for k,r in enumerate(rows):
            a=r[j];v=slacks[k]+future[j][k]
            if a>0:low=max(low,-(v//a))
            elif a<0:high=min(high,(-v)//a)
            elif v<0:return 0
        if low>high:return 0
        return sum(rec(j+1,[w+r[j]*z for w,r in zip(slacks,rows)]) for z in range(low,high+1))
    return rec(0,rhs),{'box_points':prod(max(0,b-a+1) for a,b in zip(lo,hi)),'recursive_nodes':nodes}


def controls():
    frozen=json.loads((HERE/'FROZEN-v1.json').read_text())
    local=s.pinned_module(HERE/'lib/local_cones.py','a99_alpha_controls',frozen)
    alpha=s.alpha_function(local)
    U=((1,0,1,0),(0,1,1,0),(-1,0,1,0),(0,-1,1,0))
    d1=alpha(tuple([U[0],U[1],U[2]]))[0]+alpha(tuple([U[0],U[2],U[3]]))[0]
    d2=alpha(tuple([U[1],U[2],U[3]]))[0]+alpha(tuple([U[1],U[3],U[0]]))[0]
    full=alpha(U)[0]
    assert d1==d2==full==alpha(U+((0,0,1,0),))[0]
    reflected=tuple((-u[3],u[2],-u[0],u[1]) for u in U)
    assert alpha(reflected)[0]==full
    orthant=alpha(((1,0,0,0),(0,1,0,0),(0,0,1,0)))[0]
    negative=alpha(((2,-1,-1,0),(1,-2,0,0),(1,-1,0,0)))[0]
    assert orthant==QQ(1)/8 and 32*orthant==4 and negative==-QQ(55)/1008
    return {'square_cone_two_diagonals':full,'redundant_ray_invariance':True,'signed_coordinate_invariance':True,
            'orthant':orthant,'four_cube_complete_c1':32*orthant,'mass_negative':negative}


def verify(mask):
    path=RAW/f'fan-{mask}-result-v3.json';j=json.loads(path.read_text());f=j['fan']
    N=matrix(QQ,j['chart_N']);D=matrix(QQ,j['chart_D']);T=matrix(QQ,j['offset_T']);K=matrix(QQ,j['K'])
    G=matrix(QQ,f['G']);E=matrix(QQ,f['E']);a=vector(QQ,f['functional'])
    dual=f['dual'];y={int(k):QQ(v) for k,v in dual['inequality_multipliers'].items()};z={int(k):QQ(v) for k,v in dual['equality_multipliers'].items()}
    assert min(y.values())>=0
    reconstructed=sum((v*G.row(k) for k,v in y.items()),vector(QQ,22))+sum((v*E.row(k) for k,v in z.items()),vector(QQ,22))
    assert reconstructed==a
    first=next(iter(y));mutated=reconstructed-y[first]*G.row(first)
    assert mutated!=a
    lengths=sum((vector(QQ,e['length_form']) for e in f['edges']),vector(QQ,22))
    lp=s.propose_exact(list(G.rows()),[0]*G.nrows(),list(E.rows())+[lengths],[0]*E.nrows()+[1],a)
    assert lp['status']=='EXACT_OPTIMUM' and lp['objective']>0
    bound=QQ(lp['objective'])
    raychecks=[];ring=PolynomialRing(QQ,'t')
    for k,r in enumerate(f['rays']):
        raw=vector(QQ,s.prim(r['boundary']));q=D*raw
        P=Polyhedron(ieqs=[[q[i]]+list(N.row(i)) for i in range(84)],base_ring=QQ,backend='ppl')
        degree=P.dim();assert degree==int(r['dimension'])
        assert all(x.denominator()==1 for x in T*raw)
        vertices=[vector(QQ,v) for v in P.vertices_list()]
        lam=list(map(int,raw[:8]));mu=list(map(int,raw[8:15]));nu=list(map(int,raw[15:]))
        counts=[];checks=[];prices=[]
        for stretch in range(degree+3):
            value,price=chart_count(N,q,vertices,stretch)
            other=1 if stretch==0 else int(lrcoef([stretch*x for x in lam],[stretch*x for x in mu],[stretch*x for x in nu]))
            assert value==other,(mask,k,stretch,value,other)
            counts.append(value);checks.append(other);prices.append(price)
        polynomial=ring.lagrange_polynomial([(i,counts[i]) for i in range(degree+1)])
        assert all(polynomial(i)==counts[i] for i in range(degree+1,degree+3))
        assert polynomial[1]==a*raw
        assert all(c>=0 for c in polynomial.list())
        raychecks.append({'index':k,'lambda':lam,'mu':mu+[0],'nu':nu+[0],'geometric_degree':degree,
                          'chart_counts':counts,'raw_tableau_counts':checks,'coefficients':polynomial.list(),
                          'two_unused_stretches':[degree+1,degree+2],'c1':polynomial[1],'c1_ratio':None if lengths*raw==0 else (a*raw)/(lengths*raw),
                          'enumeration_cost':prices})
        print('RAY',mask,k,'degree',degree,'counts',counts,flush=True)
    assert min(QQ(r['c1_ratio']) for r in raychecks if r['c1_ratio'] is not None)==bound
    return {'mask':mask,'source':str(path),'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'exact_boundary_dual_readback':True,'deleted_dual_term_control_rejected':True,
            'normalized_c1_per_accounted_edge_length_lp':lp,'normalization_form':lengths,
            'boundary_generator_two_model_checks':raychecks,'claim':'Checks actual boundary generators independently from raw triples with proved geometric degrees; no hvector dimension.'}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--mask',type=int,choices=[158621,580341],required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--results',type=Path,required=True);args=ap.parse_args()
    global RAW
    RAW=args.results.resolve()
    t=time.monotonic();out={'schema':'a99-targeted-verification/v1','controls':controls(),'verification':verify(args.mask),'seconds':time.monotonic()-t}
    s.save(args.out,out)
    print('PASS',args.mask,'seconds',out['seconds'],flush=True)


if __name__=='__main__':main()
