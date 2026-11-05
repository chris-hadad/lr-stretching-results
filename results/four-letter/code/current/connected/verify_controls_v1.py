"""Independent full rising-product, direct-kernel and guard-failure controls."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from reconstruct_v1 import *

def rfload(v):return RF(list(map(F,v['numerator'])),list(map(F,v['denominator'])))

def check_literal(m,S,U,D,rows):
    outer=[m*S+6*U,m*S+5*U,m*S+4*U,m*S+3*U,m*S+D]+[(m-j)*S for j in range(1,m)]
    inner=[m*S+3*U,m*S+2*U,m*S+U,m*S]+[(m-1-j)*S for j in range(m)]
    content=[(m-3)*S+6*U,S+3*U,S+2*U,S+U+D]
    assert len(rows)==m+4
    assert [sum(r) for r in rows]==[a-b for a,b in zip(outer,inner)]
    assert [sum(r[k] for r in rows) for k in range(4)]==content
    bad=[];slacks=[]
    for i,row in enumerate(rows):
        for k,v in enumerate(row):
            if v<0:bad.append(('entry',i+1,k+1,str(v)))
        for k in range(3):
            v=sum(rows[j][k] for j in range(i))-sum(rows[j][k+1] for j in range(i+1))
            slacks.append(('ballot',i+1,k+1,str(v)))
            if v<0:bad.append(('ballot',i+1,k+1,str(v)))
        if i:
            for k in range(4):
                v=inner[i-1]-inner[i]+sum(rows[i-1][:k])-sum(row[:k+1]);slacks.append(('column',i+1,k+1,str(v)))
                if v<0:bad.append(('column',i+1,k+1,str(v)))
    return dict(outer=list(map(str,outer)),inner=list(map(str,inner)),content=list(map(str,content)),rows=[[str(v) for v in row] for row in rows],negative_slacks=bad,all_slacks=slacks)


def main():
    p=argparse.ArgumentParser();p.add_argument('--finite',type=Path,required=True);p.add_argument('--symbolic',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    dest=a.output.resolve();dest.mkdir(parents=True,exist_ok=False)
    fields=json.loads((a.finite/'FIELDS.json').read_text());sym=json.loads((a.symbolic/'SYMBOLIC.json').read_text());rows=layouts()
    assert len(rows)==208
    byid={r['id']:r for r in sym['linear_rows']}
    # The third, rising-product full construction compares ALL moment fields.
    lift_slots=0
    for m in (3,4):
        mm=finite_moment(rows,m,'lift')
        for key,P in zip(('MS','MSD'),mm):assert P==decode(fields[str(m)][key]);lift_slots+=len(P.terms)
    # Compare every raw kernel in three formulas against direct convolution.
    kernel_controls=0;empty_controls=0;linear_controls=0
    for m in (3,4,7):
        for row in rows:
            if row['empty']:continue
            a,b,c=[v+s*(m-3) for v,s in zip(row['abc'],row['slopes'])]
            # scalar formulas avoid recreating high-degree bivariate fields.
            for x,y in ((0,0),(1,0),(0,1),(2,1),(1,2),(3,3)):
                alpha=int(affine(row['alpha']).evaluate([x,y,0]));beta=int(affine(row['beta']).evaluate([x,y,0]));direct=direct_kernel(a,b,c,alpha,beta)
                choose=lambda v,j:F(product(v-z for z in range(j)).evaluate([0,0,0]),factorial(j))
                forward=sum(choose(beta-alpha+b-1,b-1-j)*comb(a+j-1,j)*choose(alpha+a+c-1,a+c+j-1) for j in range(b))
                inverse=sum((-1)**j*comb(c+j-1,j)*choose(beta+b-1-j,b-1-j)*choose(alpha+a+c-1,a+c+j-1) for j in range(b))
                assert direct==forward==inverse;kernel_controls+=1;empty_controls+=int(min(alpha,beta)<0)
            if row['id'] in byid:
                r=-row['alpha'][0];q=-row['beta'][0];direct=F(0)
                for j in range(b):
                    top=b-1+r-q;bottom=b-1-j
                    if 0<=bottom<=top:direct+=F(comb(top,bottom)*comb(a+j-1,j)*(-1)**(r+j-1)*factorial(r+j-1),product(a+c-r+h for h in range(r+j)).evaluate([0,0,0]))
                assert direct==rfload(byid[row['id']]['kernel']).at(m);linear_controls+=1
    old=[[6,0,0,0],[2,4,0,0],[2,1,3,0],[2,2,0,2],[0,0,0,1],[0,0,1,0],[0,0,1,0]]
    new=[list(row) for row in old];new[4][3]+=1
    oldc=check_literal(3,1,2,0,old);newc=check_literal(3,1,2,1,new);assert not oldc['negative_slacks'];assert newc['negative_slacks']==[('ballot',5,3,'-1'),('ballot',6,3,'-1')]
    put(dest/'MAP-NEGATIVE-CONTROL.json',dict(old=oldc,new=newc,scope='Array-map failure below the stable endpoint; no negative original or gain inferred.'))
    summary=dict(status='PASS',support_occurrences=len(rows),third_full_moment_slots=lift_slots,direct_kernel_cases=kernel_controls,empty_kernel_cases=empty_controls,direct_linear_cases=linear_controls,private_source_corroboration_performed=False,new_original_calls=0)
    put(dest/'CHECKS.json',summary);print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
