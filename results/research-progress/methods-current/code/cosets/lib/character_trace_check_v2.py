#!/usr/bin/env python3
"""Separate exact checker using Sage polynomial quotients and matrix arithmetic.

Does not import the character producer. It checks defining inverse identities,
all staged convolutions, full lattice/metric witnesses, every face and all poles.
A clean trace is bounded evidence, subject to the root scientific gate.
"""
from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path
import hashlib
import json
import sys
import time
from sage.all import ZZ, QQ, matrix, vector, PolynomialRing
sys.dont_write_bytecode=True

class CheckError(Exception):
    pass

def require(ok,message):
    if not ok:
        raise CheckError(message)

def integer(x):
    require(type(x) is int,'Expected exact integer')
    return x

def rational(x):
    require(type(x) in (int,str),'Expected exact rational literal')
    try:
        return QQ(x)
    except (TypeError,ValueError,ZeroDivisionError) as e:
        raise CheckError('Invalid exact rational literal') from e

def pin(path):
    body=Path(path).read_bytes()
    return dict(path=str(Path(path).resolve()),bytes=len(body),sha256=hashlib.sha256(body).hexdigest())

def imat(a,n,m):
    require(type(a) is list and len(a)==n and all(type(r) is list and len(r)==m for r in a),'Integer matrix shape')
    return matrix(ZZ,[[integer(v) for v in r] for r in a])

def qmat(a,n,m):
    require(type(a) is list and len(a)==n and all(type(r) is list and len(r)==m for r in a),'Rational matrix shape')
    return matrix(QQ,[[rational(v) for v in r] for r in a])

def minor_gcd(u):
    common=0; records=[]
    for cols in combinations(range(u.ncols()),u.nrows()):
        value=int(u.matrix_from_columns(cols).det())
        common=gcd(common,value)
        records.append(dict(columns=list(cols),determinant=value))
    return common,records

