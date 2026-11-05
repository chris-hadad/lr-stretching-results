#!/usr/bin/env python3
"""Exact apex-zero BV character recurrence, literal primitive 1<=q<=6 normals.

No expected scalar or reference trace is accepted as an input. All image lattices,
characters, metric projections, factor/intermediate jets and poles are retained.
The scientific owner selects any deployment beyond the explicitly supplied roster.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path
import hashlib
import json
import re
import sys
import time

sys.dont_write_bytecode = True
SCHEMA = 'a89-character-scalar-trace/v1'
ROSTER_SCHEMA = 'a89-character-alpha-free-roster/v1'

class Refused(Exception):
    pass

def need(ok, message):
    if not ok:
        raise Refused(message)

def canonical(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()

def pin(path):
    path = Path(path).resolve()
    body = path.read_bytes()
    return dict(path=str(path), bytes=len(body), sha256=hashlib.sha256(body).hexdigest())

def write(path, obj, cap=128*2**20):
    body = canonical(obj)
    need(len(body)<=cap, 'Serialized artifact exceeds declared byte cap')
    with Path(path).open('xb') as out:
        out.write(body)
    return pin(path)

def pairs(items):
    result = {}
    for k, v in items:
        need(k not in result, 'Duplicate JSON key')
        result[k] = v
    return result

def bad_number(value):
    raise Refused('Floating/nonfinite JSON number refused: '+str(value))

def read(path):
    return json.loads(Path(path).read_bytes(), object_pairs_hook=pairs,
                      parse_float=bad_number, parse_constant=bad_number)

class Clock:
    def __init__(self, seconds):
        self.end = time.monotonic()+seconds
    def check(self):
        need(time.monotonic()<self.end, 'Declared internal wall budget exhausted')

def trans(a):
    return tuple(zip(*a))

def mul(a, b):
    return tuple(tuple(sum((F(x)*y for x, y in zip(row, col)), F(0))
                       for col in trans(b)) for row in a)

def inverse(a):
    n = len(a)
    rows = [[F(x) for x in row]+[F(i==j) for j in range(n)] for i, row in enumerate(a)]
    for k in range(n):
        pivot = next((i for i in range(k,n) if rows[i][k]), None)
        need(pivot is not None, 'Singular inverse')
        rows[k], rows[pivot] = rows[pivot], rows[k]
        scale = rows[k][k]
        rows[k] = [x/scale for x in rows[k]]
        for i in range(n):
            if i!=k and rows[i][k]:
                scale = rows[i][k]
                rows[i] = [x-scale*y for x,y in zip(rows[i],rows[k])]
    return tuple(tuple(row[n:]) for row in rows)

def det(a):
    """Fraction-free Bareiss with every exact division checked."""
    if not a:
        return 1
    rows = [list(row) for row in a]
    n, last, sign = len(rows), 1, 1
    for k in range(n-1):
        pivot = next((i for i in range(k,n) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot!=k:
            rows[pivot],rows[k] = rows[k],rows[pivot]
            sign = -sign
        current = rows[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator = rows[i][j]*current-rows[i][k]*rows[k][j]
                need(numerator % last == 0, 'Inexact Bareiss division')
                rows[i][j] = numerator//last
            rows[i][k] = 0
        last = current
    return sign*rows[-1][-1]

def submatrix(a, rows, cols):
    return tuple(tuple(a[i][j] for j in cols) for i in rows)

def integral(a):
    need(all(F(x).denominator==1 for row in a for x in row), 'Nonintegral containment witness')
    return tuple(tuple(int(x) for x in row) for row in a)

def qm(a):
    return [[str(F(x)) for x in row] for row in a]

def im(a):
    return [list(row) for row in a]

def index_witness(u):
    q, m = len(u), len(u[0])
    minors = []
    index = 0
    for columns in combinations(range(m), q):
        value = det(submatrix(u, range(q), columns))
        minors.append(dict(columns=list(columns), determinant=value))
        index = gcd(index,value)
    need(index>0, 'Dependent normal matrix')
    return index, minors

def cyclotomic(order):
    # Exact installed-library polynomial only; no returned scalar program.
    import sympy
    x = sympy.Symbol('x')
    coefficients = sympy.Poly(sympy.cyclotomic_poly(order,x),x).all_coeffs()
    return tuple(F(int(v)) for v in reversed(coefficients))

def ptr(fr):
    fr = list(fr)
    while len(fr)>1 and fr[-1]==0:
        fr.pop()
    return fr

def pdiv(a,b):
    a,b = ptr(a),ptr(b)
    need(any(b), 'Polynomial division by zero')
    quotient = [F(0)]*max(1,len(a)-len(b)+1)
    while any(a) and len(a)>=len(b):
        k, c = len(a)-len(b), a[-1]/b[-1]
        quotient[k] += c
        for j,v in enumerate(b):
            a[k+j] -= c*v
        a = ptr(a)
    return ptr(quotient),a

def padd(a,b,sign=1):
    return ptr([(a[i] if i<len(a) else F(0))+sign*(b[i] if i<len(b) else F(0))
                for i in range(max(len(a),len(b)))])

def pmul(a,b):
    result = [F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    result[i+j] += x*y
    return ptr(result)

class Field:
    """Dense Fraction coefficients in Q[X]/Phi_d, with Euclidean inversion."""
    def __init__(self, order):
        self.order, self.phi = order, cyclotomic(order)
        self.n = len(self.phi)-1
        self.zero = (F(0),)*self.n
        self.one = (F(1),)+(F(0),)*(self.n-1)
        self._roots = {}
        self._inverses = {}
    def reduce(self,a):
        a = list(a)
        for k in range(len(a)-1,self.n-1,-1):
            if a[k]:
                c = a[k]
                for j in range(self.n):
                    a[k-self.n+j] -= c*self.phi[j]
        return tuple((a[i] if i<len(a) else F(0)) for i in range(self.n))
    def add(self,a,b):
        return tuple(x+y for x,y in zip(a,b))
    def neg(self,a):
        return tuple(-x for x in a)
    def scale(self,a,b):
        return tuple(x*b for x in a)
    def mul(self,a,b):
        return self.reduce(pmul(a,b))
    def inv(self,a):
        if a not in self._inverses:
            need(any(a), 'Cyclotomic division by zero')
            r0,r1,t0,t1 = list(self.phi),ptr(a),[F(0)],[F(1)]
            while any(r1):
                quotient,r2 = pdiv(r0,r1)
                r0,r1,t0,t1 = r1,r2,t1,padd(t0,pmul(quotient,t1),-1)
            need(len(r0)==1 and r0[0], 'Cyclotomic nonunit')
            result = self.reduce([x/r0[0] for x in t0])
            need(self.mul(a,result)==self.one, 'Cyclotomic inverse identity failed')
            self._inverses[a] = result
        return self._inverses[a]
    def root(self,power):
        power %= self.order
        if power not in self._roots:
            self._roots[power] = self.reduce([F(0)]*power+[F(1)])
        return self._roots[power]
    def encode(self,a):
        return [str(x) for x in a]
    def encode_series(self,a):
        return {str(k):self.encode(v) for k,v in a.items()}

def validate(roster):
    need(type(roster) is dict and set(roster)=={'schema','cones'} and
         roster['schema']==ROSTER_SCHEMA, 'Wrong/extra roster fields; only alpha-free literal input accepted')
    need(type(roster['cones']) is list and 0<len(roster['cones'])<=64, 'Declared cone cap 1..64')
    ids = set()
    for row in roster['cones']:
        need(type(row) is dict and set(row)=={'id','normals'}, 'Cone input may contain only id and normals')
        need(type(row['id']) is str and re.fullmatch(r'[A-Za-z0-9_.-]{1,200}',row['id']) and row['id'] not in ids, 'Invalid/duplicate cone id')
        ids.add(row['id'])
        u = row['normals']
        need(type(u) is list and 1<=len(u)<=6, 'Literal normal rank cap 1..6')
        m = len(u[0])
        need(len(u)<=m<=24 and all(type(r) is list and len(r)==m for r in u), 'Ambient width/ragged input refused')
        need(all(type(v) is int and abs(v)<=16 for r in u for v in r), 'Only bounded exact integer normals')
        need(all(gcd(*r)==1 for r in u), 'Zero/nonprimitive literal normal')
        index_witness(tuple(tuple(r) for r in u))
    return roster['cones']

def plan(row, clock, max_index=216):
    from sympy import Matrix
    from sympy.matrices.normalforms import hermite_normal_form
    u = tuple(tuple(r) for r in row['normals'])
    Q = len(u)
    g = mul(u,trans(u))
    # m<=24; enumerate every nonempty row subset independently.
    subsets = {}
    full_h = None
    for r in range(Q,0,-1):
        for indices in combinations(range(Q),r):
            clock.check()
            ut = tuple(u[i] for i in indices)
            index,minors = index_witness(ut)
            need(index<=max_index, 'Declared per-image-lattice index cap exceeded')
            h = tuple(tuple(int(x) for x in rr) for rr in hermite_normal_form(Matrix(ut)).tolist())
            need(det(h)==index and all(h[i][i]>0 for i in range(r)), 'HNF index/sign failure')
            need(all(h[i][j]==0 for i in range(r) for j in range(i)), 'HNF triangular convention')
            hi = inverse(h)
            witness = integral(mul(hi,ut))
            if r==Q:
                full_h = h
            projected = tuple(full_h[i] for i in indices)
            hp = tuple(tuple(int(x) for x in rr) for rr in hermite_normal_form(Matrix(projected)).tolist())
            need(hp==h, 'Row projection of full HNF differs from full projected image lattice')
            adjt = integral(tuple(tuple(index*hi[j][i] for j in range(r)) for i in range(r)))
            generators = tuple(tuple(v%index for v in col) for col in trans(adjt))
            gamma,queue = {(0,)*r},[(0,)*r]
            for a in queue:
                clock.check()
                for gen in generators:
                    b = tuple((x+y)%index for x,y in zip(a,gen))
                    if b not in gamma:
                        need(len(gamma)<index, 'Dual group exceeds determinant')
                        gamma.add(b);queue.append(b)
            need(len(gamma)==index, 'Dual group incomplete cardinality')
            gamma = tuple(sorted(gamma))
            need(all(sum(a[i]*ut[i][j] for i in range(r))%index==0
                     for a in gamma for j in range(len(u[0]))), 'Character not trivial on literal image')
            gt = submatrix(g,indices,indices)
            metric = inverse(gt)
            subsets[indices] = dict(indices=indices, u=ut, index=index, h=h,
                                    containment=witness, maximal_minors=minors,
                                    projected_full_hnf=hp, generators=generators,
                                    characters=gamma, gram=gt, metric=metric)
    # Moment curve has at most (Q-1) times pairing-count forbidden seeds.
    pairings = Q*2**(Q-1)
    rejected = []
    for seed in range(1,(Q-1)*pairings+2):
        clock.check()
        w = tuple(F(seed**i) for i in range(Q))
        bad = []
        for indices, item in subsets.items():
            c = mul(item['metric'],tuple((w[i],) for i in indices))
            item['direction'] = tuple(x[0] for x in c)
            bad.extend([dict(subset=list(indices),coordinate=j) for j,v in enumerate(c) if not v[0]])
        if not bad:
            break
        rejected.append(dict(seed=seed,zero_pairings=bad))
    else:
        raise Refused('Complete moment-curve genericity bound exhausted')
    return dict(id=row['id'],normals=u,Q=Q,gram=g,subsets=subsets,
                genericity=dict(seed=seed,w=[str(v) for v in w],
                                pairing_count=pairings,candidate_bound=(Q-1)*pairings+1,
                                rejected=rejected))

def price(plans):
    rows = []
    for p in plans:
        Q = p['Q']; items = p['subsets'].values()
        fields = [(x['index'], len(cyclotomic(x['index']))-1) for x in items]
        rows.append(dict(id=p['id'],q=Q,ambient_width=len(p['normals'][0]),
                         row_subsets=len(p['subsets']),subtractions=3**Q-2**Q,
                         maximal_minors=sum(len(x['maximal_minors']) for x in items),
                         full_index=p['subsets'][tuple(range(Q))]['index'],
                         total_characters=sum(x['index'] for x in items),
                         coordinate_factors=sum(len(x['indices'])*x['index'] for x in items),
                         max_cyclotomic_degree=max(n for d,n in fields),
                         exact_field_coefficient_slots=sum(x['index']*len(x['indices'])*
                             (Q+1)*(len(cyclotomic(x['index']))-1) for x in items),
                         pre_scalar_max_direction_bits=max(max(abs(v.numerator).bit_length(),v.denominator.bit_length())
                             for x in items for v in x['direction']),
                         faces=[dict(subset=list(k),index=v['index'],characters=len(v['characters']))
                                for k,v in sorted(p['subsets'].items())]))
    return dict(schema='a89-character-prospective-price/v1',status='COMPLETE_ALPHA_FREE_GEOMETRY_PRICE',
                rows=rows,cones=len(rows),total_characters=sum(r['total_characters'] for r in rows),
                total_factors=sum(r['coordinate_factors'] for r in rows),
                total_subtractions=sum(r['subtractions'] for r in rows),
                caps=dict(cones=64,q=6,ambient_width=24,index=216,trace_bytes=128*2**20),
                scope='Literal finite scalar controls only; no runtime or speedup inference from term counts.')

def factor_jet(field, residue, direction, Q):
    rho = field.root(residue)
    exp = [direction**j/factorial(j) for j in range(Q+2)]
    denominator = {0:field.add(field.one,field.neg(rho))}
    denominator.update({j:field.scale(rho,-exp[j]) for j in range(1,Q+2)})
    pole = residue%field.order==0
    jet = {-1:field.zero}
    if pole:
        # Divide by s first, retaining denominator degree Q (exp degree Q+1).
        b = [F(-exp[j+1]) for j in range(Q+1)]
        reciprocal = [1/b[0]]
        for n in range(1,Q+1):
            reciprocal.append(-sum((b[j]*reciprocal[n-j] for j in range(1,n+1)),F(0))/b[0])
        jet = {n-1:field.scale(field.one,v) for n,v in enumerate(reciprocal)}
    else:
        inv = field.inv(denominator[0])
        jet[0] = inv
        for n in range(1,Q):
            value = field.zero
            for j in range(1,n+1):
                value = field.add(value,field.mul(denominator[j],jet[n-j]))
            jet[n] = field.neg(field.mul(inv,value))
    return jet,dict(coordinate_character=residue,rho=field.encode(rho),pole=pole,
                    exponential={str(j):str(v) for j,v in enumerate(exp)},
                    denominator=field.encode_series(denominator),jet=field.encode_series(jet))

def build(p, clock):
    Q = p['Q']; records = {}; mu_values = {():{0:F(1)}}
    for r in range(1,Q+1):
        for indices in combinations(range(Q),r):
            clock.check()
            t = p['subsets'][indices]; field = Field(t['index'])
            character_records=[]; total={j:field.zero for j in range(-r,Q-r+1)}
            for char in t['characters']:
                clock.check()
                running={0:field.one}; factors=[]; stages=[]
                for k,(residue,a) in enumerate(zip(char,t['direction']),1):
                    jet,fac = factor_jet(field,residue,a,Q); factors.append(fac)
                    result={j:field.zero for j in range(-k,Q-k+1)}
                    for i,x in running.items():
                        if any(x):
                            for j,y in jet.items():
                                if i+j in result and any(y):
                                    result[i+j]=field.add(result[i+j],field.mul(x,y))
                    running=result
                    stages.append(dict(factors_multiplied=k,lower=-k,upper=Q-k,
                                       product=field.encode_series(result)))
                for j,v in running.items():
                    total[j]=field.add(total[j],v)
                character_records.append(dict(character=list(char),factors=factors,partial_products=stages))
            raw={}
            for j,v in total.items():
                v=field.scale(v,F(1,t['index']))
                need(not any(v[1:]), 'Complete character average failed exact rational descent')
                raw[j]=v[0]
            mu=dict(raw); subtractions=[]
            for f in range(1,r+1):
                for local_a in combinations(range(r),f):
                    clock.check()
                    local_b=tuple(i for i in range(r) if i not in local_a)
                    b=tuple(indices[i] for i in local_b)
                    child=mu_values[b]
                    child_index=p['subsets'][b]['index'] if b else 1
                    need(t['index']%child_index==0,'Nonintegral face lattice index')
                    face_index=t['index']//child_index
                    coeff=F((-1)**f,face_index)/prod(t['direction'][i] for i in local_a)
                    for power in mu:
                        mu[power]-=coeff*child.get(power+f,F(0))
                    if b:
                        maa=submatrix(t['metric'],local_a,local_a)
                        mba=submatrix(t['metric'],local_b,local_a)
                        map_ba=mul(mba,inverse(maa))
                        projected=tuple(t['direction'][i]-sum(map_ba[j][k]*t['direction'][local_a[k]]
                            for k in range(f)) for j,i in enumerate(local_b))
                        schur_correction=mul(map_ba,submatrix(t['metric'],local_a,local_b))
                        quotient=tuple(tuple(t['metric'][i][j]-schur_correction[ii][jj]
                            for jj,j in enumerate(local_b)) for ii,i in enumerate(local_b))
                        need(projected==p['subsets'][b]['direction'],'Incompatible nested covector')
                        need(quotient==p['subsets'][b]['metric'],'Incompatible Schur quotient metric')
                    else:
                        projected=();quotient=()
                    subtractions.append(dict(removed=[indices[i] for i in local_a],child_subset=list(b),
                                             integral_power=-f,face_lattice_index=face_index,
                                             integral_prefactor=str(coeff),
                                             projected_covector=[str(v) for v in projected],
                                             quotient_metric=qm(quotient)))
            need(all(mu[j]==0 for j in range(-r,0)),'Uncancelled Laurent pole')
            mu_values[indices]=mu
            records[indices]=dict(subset=list(indices),dimension=r,required_upper=Q-r,
                image_hnf=im(t['h']),image_index=t['index'],containment=im(t['containment']),
                maximal_minors=t['maximal_minors'],projected_full_hnf=im(t['projected_full_hnf']),
                gram=qm(t['gram']),metric=qm(t['metric']),direction=[str(v) for v in t['direction']],
                dual_generators=im(t['generators']),cyclotomic_polynomial=[str(v) for v in field.phi],
                character_count=len(character_records),characters=character_records,
                rational_lattice_sum={str(j):str(v) for j,v in raw.items()},
                subtractions=subtractions,mu={str(j):str(v) for j,v in mu.items()},
                cancelled_poles={str(j):str(mu[j]) for j in range(-r,0)})
    return dict(schema=SCHEMA,id=p['id'],apex=[0]*Q,root_dimension=Q,ambient_width=len(p['normals'][0]),
                normals=im(p['normals']),gram=qm(p['gram']),genericity=p['genericity'],
                jet_budget=dict(root_budget=Q,factor_lower=-1,factor_upper=Q-1,
                                pole_exponential_upper=Q+1,partial_product_upper='Q-k',
                                subset_lattice_sum_upper='Q-r'),
                terminal=dict(subset=[],dimension=0,mu={'0':'1'}),
                subsets=[records[k] for k in sorted(records,key=lambda k:(len(k),k))],
                alpha=str(mu_values[tuple(range(Q))][0]),
                scope='Complete exact homogeneous local scalar only, literal normal input; no LR sign or population claim.')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--price-only',action='store_true')
    parser.add_argument('--budget-seconds',type=float,default=280)
    parser.add_argument('--max-index',type=int,default=216)
    args=parser.parse_args()
    need(0<args.budget_seconds<=290 and 0<args.max_index<=216,'Invalid finite execution cap')
    args.out.mkdir(parents=True,exist_ok=False)
    report=dict(schema='a89-character-run/v1',status='INCOMPLETE',results=[],source=pin(__file__),input=pin(args.input))
    clock=Clock(args.budget_seconds);started=time.monotonic()
    code=1
    try:
        rows=validate(read(args.input));plans=[]
        for row in rows:
            plans.append(plan(row,clock,args.max_index))
        write(args.out/'PRICE.json',price(plans))
        if not args.price_only:
            for p in plans:
                trace=build(p,clock)
                binding=write(args.out/(p['id']+'.json'),trace)
                report['results'].append(dict(id=p['id'],alpha=trace['alpha'],trace=binding))
                print(json.dumps(report['results'][-1]),flush=True)
        need(pin(__file__)==report['source'] and pin(args.input)==report['input'],'Source/input changed in flight')
        report['status']='COMPLETE_ALPHA_FREE_PRICE' if args.price_only else 'COMPLETE_CHARACTER_TRACES'
        code=0
    except BaseException as error:
        report['error']=type(error).__name__+': '+str(error)
    finally:
        report['elapsed_seconds']=time.monotonic()-started
        write(args.out/'RESULT.json',report)
    return code

if __name__=='__main__':
    sys.exit(main())
