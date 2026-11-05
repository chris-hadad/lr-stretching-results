"""A99 bounded exact actual-hive cone and actual-boundary investigation.

Root-authored source mathematics; imports only Sage and two explicitly pinned
campaign-owned arithmetic modules. Returned/provider programs remain inert.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from math import gcd, lcm
from pathlib import Path
import time

from sage.all import QQ, ZZ, matrix, vector, Polyhedron
from scipy.optimize import linprog
import numpy as np

HERE = Path(__file__).resolve().parent


def plain(x):
    if isinstance(x, dict):
        return {str(k): plain(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [plain(v) for v in x]
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x
    if isinstance(x, (type(QQ(0)), type(ZZ(0)), Fraction)):
        return str(x)
    if hasattr(x, 'rows'):
        return plain(x.rows())
    if hasattr(x, 'list'):
        return plain(x.list())
    return str(x)


def save(path, obj):
    with Path(path).open('x') as f:
        json.dump(plain(obj), f, indent=2)
        f.write('\n')


def pinned_module(path, name, frozen):
    pin = next(p for p in frozen['sources'] if p['path'] == str(path.relative_to(HERE)))
    data = path.read_bytes()
    assert len(data) == pin['bytes'] and hashlib.sha256(data).hexdigest() == pin['sha256']
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def prim(row):
    row = list(map(QQ, row))
    den = lcm(*(int(v.denominator()) for v in row))
    ints = [int(v * den) for v in row]
    g = gcd(*ints)
    return tuple(v // g for v in ints) if g else tuple(ints)


def mm(rows, n):
    return matrix(QQ, rows) if rows else matrix(QQ, 0, n)


def propose_exact(G, h, E, f, c, dual=True):
    """Float proposals, exact rational feasibility and optimum certificates."""
    n = len(c)
    G, E = mm(G, n), mm(E, n)
    h, f, c = vector(QQ, h), vector(QQ, f), vector(QQ, c)
    a = linprog(np.array(c, dtype=float),
                A_ub=-np.array(G, dtype=float) if G.nrows() else None,
                b_ub=-np.array(h, dtype=float) if G.nrows() else None,
                A_eq=np.array(E, dtype=float) if E.nrows() else None,
                b_eq=np.array(f, dtype=float) if E.nrows() else None,
                bounds=[(None, None)] * n, method='highs',
                options={'time_limit': 30.0, 'threads': 1})
    if not a.success:
        return {'status': 'PROPOSAL_' + str(a.status), 'message': a.message}
    tight = [i for i, v in enumerate(np.array(G, dtype=float) @ a.x - np.array(h, dtype=float))
             if abs(v) < 1e-7]
    A = E.stack(G.matrix_from_rows(tight))
    b = vector(QQ, list(f) + [h[i] for i in tight])
    try:
        x = A.solve_right(b)
    except ValueError:
        return {'status': 'EXACT_PRIMAL_RECOVERY_FAILED'}
    if any(v < 0 for v in G*x-h) or E*x != f:
        # Recover the floating candidate rationally when the active set has
        # free coordinates whose zero choice leaves the feasible region.
        x = vector(QQ, [Fraction(float(v)).limit_denominator(10**8) for v in a.x])
    if any(v < 0 for v in G*x-h) or E*x != f:
        return {'status': 'EXACT_PRIMAL_CHECK_FAILED'}
    out = {'status': 'EXACT_FEASIBLE', 'x': x, 'objective': c*x,
           'tight': [i for i, v in enumerate(G*x-h) if v == 0]}
    if not dual:
        return out
    ys = [i for i, v in enumerate(a.ineqlin.marginals) if abs(v) > 1e-8]
    zs = [i for i, v in enumerate(a.eqlin.marginals) if abs(v) > 1e-8]
    columns = [G.row(i) for i in ys] + [E.row(i) for i in zs]
    if not columns and not any(c):
        out.update(status='EXACT_OPTIMUM', y={}, z={}, dual_value=QQ(0))
        return out
    try:
        coeff = matrix(QQ, columns).transpose().solve_right(c)
    except ValueError:
        return out
    if any(v < 0 for v in coeff[:len(ys)]):
        return out
    y = {i: coeff[j] for j, i in enumerate(ys) if coeff[j]}
    z = {i: coeff[len(ys)+j] for j, i in enumerate(zs) if coeff[len(ys)+j]}
    value = sum(y[i]*h[i] for i in y) + sum(z[i]*f[i] for i in z)
    assert sum((v*G.row(i) for i, v in y.items()), vector(QQ, n)) + sum((v*E.row(i) for i, v in z.items()), vector(QQ, n)) == c
    if value == c*x:
        out.update(status='EXACT_OPTIMUM', y=y, z=z, dual_value=value)
    return out


def farkas(G, h, E, f):
    n = len(G[0])
    m, k = len(G), len(E)
    F = [[G[i][j] for i in range(m)] + [E[i][j] for i in range(k)] for j in range(n)]
    F.append(list(h) + list(f))
    bounds = [[int(i == j) for j in range(m+k)] for i in range(m)]
    r = propose_exact(bounds, [0]*m, F, [0]*n+[1], [0]*(m+k), dual=False)
    if r['status'] == 'EXACT_FEASIBLE':
        return {'status': 'EXACT_FARKAS_INFEASIBLE',
                'y': {i: r['x'][i] for i in range(m) if r['x'][i]},
                'z': {i: r['x'][m+i] for i in range(k) if r['x'][m+i]},
                'contradiction': '0 >= 1'}
    return r


def boundary_rows(mask):
    gaps = []
    for block, start in enumerate([0, 8, 15]):
        for j in range(7):
            row = [0]*22
            row[start+j] = 1
            if block == 0 or j < 6:
                row[start+j+1] = -1
            gaps.append(row)
    E = [gaps[i] for i in range(21) if mask >> i & 1]
    E.append([1]*8+[-1]*14)
    legal = [row for i, row in enumerate(gaps) if not (mask >> i & 1)]
    legal.append([int(i == 7) for i in range(22)])
    return mm(E, 22), mm(legal, 22), gaps


def reconstruct(source, hive):
    r = source['record']
    A0, B0, dim = hive.hive_linear_system(8)
    A = matrix(QQ, A0)
    pad = matrix(QQ, 24, 22)
    for j in range(8): pad[j,j] = 1
    for j in range(7): pad[8+j,8+j] = 1; pad[16+j,15+j] = 1
    B = matrix(QQ, B0)*pad
    assert dim == 21 and A.nrows() == 84
    b = vector(QQ, r['b'])
    E, legal, gaps = boundary_rows(r['mask'])
    H = E.right_kernel().basis_matrix().transpose()
    K = matrix(QQ, r['chart']['K']).transpose()
    I = r['I']; AI=A.matrix_from_rows(I); BI=B.matrix_from_rows(I)
    x0 = vector(QQ, r['chart']['x0'])
    assert K.dimensions() == (21,4) and AI.rank() == 17 and AI*K == 0
    selector = []
    for j in range(4):
        p = next(i for i in range(21) if abs(K[i,j]) == 1 and sum(bool(K[i,k]) for k in range(4)) == 1)
        selector.append([K[p,j]*int(i==p) for i in range(21)])
    Q = matrix(QQ, selector)
    assert Q*K == matrix.identity(QQ,4)
    assert AI*x0+BI*b == 0
    y = vector(QQ,r['y'])
    assert min(y)>0 and y*AI==0 and y*BI*H==0
    assert E*b == 0 and min(legal*b)>=0
    xi=vector(QQ,r['xint']); slack=A*xi+B*b
    assert set(i for i,v in enumerate(slack) if v==0)==set(I) and min(slack)>=0
    independent=list(AI.transpose().pivots())
    W=AI.matrix_from_rows(independent).stack(Q)
    T=W.inverse()*(-BI.matrix_from_rows(independent)).stack(matrix(QQ,4,22))
    assert (AI*T+BI)*H == 0
    N=A*K;D=A*T+B
    return dict(A=A,B=B,b=b,E=E,legal=legal,H=H,K=K,Q=Q,T=T,N=N,D=D,I=I,
                proof={'original_rows':84,'ambient_coordinates':21,'actual_dimension':4,
                       'kernel_rank':K.rank(),'forced_rank':AI.rank(),'integer_left_inverse':Q,
                       'positive_forcing_multiplier':y,'relative_interior':xi,
                       'boundary_span_dimension':H.ncols(),'all_forced_rows_uniform_on_mask':True})


def k1_test(data, targets):
    N,D,E,legal=data['N'],data['D'],data['E'],data['legal']
    direction=N.matrix_from_rows(targets).right_kernel().basis_matrix()
    assert direction.nrows()==1
    d=vector(QQ,prim(direction.row(0)))
    # variables: b[22], target endpoint z[4], strict interior w[4], length t.
    G=[];h=[];labels=[]
    for row in range(84):
        G.append(list(D.row(row))+list(N.row(row))+[0]*5);h.append(0);labels.append(['endpoint',row])
        G.append(list(D.row(row))+list(N.row(row))+[0]*4+[N.row(row)*d]);h.append(0);labels.append(['other_endpoint',row])
        G.append(list(D.row(row))+[0]*4+list(N.row(row))+[0]);h.append(0 if row in data['I'] else 1);labels.append(['fiber_relative_interior',row])
    for i,row in enumerate(legal.rows()):
        G.append(list(row)+[0]*9);h.append(0 if i==legal.nrows()-1 else 1);labels.append(['boundary_legal',i])
    G.append([0]*30+[1]);h.append(1);labels.append(['positive_length'])
    eq=[list(row)+[0]*9 for row in E.rows()]
    eq += [list(D.row(i))+list(N.row(i))+[0]*5 for i in targets]
    f=[0]*len(eq)
    result=propose_exact(G,h,eq,f,[0]*31,dual=False)
    if result['status']!='EXACT_FEASIBLE':
        result=farkas(G,h,eq,f)
    return dict(result=result,G=G,h=h,E=eq,f=f,row_labels=labels,edge_direction=d,
                target_rows=targets,claim='Complete legal exact-gap stratum with actual dimension four; no support-chamber assumption.')


def normal_cells(U):
    """Exact pulling triangulation of a pointed rank-three normal cone."""
    cone=Polyhedron(rays=[list(u) for u in U],base_ring=QQ,backend='ppl')
    assert cone.dim()==3 and not cone.lines_list()
    ext=sorted(prim(v) for v in cone.rays_list())
    base=ext[0]
    cells=[]
    for f in cone.faces(2):
        rays=sorted(prim(v.vector()) for v in f.ambient_Vrepresentation() if v.is_ray())
        if base not in rays:
            assert len(rays)==2
            cells.append(tuple([base]+rays))
    assert cells
    # Cross-section fan check: every facet not containing the pulling ray
    # contributes once. Existing extreme rays only; no inserted directions.
    return ext,cells


def alpha_function(local):
    @lru_cache(None)
    def alpha(U):
        ext,cells=normal_cells(U)
        terms=[]
        for cell in cells:
            geom=local.cone_geometry(cell)
            gram=local.multiply(geom['basis'],local.transpose(geom['basis']))
            metric=local.inverse(gram)
            value=local.generic_cone_values(geom,metric)[0][1]
            terms.append((cell,QQ(value.numerator)/value.denominator))
        return sum(v for _,v in terms),dict(extreme_rays=ext,cells=terms,metric='standard Euclidean on the fixed saturated Z4 chart')
    return alpha


def fan_cell(data, b, alpha):
    N,D=data['N'],data['D'];rhs=D*b
    P=Polyhedron(ieqs=[[rhs[i]]+list(N.row(i)) for i in range(84)],base_ring=QQ,backend='ppl')
    assert P.dim()==4 and not P.rays_list() and not P.lines_list()
    vertices=sorted(tuple(v) for v in P.vertices_list())
    maps=[];tight_rosters=[];G=set();eq=set(tuple(row) for row in data['E'].rows())
    for v in vertices:
        tight=[i for i,w in enumerate(N*vector(QQ,v)+rhs) if w==0]
        basis=[]
        for i in tight:
            if N.matrix_from_rows(basis+[i]).rank()>len(basis):basis.append(i)
            if len(basis)==4:break
        M=-N.matrix_from_rows(basis).inverse()*D.matrix_from_rows(basis)
        assert M*b==vector(QQ,v)
        S=N*M+D
        G.update(prim(row) for row in S.rows() if any(row))
        eq.update(prim(S.row(i)) for i in tight if any(S.row(i)))
        maps.append(M);tight_rosters.append(tight)
    G.update(prim(row) for row in data['legal'].rows())
    E=mm(sorted(eq),22)
    H=E.right_kernel().basis_matrix().transpose()
    cone=Polyhedron(ieqs=[[0]+list(vector(QQ,g)*H) for g in sorted(G)],base_ring=QQ,backend='ppl')
    assert not cone.lines_list()
    rays=[H*vector(QQ,prim(r)) for r in cone.rays_list()]
    edges=[];functional=vector(QQ,22)
    vind={v:i for i,v in enumerate(vertices)}
    for face in P.faces(1):
        ends=sorted(tuple(v.vector()) for v in face.ambient_Vrepresentation() if v.is_vertex())
        assert len(ends)==2
        ia,ib=[vind[v] for v in ends];delta=vector(QQ,ends[1])-vector(QQ,ends[0]);u=vector(QQ,prim(delta))
        k=next(i for i,x in enumerate(u) if x);length=delta[k]/u[k];assert length>0
        length_form=(maps[ib].row(k)-maps[ia].row(k))/u[k]
        assert length_form*b==length
        tight=sorted(set(tight_rosters[ia])&set(tight_rosters[ib]))
        U=tuple(sorted(set(prim(N.row(i)) for i in tight if any(N.row(i)))))
        assert mm(U,4).rank()==3
        a,triang=alpha(U);functional+=a*length_form
        edges.append(dict(ends=[ia,ib],primitive_direction=u,length=length,length_form=length_form,
                          tight_original_rows=tight,normal_cone=U,alpha=a,triangulation=triang))
    # Exact all-generator all-row readback, and vertex equality at every ray.
    ray_records=[]
    for r in rays:
        assert min(vector(QQ,g)*r for g in G)>=0 and E*r==0
        actual=Polyhedron(ieqs=[[v]+list(N.row(i)) for i,v in enumerate(D*r)],base_ring=QQ,backend='ppl')
        predicted=set(tuple(M*r) for M in maps)
        assert set(tuple(v) for v in actual.vertices_list()).issubset(predicted)
        hull=Polyhedron(vertices=list(predicted),base_ring=QQ,backend='ppl')
        assert hull==actual
        ray_records.append(dict(boundary=r,dimension=actual.dim(),c1_functional=functional*r,vertices=actual.vertices_list()))
    GG=sorted(G);ee=list(E.rows())
    # Farkas form identity a=G^T y+E^T z, y>=0.
    m,k=len(GG),len(ee)
    dual_eq=[[GG[i][j] for i in range(m)]+[ee[i][j] for i in range(k)] for j in range(22)]
    nonneg=[[int(i==j) for j in range(m+k)] for i in range(m)]
    cert=propose_exact(nonneg,[0]*m,dual_eq,list(functional),[0]*(m+k),dual=False)
    if cert['status']=='EXACT_FEASIBLE':
        x=cert.pop('x');cert.update(status='EXACT_NONNEGATIVE_BOUNDARY_DUAL',
            inequality_multipliers={i:x[i] for i in range(m) if x[i]},
            equality_multipliers={i:x[m+i] for i in range(k) if x[m+i]})
    return dict(polytope=P,b=b,vertices=vertices,maps=maps,tight=tight_rosters,edges=edges,
                G=GG,E=E,H=H,rays=ray_records,functional=functional,dual=cert,
                c1=functional*b,cone_dimension=cone.dim())


def dc_and_lift(data,fan):
    N,D=data['N'],data['D'];vertices=fan['vertices'];tight=fan['tight']
    facetsets={}
    for i in range(84):
        vv=[j for j in range(len(vertices)) if i in tight[j]]
        if not vv or not any(N.row(i)):continue
        origin=vector(QQ,vertices[vv[0]])
        dim=mm([vector(QQ,vertices[j])-origin for j in vv[1:]],4).rank()
        if dim==3:facetsets.setdefault(tuple(vv),i)
    F=sorted(facetsets.values());NF=N.matrix_from_rows(F);DF=D.matrix_from_rows(F);m=len(F)
    relations=[];vertexmaps=[]
    for j,v in enumerate(vertices):
        active=[k for k,i in enumerate(F) if i in tight[j]]
        M=NF.matrix_from_rows(active)
        for rel in M.left_kernel().basis():
            row=[QQ(0)]*m
            for k,a in enumerate(active):row[a]=rel[k]
            relations.append(row)
        basis=[]
        for k in active:
            if NF.matrix_from_rows(basis+[k]).rank()>len(basis):basis.append(k)
            if len(basis)==4:break
        select=matrix(QQ,[[int(k==i) for k in range(m)] for i in basis])
        vertexmaps.append(-NF.matrix_from_rows(basis).inverse()*select)
    C=mm(relations,m);L=C.right_kernel().basis_matrix().transpose()
    S=NF.augment(DF*data['H'])
    containment=(C*S==0)
    result={'facet_original_rows':F,'facet_normals':NF,'facet_boundary_map':DF,
            'cotight_relations':C,'support_dimension':L.ncols(),'slice_dimension':S.rank(),
            'full_stratum_slice_contained':containment,'DC':containment and S.rank()==L.ncols(),
            'generic_in_full_stratum':fan['H'].ncols()==data['H'].ncols()}
    gauge=list(NF.transpose().pivots())[:4]
    assert NF.matrix_from_rows(gauge).rank()==4
    gauge_rows=[[int(k==i) for k in range(m)] for i in gauge]
    W=C.stack(mm(gauge_rows,m));HD=W.right_kernel().basis_matrix().transpose()
    deformations=[]
    for M in vertexmaps:
        deformations.extend((NF*M+matrix.identity(QQ,m)).rows())
    defcone=Polyhedron(ieqs=[[0]+list(g*HD) for g in deformations],base_ring=QQ,backend='ppl')
    assert not defcone.lines_list()
    result.update(deformation_dimension=defcone.dim(),translation_gauge=gauge)
    lifts=[]
    for ray in defcone.rays_list():
        c=HD*vector(QQ,prim(ray));shape_vertices=sorted(set(tuple(M*c) for M in vertexmaps))
        G=[];h=[]
        for v in shape_vertices:
            for i in range(84):G.append(list(D.row(i))+list(N.row(i)));h.append(-N.row(i)*vector(QQ,v))
        for row in data['legal'].rows():G.append(list(row)+[0]*4);h.append(0)
        E=[list(row)+[0]*4 for row in data['E'].rows()]
        eqrhs=[0]*len(E)
        E.extend(list(DF.row(i))+list(NF.row(i)) for i in range(m));eqrhs.extend(c)
        lift=propose_exact(G,h,E,eqrhs,[0]*26,dual=False)
        if lift['status']!='EXACT_FEASIBLE':lift=farkas(G,h,E,eqrhs)
        lifts.append({'support_ray':c,'shape_vertices':shape_vertices,'lift':lift,'G':G,'h':h,'E':E,'f':eqrhs})
    result['deformation_rays']=lifts
    result['all_deformation_rays_have_legal_lifts']=all(x['lift']['status']=='EXACT_FEASIBLE' for x in lifts)
    result['kernel_repair']='All 22 boundary variables and all four translations unrestricted in each exact feasibility system; no kernel direction discarded.'
    return result


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--mask',type=int,choices=[158621,580341],required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--stage',choices=['k1','fan'],default='k1');args=ap.parse_args()
    start=time.monotonic();frozen=json.loads((HERE/'FROZEN-v1.json').read_text())
    hive=pinned_module(HERE/'lib/hive.py','a99_hive',frozen)
    source=json.loads((HERE/f'chart-{args.mask}-source.json').read_text())
    data=reconstruct(source,hive)
    out={'schema':'a99-actual-boundary-science/v1','mask':args.mask,'stage':args.stage,'chart':data['proof'],
         'full_original_A':data['A'].rows(),'full_original_B':data['B'].rows(),
         'K':data['K'].rows(),'offset_T':data['T'].rows(),'chart_N':data['N'].rows(),'chart_D':data['D'].rows(),
         'boundary_E':data['E'].rows(),'boundary_legal':data['legal'].rows()}
    k1=k1_test(data,source['target_rows']);out['k1']=k1
    relations=[]
    for target in source['target_rows']:
        for i,j in itertools.combinations([k for k in range(84) if k not in data['I'] and k!=target],2):
            if data['N'].row(i)+data['N'].row(j)==data['N'].row(target) and (data['D'].row(i)+data['D'].row(j)-data['D'].row(target))*data['H']==0:
                relations.append({'target':target,'summands':[i,j],'positive_slack_identity_on_mask':True,'target_rank':data['N'].matrix_from_rows(source['target_rows']).rank(),'closed_rank':data['N'].matrix_from_rows(source['target_rows']+[i,j]).rank()})
    out['closure_relations']=relations
    print('K1',args.mask,k1['result']['status'],flush=True)
    if args.stage=='fan':
        local=pinned_module(HERE/'lib/local_cones.py','a99_alpha3',frozen)
        alpha=alpha_function(local)
        # Two exact simplicial controls, independent of source table values.
        assert alpha(((1,0,0,0),(0,1,0,0),(0,0,1,0)))[0]==QQ(1)/8
        assert alpha(((2,-1,-1,0),(1,-2,0,0),(1,-1,0,0)))[0]==-QQ(55)/1008
        b=data['b']
        if k1['result']['status']=='EXACT_FEASIBLE':
            b=vector(QQ,k1['result']['x'][:22]);den=lcm(*(int(v.denominator()) for v in b));b=den*b
        # Deterministic interior perturbation in the exact mask span.
        H=data['H']; delta=H*vector(QQ,[2**j+3*j+1 for j in range(H.ncols())])
        denom=lcm(*(int(v.denominator()) for v in delta));delta=denom*delta
        multiplier=100003
        generic_b=multiplier*b+delta
        witness=multiplier*vector(QQ,source['record']['xint'])+data['T']*delta
        assert min(data['A']*witness+data['B']*generic_b)>=0 and min(data['legal']*generic_b)>=0
        b=generic_b
        fan=fan_cell(data,b,alpha)
        out['dc_legal_lift']=dc_and_lift(data,fan)
        out['fan']={k:v for k,v in fan.items() if k not in ('polytope','maps','H','E')}
        out['fan']['vertex_maps']=[M.rows() for M in fan['maps']];out['fan']['E']=fan['E'].rows()
        print('FAN',args.mask,'vertices',len(fan['vertices']),'edges',len(fan['edges']),'rays',len(fan['rays']),'c1',fan['c1'],'dual',fan['dual']['status'],flush=True)
        if fan['c1']<0 or any(r['c1_functional']<0 for r in fan['rays']):
            save(args.out.with_name('ALARM-'+args.out.name),{'reason':'Whole c1 BV functional negative; requires independent confirmation','result':out})
            raise RuntimeError('ALARM stop')
    out['seconds']=time.monotonic()-start
    save(args.out,out)


if __name__=='__main__': main()