def check_trace(trace,clock=None):
    def tick():
        if clock is not None:
            clock.check()
    tick()
    require(type(trace) is dict and trace.get('schema')=='a89-character-scalar-trace/v1','Trace schema')
    Q=integer(trace['root_dimension']);m=integer(trace['ambient_width'])
    require(1<=Q<=6 and Q<=m<=24,'Explicit scalar scope')
    require(trace['apex']==[0]*Q,'Only homogeneous apex zero accepted')
    u=imat(trace['normals'],Q,m)
    require(all(gcd(*(int(v) for v in row))==1 for row in u.rows()),'Nonprimitive literal row')
    require(all(abs(v)<=16 for v in u.list()),'Literal coefficient cap')
    g=u*u.transpose()
    require(qmat(trace['gram'],Q,Q)==g,'Literal Gram binding')
    require(trace['jet_budget']==dict(root_budget=Q,factor_lower=-1,factor_upper=Q-1,
        pole_exponential_upper=Q+1,partial_product_upper='Q-k',subset_lattice_sum_upper='Q-r'),'Proved uniform jet budget')
    require(trace['terminal']==dict(subset=[],dimension=0,mu={'0':'1'}),'Exact zero-dimensional terminal')
    wanted={c for r in range(1,Q+1) for c in combinations(range(Q),r)}
    records={}
    for row in trace['subsets']:
        key=tuple(integer(v) for v in row['subset'])
        require(key in wanted and key not in records,'Extra/duplicate row subset')
        records[key]=row
    require(set(records)==wanted,'Missing complete face/image lattice')
    generic=trace['genericity'];seed=integer(generic['seed'])
    bound=(Q-1)*Q*2**(Q-1)+1
    require(1<=seed<=bound and generic['candidate_bound']==bound and generic['pairing_count']==Q*2**(Q-1),'Genericity bound')
    w=vector(QQ,[seed**i for i in range(Q)])
    require([rational(x) for x in generic['w']]==list(w),'Moment-curve candidate')
    # Check prior seeds independently, so an expected scalar cannot select a line.
    require(len(generic['rejected'])==seed-1,'Missing rejected genericity candidates')
    for earlier,receipt in enumerate(generic['rejected'],1):
        require(receipt['seed']==earlier,'Rejected seed order')
        bad=set()
        for subset in wanted:
            c=g.matrix_from_rows_and_columns(subset,subset).inverse()*vector(QQ,[earlier**i for i in subset])
            bad.update((subset,j) for j,v in enumerate(c) if not v)
        require(bad and {(tuple(x['subset']),x['coordinate']) for x in receipt['zero_pairings']}==bad,'Rejected covector witness')
    hfull=imat(records[tuple(range(Q))]['image_hnf'],Q,Q)
    indices={():1};metrics={};directions={};mus={():{0:QQ(1)}}
    count=dict(subsets=0,characters=0,factors=0,partial_products=0,subtractions=0,pole_coefficients=0)
    ring=PolynomialRing(QQ,'z')
    algebra_cache={}
    for r in range(1,Q+1):
        for subset in combinations(range(Q),r):
            tick();row=records[subset]
            require(row['dimension']==r and row['required_upper']==Q-r,'Subset formal order')
            ut=u.matrix_from_rows(subset)
            index,minors=minor_gcd(ut)
            require(0<index<=216 and row['image_index']==index,'All-maximal-minor lattice index')
            require(row['maximal_minors']==minors,'Missing/changed maximal-minor witness')
            h=imat(row['image_hnf'],r,r)
            require(h.det()==index,'Full H determinant')
            require(all(h[i,i]>0 and all(h[i,j]==0 for j in range(i)) and
                        all(0<=h[i,j]<h[i,i] for j in range(i+1,r)) for i in range(r)),'Full upper column-HNF convention')
            containment=imat(row['containment'],r,m)
            require(h*containment==ut,'Full H containment of every literal column')
            # Containment and equal gcd-of-minors indices prove exact image equality.
            require(imat(row['projected_full_hnf'],r,r)==h,'Projected full H record')
            projected=hfull.matrix_from_rows(subset)
            require(all(v in ZZ for v in (h.inverse()*projected).list()),'Wrong projected face lattice')
            gt=g.matrix_from_rows_and_columns(subset,subset)
            metric=qmat(row['metric'],r,r)
            require(qmat(row['gram'],r,r)==gt and metric*gt==matrix(QQ,r,r,lambda i,j:int(i==j)),'Full metric/Gram binding')
            direction=vector(QQ,[rational(x) for x in row['direction']])
            require(direction==metric*vector(QQ,[w[i] for i in subset]) and all(direction),'Compatible nonzero direction')
            indices[subset]=index;metrics[subset]=metric;directions[subset]=direction
            generators=(index*h.inverse().transpose()).change_ring(ZZ)
            generator_rows=[[int(v%index) for v in col] for col in generators.columns()]
            require(row['dual_generators']==generator_rows,'Full-H dual character generators')
            chars=row['characters'];roster=[tuple(integer(v) for v in x['character']) for x in chars]
            require(row['character_count']==index and len(roster)==index and len(set(roster))==index,'Complete distinct character cardinality')
            require(all(len(a)==r and all(0<=v<index for v in a) for a in roster),'Full coordinate characters')
            char_set=set(roster)
            require((0,)*r in char_set and all(tuple((x+y)%index for x,y in zip(a,b)) in char_set
                for a in roster for b in generator_rows),'Character group generator closure')
            require(all(all(sum(a[i]*ut[i,j] for i in range(r))%index==0 for j in range(m)) for a in roster),'Character triviality on full literal image')
            if index not in algebra_cache:
                phi=ring.cyclotomic_polynomial(index)
                algebra=ring.quotient(phi,'zeta')
                algebra_cache[index]=(phi,algebra)
            phi,algebra=algebra_cache[index]
            degree=phi.degree();zeta=algebra.gen()
            require([rational(x) for x in row['cyclotomic_polynomial']]==phi.list(),'Exact irreducible cyclotomic polynomial')
            def element(raw):
                require(type(raw) is list and len(raw)==degree,'Full reduced cyclotomic coordinates')
                return algebra(ring([rational(x) for x in raw]))
            def series(raw,lo,hi):
                require(type(raw) is dict and set(raw)=={str(j) for j in range(lo,hi+1)},'Required complete Laurent jet interval')
                return {j:element(raw[str(j)]) for j in range(lo,hi+1)}
            total={j:algebra(0) for j in range(-r,Q-r+1)}
            for char,entry in zip(roster,chars):
                tick()
                require(len(entry['factors'])==r and len(entry['partial_products'])==r,'Missing factor or partial product')
                running={0:algebra(1)}
                for k,(residue,a,factor,stage) in enumerate(zip(char,direction,entry['factors'],entry['partial_products']),1):
                    rho=zeta**residue
                    require(factor['coordinate_character']==residue and element(factor['rho'])==rho,'Coordinate-character coupling')
                    pole=residue%index==0
                    require(type(factor['pole']) is bool and factor['pole']==pole and (rho==1)==pole,'Exact pole branch')
                    require(set(factor['exponential'])=={str(j) for j in range(Q+2)},'Pole denominator exponential requires Q+1')
                    require(all(rational(factor['exponential'][str(j)])==a**j/factorial(j) for j in range(Q+2)),'Exact complete exponential jet')
                    denominator=series(factor['denominator'],0,Q+1)
                    require(denominator[0]==1-rho and all(denominator[j]==-rho*a**j/factorial(j) for j in range(1,Q+2)),'Exact denominator jet')
                    jet=series(factor['jet'],-1,Q-1)
                    require((jet[-1]!=0)==pole,'Factor valuation branch')
                    # Independent defining division identity, not producer recurrence.
                    for power in range(-1,(Q if pole else Q-1)+1):
                        coefficient=sum((denominator[j]*jet.get(power-j,algebra(0)) for j in denominator),algebra(0))
                        require(coefficient==int(power==0),'Factor reciprocal formal-division identity')
                    require(stage['factors_multiplied']==k and stage['lower']==-k and stage['upper']==Q-k,'Stage-dependent Q-k product order')
                    stored=series(stage['product'],-k,Q-k)
                    for power,value in stored.items():
                        fresh=sum((x*jet.get(power-i,algebra(0)) for i,x in running.items()),algebra(0))
                        require(value==fresh,'Complete partial-product convolution')
                    running=stored
                    count['factors']+=1;count['partial_products']+=1
                for power,value in running.items():
                    total[power]+=value
                count['characters']+=1
            raw=row['rational_lattice_sum']
            require(set(raw)=={str(j) for j in range(-r,Q-r+1)},'Complete lattice-sum Laurent interval')
            raw={j:rational(raw[str(j)]) for j in range(-r,Q-r+1)}
            require(all(total[j]==algebra(index*raw[j]) for j in raw),'Exact Galois rational descent and all-character average')
            subtractions=row['subtractions'];needed={a for f in range(1,r+1) for a in combinations(subset,f)}
            actual={tuple(integer(v) for v in x['removed']):x for x in subtractions}
            require(len(actual)==len(subtractions) and set(actual)==needed,'Missing/duplicated complete face subtraction')
            mu=dict(raw)
            for a in sorted(actual,key=lambda a:(len(a),a)):
                tick();term=actual[a];f=len(a);b=tuple(i for i in subset if i not in a)
                require(term['child_subset']==list(b) and term['integral_power']==-f,'Wrong transverse child/face order')
                require(index%indices[b]==0,'Exact face-lattice quotient sequence')
                face_index=index//indices[b]
                coeff=QQ((-1)**f)/face_index/prod(direction[subset.index(i)] for i in a)
                require(term['face_lattice_index']==face_index and rational(term['integral_prefactor'])==coeff,'Normalized full face integral')
                if b:
                    ai=[subset.index(i) for i in a];bi=[subset.index(i) for i in b]
                    map_ba=metric.matrix_from_rows_and_columns(bi,ai)*metric.matrix_from_rows_and_columns(ai,ai).inverse()
                    projected=vector(QQ,[direction[i] for i in bi])-map_ba*vector(QQ,[direction[i] for i in ai])
                    quotient=metric.matrix_from_rows_and_columns(bi,bi)-map_ba*metric.matrix_from_rows_and_columns(ai,bi)
                    require(projected==directions[b] and quotient==metrics[b],'Compatible nested Schur metric/covector')
                    require([rational(x) for x in term['projected_covector']]==list(projected),'Stored projected covector')
                    require(qmat(term['quotient_metric'],len(b),len(b))==quotient,'Stored quotient metric')
                else:
                    require(term['projected_covector']==[] and term['quotient_metric']==[],'Complete full-face terminal projection')
                for power in mu:
                    mu[power]-=coeff*mus[b].get(power+f,QQ(0))
                count['subtractions']+=1
            require(type(row['mu']) is dict and set(row['mu'])=={str(j) for j in mu},'Complete recursive mu interval')
            require(all(rational(row['mu'][str(j)])==mu[j] for j in mu),'Complete exact BV recurrence')
            require(set(row['cancelled_poles'])=={str(j) for j in range(-r,0)} and
                    all(mu[j]==rational(row['cancelled_poles'][str(j)])==0 for j in range(-r,0)),'Every Laurent pole cancels exactly')
            mus[subset]=mu;count['subsets']+=1;count['pole_coefficients']+=r
    require(count['subsets']==2**Q-1 and count['subtractions']==3**Q-2**Q,'Complete subset/face population')
    require(rational(trace['alpha'])==mus[tuple(range(Q))][0],'Root scalar binding')
    return dict(status='COMPLETE_SEPARATE_EXACT_TRACE_CHECK',id=trace['id'],alpha=str(mus[tuple(range(Q))][0]),**count)

class Deadline:
    def __init__(self,seconds):self.end=time.monotonic()+seconds
    def check(self):require(time.monotonic()<self.end,'Checker internal deadline')

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--trace',required=True,type=Path);a=p.parse_args()
    result=check_trace(json.loads(a.trace.read_bytes()),Deadline(280))
    print(json.dumps(result))
