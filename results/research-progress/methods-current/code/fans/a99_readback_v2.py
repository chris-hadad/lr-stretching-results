"""Independent stdlib exact readback of the two A99 scientific certificates.

Rebuilds all original rhombi directly from triangular-grid coordinates, without
importing Sage, producer code, the canonical hive module, or provider code.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction as Q
import hashlib
import json
from math import gcd,lcm
from pathlib import Path
import time

HERE=Path(__file__).resolve().parent


def dot(a,b):return sum((x*y for x,y in zip(a,b)),Q(0))
def mat(a):return [[Q(x) for x in r] for r in a]
def transpose(a):return list(map(list,zip(*a)))
def mul(a,b):return [[dot(r,c) for c in transpose(b)] for r in a]


def basis(rows):
    out=[];n=len(rows)
    for i,r in enumerate(rows):
        v=list(map(Q,r));c=[Q(int(j==i)) for j in range(n)]
        for p,w,t in out:
            a=v[p]
            if a:v=[x-a*y for x,y in zip(v,w)];c=[x-a*y for x,y in zip(c,t)]
        p=next((j for j,x in enumerate(v) if x),None)
        if p is not None:
            a=v[p];out.append((p,[x/a for x in v],[x/a for x in c]));out.sort(key=lambda x:x[0])
    return out


def express(v,rows):
    original=list(map(Q,v));v=original[:];c=[Q(0)]*len(rows)
    for p,w,t in basis(rows):
        a=v[p]
        if a:v=[x-a*y for x,y in zip(v,w)];c=[x+a*y for x,y in zip(c,t)]
    assert not any(v),'Claimed row-space identity failed'
    assert [sum(c[i]*rows[i][j] for i in range(len(rows))) for j in range(len(rows[0]))]==[Q(x) for x in original]
    return c


def original_rows():
    points=[(i,j) for i in range(1,8) for j in range(1,8) if i+j<=7];idx={p:i for i,p in enumerate(points)}
    def coord(pt):
        a=[0]*43
        if pt in idx:a[idx[pt]]=1;return a
        i,j=pt
        if j==0:
            for k in range(min(i,7)):a[29+k]=1
        elif i==0:
            for k in range(j):a[21+k]=1
        else:
            assert i+j==8
            for k in range(7):a[29+k]=1
            for k in range(min(j,7)):a[36+k]=1
        return a
    rows=[]
    for i in range(8):
        for j in range(8):
            if i+j>7:continue
            triples=[]
            if i+j+2<=8:triples.append([((i+1,j),1),((i,j+1),1),((i,j),-1),((i+1,j+1),-1)])
            if j>=1:triples.append([((i,j),1),((i+1,j),1),((i,j+1),-1),((i+1,j-1),-1)])
            if i>=1:triples.append([((i,j),1),((i,j+1),1),((i+1,j),-1),((i-1,j+1),-1)])
            for v in triples:rows.append([sum(s*coord(p)[k] for p,s in v) for k in range(43)])
    assert len(rows)==84
    return rows


def verify_primal(G,h,E,f,x):
    assert all(dot(r,x)>=Q(v) for r,v in zip(G,h))
    assert all(dot(r,x)==Q(v) for r,v in zip(E,f))


def verify_dual(G,E,c,y,z):
    assert all(v>=0 for v in y.values())
    got=[sum(v*G[i][j] for i,v in y.items())+sum(v*E[i][j] for i,v in z.items()) for j in range(len(c))]
    assert got==list(c)


def main():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--results',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    RAW=args.results.resolve()
    t=time.monotonic();frozen=json.loads((HERE/'FROZEN-v1.json').read_text())
    for pin in frozen['sources']:
        data=(HERE/pin['path']).read_bytes();assert len(data)==pin['bytes'] and hashlib.sha256(data).hexdigest()==pin['sha256']
    rows=original_rows();A=[r[:21] for r in rows];B=[r[21:] for r in rows];out=[]
    for mask,target,summands in [(158621,57,[44,45]),(580341,42,[54,58])]:
        source=json.loads((HERE/f'chart-{mask}-source.json').read_text());r=source['record']
        # The complete copied record is bound by FROZEN-v1.json above; original census-line hashes remain source provenance.
        j=json.loads((RAW/f'fan-{mask}-result-v3.json').read_text());verification=json.loads((RAW/f'verify-{mask}-result-v1.json').read_text())['verification']
        assert mat(j['full_original_A'])==A and mat(j['full_original_B'])==B
        K=mat(j['K']);N=mat(j['chart_N']);D=mat(j['chart_D']);T=mat(j['offset_T']);I=r['I'];E0=mat(j['boundary_E'])
        assert mul(A,K)==N
        assert [[x+y for x,y in zip(u,v)] for u,v in zip(mul(A,T),B)]==D
        assert len(basis([A[i] for i in I]))==17 and not any(x for row in mul([A[i] for i in I],K) for x in row)
        parent=list(range(23))
        def find(x):
            while parent[x]!=x:x=parent[x]
            return x
        for bit in range(21):
            if mask>>bit&1:
                block,k=divmod(bit,7);i=[0,8,15][block]+k
                other=i+1 if block==0 or k<6 else 22
                parent[find(i)]=find(other)
        classes=sorted({find(i) for i in range(22)}-{find(22)})
        block_map=[[int(find(i)==c) for c in classes] for i in range(22)]
        integral_offset=mul(T,block_map)
        assert all(x.denominator==1 for row in integral_offset for x in row)

        selector=mat(j['chart']['integer_left_inverse']);assert mul(selector,K)==[[int(i==k) for k in range(4)] for i in range(4)]
        xint=list(map(Q,r['xint']));b=list(map(Q,r['b']));sl=[dot(a,xint)+dot(bb,b) for a,bb in zip(A,B)]
        assert min(sl)>=0 and {i for i,v in enumerate(sl) if not v}==set(I)
        eqs=[rows[i] for i in I]+[[0]*21+row for row in E0]
        original=[rows[target][j]-sum(rows[k][j] for k in summands) for j in range(43)]
        coeff=express(original,eqs)
        assert len(basis([N[i] for i in source['target_rows']]))==3
        assert len(basis([N[i] for i in source['target_rows']+summands]))==4
        k1=j['k1'];kr=k1['result'];GG=mat(k1['G']);EE=mat(k1['E'])
        yy={int(k):Q(v) for k,v in kr['y'].items()};zz={int(k):Q(v) for k,v in kr['z'].items()}
        verify_dual(GG,EE,[Q(0)]*31,yy,zz)
        assert sum(v*Q(k1['h'][i]) for i,v in yy.items())+sum(v*Q(k1['f'][i]) for i,v in zz.items())==1
        f=j['fan'];G=mat(f['G']);E=mat(f['E']);a=list(map(Q,f['functional']))
        dual=f['dual'];y={int(k):Q(v) for k,v in dual['inequality_multipliers'].items()};z={int(k):Q(v) for k,v in dual['equality_multipliers'].items()};verify_dual(G,E,a,y,z)
        norm=list(map(Q,verification['normalization_form']));lp=verification['normalized_c1_per_accounted_edge_length_lp'];x=list(map(Q,lp['x']))
        verify_primal(G,[0]*len(G),E+[norm],[0]*len(E)+[1],x)
        ylp={int(k):Q(v) for k,v in lp['y'].items()};zlp={int(k):Q(v) for k,v in lp['z'].items()};verify_dual(G,E+[norm],a,ylp,zlp)
        assert zlp[len(E)]==Q(lp['objective'])==dot(a,x)>0
        dc=j['dc_legal_lift'];NF=mat(dc['facet_normals']);DF=mat(dc['facet_boundary_map']);C=mat(dc['cotight_relations'])
        assert len(NF)-len(basis(C))==int(dc['support_dimension'])
        for v in dc['deformation_rays']:
            assert v['lift']['status']=='EXACT_FEASIBLE';verify_primal(mat(v['G']),v['h'],mat(v['E']),v['f'],list(map(Q,v['lift']['x'])))
        for v in verification['boundary_generator_two_model_checks']:
            assert v['chart_counts']==v['raw_tableau_counts']
            coeffs=list(map(Q,v['coefficients']));assert all(c>=0 for c in coeffs)
            for stretch,value in enumerate(v['chart_counts']):assert sum(c*stretch**i for i,c in enumerate(coeffs))==value
            bb=list(map(Q,v['lambda']+v['mu'][:-1]+v['nu'][:-1]));assert (coeffs[1] if len(coeffs)>1 else 0)==dot(a,bb)
        out.append({'mask':mask,'original_slack_identity':{'target':target,'positive_summands':summands,'forced_row_coefficients':{str(I[i]):str(v) for i,v in enumerate(coeff[:len(I)]) if v},'boundary_equality_coefficients':{str(i-len(I)):str(v) for i,v in enumerate(coeff) if i>=len(I) and v}},'integer_boundary_block_map':block_map,'integral_offset_on_blocks':[[str(x) for x in row] for row in integral_offset],'integer_affine_offset_for_every_integral_mask_boundary':True,'target_rank':3,'closed_rank':4,'normalized_c1_minimum':lp['objective'],'boundary_generators':len(f['rays']),'legal_deformation_lifts':len(dc['deformation_rays'])})
    result={'schema':'a99-independent-stdlib-readback/v2','status':'PASS','original_rhombi_rebuilt':84,'cases':out,'seconds':time.monotonic()-t,'imports':'Python standard library only; no producer or Sage imports.'}
    with args.out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':main()
