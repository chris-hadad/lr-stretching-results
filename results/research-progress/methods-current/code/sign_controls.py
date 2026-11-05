#!/usr/bin/env python3
"""Root-authored complete finite controls; no provider program imports."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse, fractions, hashlib, itertools, json, math, resource, signal, time
from pathlib import Path
Q=fractions.Fraction

def compositions(n,m):
    if m==1:
        yield (n,);return
    for x in range(n+1):
        for tail in compositions(n-x,m-1):yield (x,)+tail

def multinomial(n,a):
    if any(x<0 for x in a) or sum(a)!=n:return 0
    out=math.factorial(n)
    for x in a:out//=math.factorial(x)
    return out

def mul(a,b):
    out={}
    for x,c in a.items():
        for y,d in b.items():
            e=tuple(u+v for u,v in zip(x,y));out[e]=out.get(e,Q(0))+c*d
    return out

def evaluate(p,x):return sum((c*math.prod(z**e for z,e in zip(x,a)) for a,c in p.items()),Q(0))

def verify(p,r,N,m):
    slots=list(compositions(r,m));targets=list(compositions(N,m))
    assert len(slots)==math.comb(r+m-1,m-1)
    b={a:Q(p.get(a,0),multinomial(r,a)) for a in slots};D=max(b.values())-min(b.values())
    S={tuple(int(i==j) for i in range(m)):Q(1) for j in range(m)}
    product=dict(p)
    for _ in range(N-r):product=mul(product,S)
    rows=[]
    collision=Q(0) if r==0 else 1-Q(math.prod(range(N-r+1,N+1)),N**r)
    for alpha in targets:
        terms=[Q(p.get(beta,0))*multinomial(N-r,tuple(x-y for x,y in zip(alpha,beta))) for beta in slots]
        c=sum(terms,Q(0));assert c==product.get(alpha,0)
        B=c/multinomial(N,alpha)
        value=evaluate(p,tuple(Q(x,N) for x in alpha)) if N else p.get((0,)*m,Q(0))
        error=abs(B-value);assert error<=D*collision
        if r:
            hyper=sum((b[beta]*math.prod(math.comb(x,y) if y<=x else 0 for x,y in zip(alpha,beta)) for beta in slots),Q(0))/math.comb(N,r)
            assert hyper==B
        rows.append({'alpha':alpha,'coefficient':str(c),'normalized':str(B),'value':str(value),'error':str(error),'bound':str(D*collision),'complete_source_contributions':[str(x) for x in terms]})
    return D,rows

def main():
    a=argparse.ArgumentParser();a.add_argument('--output',required=True);args=a.parse_args()
    signal.alarm(10);start=time.monotonic();out=Path(args.output);out.mkdir(parents=True,exist_ok=False)
    G={(3,0,0):Q(1),(0,3,0):Q(2),(0,0,3):Q(4),(1,1,1):Q(-6)}
    S3={a:Q(multinomial(3,a)) for a in compositions(3,3)}
    P={a:2*G.get(a,Q(0))+S3[a] for a in S3}
    polys={'G2':G,'xyz':{(1,1,1):Q(1)},'2G2+S3':P,'signed_cubic':{(3,0,0):Q(1),(0,3,0):Q(-1)}}
    populations=[];total=0
    for name,p in polys.items():
        for N in range(3,13):
            D,rows=verify(p,3,N,3);total+=len(rows)
            signs={k:sum((Q(x['coefficient'])>0 if k=='positive' else Q(x['coefficient'])<0 if k=='negative' else Q(x['coefficient'])==0) for x in rows) for k in ('negative','zero','positive')}
            if name=='G2':assert signs['negative']>0 and signs['positive']>0
            if name=='2G2+S3':
                assert D==10
                if N==3:assert signs['negative']>0
                if N==4:assert signs['negative']==0 and signs['zero']==3
                if N>=5:assert signs['negative']==signs['zero']==0
            populations.append({'name':name,'N':N,'source_slot_count':10,'D':str(D),'signs':signs,'rows':rows})
    # All elementary degeneracies are entire tiny coefficient domains.
    edge=[]
    for m,r,N,p in [(1,0,0,{(0,):Q(3)}),(3,0,2,{(0,0,0):Q(0)}),(3,1,4,{(1,0,0):Q(-2),(0,1,0):Q(1)}),(1,4,7,{(4,):Q(5)}),(2,2,2,{(2,0):Q(1),(1,1):Q(-2),(0,2):Q(1)})]:
        D,rows=verify(p,r,N,m);edge.append({'m':m,'r':r,'N':N,'D':str(D),'rows':rows})
    _,xyz=verify(polys['xyz'],3,3,3);bad=next(x for x in xyz if x['alpha']==(1,1,1))
    assert bad['error']=='7/54' and bad['bound']=='7/54' and Q(bad['error'])>0
    assert all(z**3!=2 for z in (-2,-1,1,2))
    result={'schema':'a94-root-sign-controls/v1','status':'PASS','source':{'path':str(Path(__file__).resolve()),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},'complete_main_populations':len(populations),'complete_main_coefficients':total,'complete_main_source_contributions':10*total,'edge_domains':edge,'zero_slot_mutant_refuted':bad,'rational_root_candidates_refused':[-2,-1,1,2],'full_provider_arrays_replayed':False,'LR_calls':0,'new_ordinary_originals':0,'scientific_scope':'Exact finite synthetic polynomial controls only; infinite theorem is separately proved.','seconds':time.monotonic()-start,'self_peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    body=json.dumps(populations,indent=2)+'\n';assert len(body)<4*2**20
    (out/'COEFFICIENTS.json').write_text(body);result['arrays']={'path':str(out/'COEFFICIENTS.json'),'bytes':len(body.encode()),'sha256':hashlib.sha256(body.encode()).hexdigest()}
    (out/'RESULT.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['edge_domains','zero_slot_mutant_refuted','arrays']}))
if __name__=='__main__':main()
