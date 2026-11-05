"""Exact raw-input witnesses for LR numerators and classical tensor stretching.

Python standard library only. The LR hive and LR tableau models share only
the raw partitions. The Lie checker uses Freudenthal weight multiplicities
and the Weyl character formula; its optional iscc input uses Steinberg's
independent vector-partition model. No stored count is an engine input.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd, lcm
from pathlib import Path
import json
import time

OUTER = (4, 4, 3, 3, 2, 2, 1, 1)
INNER1 = (3, 3, 2, 2, 1, 1)
INNER2 = (2, 2, 2, 1, 1)


def require(test, message):
    if not test:
        raise ValueError(message)


def rref(rows):
    a = [[Q(v) for v in row] for row in rows]
    pivots = []
    for j in range(len(a[0])):
        found = next((i for i in range(len(pivots), len(a)) if a[i][j]), None)
        if found is None:
            continue
        i = len(pivots)
        a[i], a[found] = a[found], a[i]
        lead = a[i][j]
        a[i] = [v / lead for v in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                scale = a[k][j]
                a[k] = [x - scale * y for x, y in zip(a[k], a[i])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return a[:len(pivots)], pivots


def hive(outer, left, right):
    n = len(outer)
    require(sum(outer) == sum(left) + sum(right), "unbalanced triple")
    require(all(x >= 0 for x in outer + left + right), "negative partition")
    require(all(tuple(sorted(p, reverse=True)) == p for p in [outer, left, right]), "unordered partition")
    left = left + (0,) * (n - len(left))
    right = right + (0,) * (n - len(right))
    coords = [(i, j) for i in range(1, n) for j in range(1, n - i)]
    index = {p: i for i, p in enumerate(coords)}
    boundary = {(i, 0): sum(outer[:i]) for i in range(n + 1)}
    boundary.update({(0, j): sum(left[:j]) for j in range(n + 1)})
    boundary.update({(i, n - i): sum(left) + sum(right[:i]) for i in range(n + 1)})
    rows, names = [], []
    for i in range(n - 1):
        for j in range(n - 1 - i):
            rhombi = [
                ([(i+1,j),(i,j+1)],[(i,j),(i+1,j+1)]),
                ([(i+1,j),(i+1,j+1)],[(i,j+1),(i+2,j)]),
                ([(i,j+1),(i+1,j+1)],[(i+1,j),(i,j+2)]),
            ]
            for kind, (pos, neg) in enumerate(rhombi, 1):
                row = [0] * (len(coords) + 1)
                for pts, sign in [(pos, 1), (neg, -1)]:
                    for p in pts:
                        if p in boundary:
                            row[0] += sign * boundary[p]
                        else:
                            row[1 + index[p]] += sign
                rows.append(tuple(row)); names.append((kind, i, j))
    return coords, rows, names


def check_dimension(rows, certificate):
    e = certificate['equality_rows']
    weights = [Q(x) for x in certificate['multiplier']]
    pt = [Q(x) for x in certificate['interior_point']]
    n = len(rows[0]) - 1
    require(len(e) == len(set(e)) == len(weights), "bad equality roster")
    require(all(0 <= i < len(rows) for i in e), "bad equality index")
    require(all(x > 0 for x in weights), "nonpositive multiplier")
    require(len(pt) == n, "wrong interior point dimension")
    require(all(sum(w * rows[i][j] for i, w in zip(e, weights)) == 0 for j in range(n+1)), "failed exact Farkas identity")
    slack = [row[0] + sum(a*x for a,x in zip(row[1:],pt)) for row in rows]
    require({i for i,s in enumerate(slack) if s == 0} == set(e), "wrong strict/forced row separation")
    require(min(slack) >= 0, "infeasible interior point")
    matrix, pivots = rref([list(rows[i][1:]) + [rows[i][0]] for i in e])
    require(all(j < n for j in pivots), "inconsistent affine equations")
    free = [j for j in range(n) if j not in pivots]
    require(len(free) == certificate['dimension'], "wrong claimed dimension")
    lift = [[Q(0)] * (1+len(free)) for _ in range(n)]
    for k,j in enumerate(free): lift[j][k+1] = Q(1)
    for row,p in zip(matrix,pivots): lift[p] = [-row[-1]] + [-row[j] for j in free]
    require(all(x.denominator == 1 for row in lift for x in row), "affine chart not a saturated integral coordinate chart")
    reduced = []
    for row in rows:
        reduced.append(tuple([Q(row[0]) + sum(a*v[0] for a,v in zip(row[1:],lift))] + [sum(a*v[k+1] for a,v in zip(row[1:],lift)) for k in range(len(free))]))
    return {'dimension':len(free),'equalities':len(e),'rank':len(pivots),'free_indices':free,'lift':lift,'reduced':reduced}


def simplify(rows):
    best = {}
    for row in rows:
        den = lcm(*(x.denominator for x in map(Q,row)))
        r = tuple(int(Q(x)*den) for x in row)
        if not any(r[1:]):
            require(r[0] >= 0, 'empty projection')
            continue
        div = gcd(*r[1:])
        key = tuple(x//div for x in r[1:])
        rhs = Q(r[0],div)
        if key not in best or rhs < best[key]: best[key] = rhs
    return [(b,*a) for a,b in sorted(best.items())]


def projection_levels(rows):
    levels = [simplify(rows)]
    while len(levels[-1][0]) > 2:
        r = levels[-1]
        pos,neg = [x for x in r if x[-1]>0], [x for x in r if x[-1]<0]
        require(pos and neg, 'unbounded projection')
        projected = [x[:-1] for x in r if not x[-1]]
        projected += [tuple((-b[-1])*x + a[-1]*y for x,y in zip(a[:-1],b[:-1])) for a in pos for b in neg]
        require(len(projected)<100000,'projection cost guard')
        levels.append(simplify(projected))
    return list(reversed(levels))


def hive_count(levels, t):
    def visit(prefix):
        lo=hi=None
        for row in levels[len(prefix)]:
            c = row[0]*t + sum(a*x for a,x in zip(row[1:-1],prefix))
            a = row[-1]
            if a>0:
                q=-c/a; bound=-((-q.numerator)//q.denominator)
                lo=bound if lo is None else max(lo,bound)
            elif a<0:
                q=-c/a; bound=q.numerator//q.denominator
                hi=bound if hi is None else min(hi,bound)
            elif c<0: return 0
        require(lo is not None and hi is not None,'unbounded fibre')
        if len(prefix)+1 == len(levels): return max(0,hi-lo+1)
        return sum(visit(prefix+(v,)) for v in range(lo,hi+1))
    return visit(())


def tableau_count(outer,inner,content,t):
    """LR rule, row by row in reverse reading order, no hive data."""
    outer=tuple(t*x for x in outer)
    inner=tuple(t*x for x in inner)+(0,)*(len(outer)-len(inner))
    content=tuple(t*x for x in content)
    m=len(content)
    @lru_cache(None)
    def rows(r,used,above):
        if r == len(outer): return int(used == content)
        length=outer[r]-inner[r]
        def fill(k,word,counts):
            if k == length: return rows(r+1,counts,tuple(word))
            col=outer[r]-k
            amin=1
            if r and inner[r-1]<col<=outer[r-1]:
                amin=above[outer[r-1]-col]+1
            amax=word[-1] if word else m
            total=0
            for a in range(amin,amax+1):
                j=a-1
                if counts[j] == content[j] or (j and counts[j]+1>counts[j-1]): continue
                cc=list(counts);cc[j]+=1
                total+=fill(k+1,word+(a,),tuple(cc))
            return total
        return fill(0,(),used)
    return rows(0,(0,)*m,())


def interpolate(values):
    result=[Q(0)]*len(values)
    for i,y in enumerate(values):
        poly=[Q(y)]
        for j in range(len(values)):
            if j==i: continue
            nxt=[Q(0)]*(len(poly)+1)
            for k,c in enumerate(poly): nxt[k]-=c*j/(i-j);nxt[k+1]+=c/(i-j)
            poly=nxt
        result=[a+b for a,b in zip(result,poly)]
    return result


def raw_lr(certificate,max_t=8):
    coords,rows,names=hive(OUTER,INNER1,INNER2)
    dim=check_dimension(rows,certificate)
    require(dim['dimension']==6,'unexpected rank-eight degree')
    levels=projection_levels(dim['reduced'])
    data=[]
    for t in range(max_t+1):
        start=time.monotonic(); a=tableau_count(OUTER,INNER1,INNER2,t); b=hive_count(levels,t)
        require(a==b,f'model disagreement at t={t}: {a} != {b}')
        require(a==Q(comb(t+4,4)*(t*t+5*t+30),30),f'closed form fails at {t}')
        data.append({'t':t,'tableaux':a,'hives':b,'seconds':time.monotonic()-start})
        print('rank8',data[-1],flush=True)
    coeff=interpolate([x['tableaux'] for x in data[:7]])
    g=[sum((-1)**j*comb(7,j)*data[k-j]['tableaux'] for j in range(k+1)) for k in range(7)]
    require(g==[1,-1,1,0,0,0,0],'numerator disagreement')
    return {'raw_triple':{'outer':OUTER,'inner1':INNER1,'inner2':INNER2},'dimension':6,'full_rows':rows,'rhombus_names':names,'interior_coordinates':coords,'certificate':certificate,'affine_lift':dim['lift'],'free_indices':dim['free_indices'],'projection_sizes':[len(x) for x in levels],'counts':data,'ordinary_coefficients':coeff,'numerator':g,'unused_checks':max_t-6}


WEYL=[]
for p in permutations(range(3)):
    parity=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for signs in product([-1,1],repeat=3): WEYL.append((p,signs,parity*signs[0]*signs[1]*signs[2]))


def act(w,v): return tuple(s*v[j] for s,j in zip(w[1],w[0]))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(c,a): return tuple(c*x for x in a)


def lie_data(kind):
    roots=[]
    for i in range(3):
        v=[0,0,0];v[i]=4 if kind=='c3' else 2;roots.append(tuple(v))
        for j in range(i+1,3):
            for s in [-1,1]:
                v=[0,0,0];v[i]=2;v[j]=2*s;roots.append(tuple(v))
    if kind=='c3': return {'rho':(6,4,2),'left':(6,6,6),'right':(8,6,6),'outer':(10,6,2),'roots':roots}
    return {'rho':(5,3,1),'left':(1,1,1),'right':(4,2,0),'outer':(4,2,0),'roots':roots}


def simple(kind,v):
    return (Q(v[0],2),Q(v[0]+v[1],2),Q(sum(v),4 if kind=='c3' else 2))


def freudenthal_tensor(kind,n):
    d=lie_data(kind); lam=scale(n,d['left']); mu=scale(n,d['right']); nu=scale(n,d['outer']);rho=d['rho']
    top=dot(plus(lam,rho),plus(lam,rho))
    @lru_cache(None)
    def multiplicity(v):
        beta=tuple(sorted(map(abs,v),reverse=True))
        if beta != v: return multiplicity(beta)
        delta=simple(kind,tuple(x-y for x,y in zip(lam,beta)))
        if any(x<0 or x.denominator!=1 for x in delta): return 0
        if beta==lam:return 1
        den=top-dot(plus(beta,rho),plus(beta,rho))
        if den<=0:return 0
        total=0
        # The convex hull of W lam is the cube [-lam_1,lam_1]^3
        # for these rectangular highest weights.
        for alpha in d['roots']:
            k=1
            while True:
                gamma=plus(beta,scale(k,alpha))
                if max(map(abs,gamma))>lam[0]: break
                total+=dot(gamma,alpha)*multiplicity(gamma)
                k+=1
        result=Q(2*total,den)
        require(result.denominator==1 and result>=0,'invalid Freudenthal multiplicity')
        return int(result)
    total=0
    for w in WEYL:
        beta=tuple(x-y for x,y in zip(act(w,plus(nu,rho)),plus(mu,rho)))
        total+=w[2]*multiplicity(beta)
    require(total>=0,'negative tensor multiplicity')
    return total,multiplicity.cache_info().currsize


def steinberg_terms(kind):
    d=lie_data(kind);terms=Counter()
    for w in WEYL:
        for v in WEYL:
            a=simple(kind,tuple(x+y-z for x,y,z in zip(act(w,d['left']),act(v,d['right']),d['outer'])))
            b=simple(kind,tuple(x+y-2*z for x,y,z in zip(act(w,d['rho']),act(v,d['rho']),d['rho'])))
            lower=0;upper=None
            for ai,bi in zip(a,b):
                if ai==0:
                    if bi<0: upper=-1
                elif ai>0:
                    q=-bi/ai;lower=max(lower,-((-q.numerator)//q.denominator))
                else:
                    q=-bi/ai;bound=q.numerator//q.denominator;upper=bound if upper is None else min(upper,bound)
            if upper is None or lower<=upper: terms[(a,b)]+=w[2]*v[2]
    return [(c,a,b) for (a,b),c in sorted(terms.items()) if c]


def iscc_source(kind):
    roots=[simple(kind,v) for v in lie_data(kind)['roots']]
    names=[f'x{i}' for i in range(9)];lines=[];terms=steinberg_terms(kind)
    for i,(sign,a,b) in enumerate(terms):
        cons=['n>=0']+[f'{v}>=0' for v in names]
        for j in range(3):
            cons.append(' + '.join(f'{int(2*r[j])}*{v}' for r,v in zip(roots,names) if r[j])+f' = {int(2*a[j])}*n + {int(2*b[j])}')
        lines.append(f'T{i} := card ([n] -> {{ [{",".join(names)}] : {" and ".join(cons)} }});')
    signed=[]
    for i,(c,a,b) in sorted(enumerate(terms), key=lambda item: item[1][0]<0):
        signed += [((' + ' if c>0 else ' - ')+f'T{i}')]*abs(c)
    expr=''.join(signed).removeprefix(' + ').removeprefix(' ')
    lines.append(f'S := {expr};');lines.append('S;')
    if kind=='c3':
        lines += ['E := [n] -> { 1 + 3/4 * n + 1/8 * n^2 : n >= 0 and n % 2 = 0; -1/8 + 1/8 * n^2 : n >= 0 and n % 2 = 1 };']
    else:
        lines += ['E := [n] -> { 1 + 1/4 * n : n >= 0 and n % 4 = 0; 1/2 + 1/4 * n : n >= 0 and n % 4 = 2; 0 : n >= 0 and n % 2 = 1 };']
    lines += ['D := S - E;', 'D;']
    return '\n'.join(lines)+'\n'


def lie_checks(max_n):
    out={}
    for kind in ['c3','b3']:
        rows=[]
        for n in range(max_n+1):
            start=time.monotonic(); val,states=freudenthal_tensor(kind,n)
            expected=(Q(n*n+6*n+8,8) if n%2==0 else Q(n*n-1,8)) if kind=='c3' else (1+n//4 if n%2==0 else 0)
            require(val==expected,f'{kind} character disagreement at n={n}: {val} != {expected}')
            rows.append({'n':n,'freudenthal_weyl':val,'states':states,'seconds':time.monotonic()-start})
            print(kind,rows[-1],flush=True)
        out[kind]={'scaled_epsilon_weights':lie_data(kind),'scale':2,'counts':rows,'steinberg_terms':steinberg_terms(kind)}
    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['lr','lie','iscc']);ap.add_argument('--certificate',type=Path);ap.add_argument('--max',type=int,default=8);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--kind',choices=['c3','b3'],default='c3');args=ap.parse_args()
    if args.mode=='lr': data=raw_lr(json.loads(args.certificate.read_text()),args.max)
    elif args.mode=='lie':data=lie_checks(args.max)
    else:args.out.write_text(iscc_source(args.kind));return
    args.out.write_text(json.dumps(data,indent=2,default=str)+'\n')


if __name__=='__main__':main()
