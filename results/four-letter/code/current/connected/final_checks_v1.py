"""Whole derivative, original interval and printed closed-form consistency checks."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from reconstruct_v1 import *

def loadrf(v):return RF(list(map(F,v['numerator'])),list(map(F,v['denominator'])))
def main():
    p=argparse.ArgumentParser();p.add_argument('--finite',type=Path,required=True);p.add_argument('--symbolic',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    dest=a.output.resolve();dest.mkdir(parents=True,exist_ok=False)
    sym=json.loads((a.symbolic/'SYMBOLIC.json').read_text());fields=json.loads((a.finite/'FIELDS.json').read_text())
    m=MVAR;P=rprod(3*m+j for j in (-5,-4,-2,-1,1,2))
    ms=-4*(182*m**6-427*m**5+23*m**4+257*m**3+221*m**2-244*m+24)/(27*P)
    msd=2*(5777*m**6-17611*m**5+10199*m**4+9959*m**3-7888*m**2-580*m+720)/(27*P)
    gamma=(27187*m**6-77585*m**5+36301*m**4+42877*m**3-17576*m**2-10340*m+2736)/(54*P)
    assert [ms,msd]==list(map(loadrf,sym['moment_width']));assert gamma==loadrf(sym['gamma'])
    derivative_counts={}
    for m in (3,4):
        q=decode(fields[str(m)]['Q']);n=3*decode(fields[str(m)]['MS'])+decode(fields[str(m)]['MSD']);b=decode(fields[str(m)]['B']);h=decode(fields[str(m)]['H'])
        i=b+Z*q
        direct=-deriv(i,0)+deriv(i,1)-2*deriv(i,2)
        qd=-deriv(q,0)+deriv(q,1);nd=-deriv(n,0)+deriv(n,1)
        literal=(3*X+5*Y+Z+1-Y/3)*qd-q/3-nd
        assert direct==literal==h+Z*qd
        assert qd==decode(fields[str(m)]['V2'])+(Y+F(1,2))*decode(fields[str(m)]['V1'])
        # D=0 boundary moments coincide; Q=W and complete original is detached formula.
        assert decode(fields[str(m)]['MS']).substitute([X,0,0])==decode(fields[str(m)]['MSD']).substitute([X,0,0])
        assert q.substitute([X,0,0])==decode(fields[str(m)]['W']).substitute([X,0,0])
        assert i.evaluate([0,0,0])==1
        derivative_counts[str(m)]=len(direct.terms)
    # Affine forms have six variable coefficients followed by S,D constants.
    lows=[(0,0,0,0,0,0,0,0),(-1,1,0,0,0,0,0,0),(-1,0,0,0,-1,0,1,0),(0,1,0,0,1,0,-1,0),(-1,1,-1,-1,0,0,1,0),(0,1,0,0,0,1,-1,-1)]
    highs=[(-1,1,0,0,0,0,0,0),(-1,0,0,-1,0,0,1,0),(0,1,0,0,0,1,-1,-1)]
    table=[]
    for l in lows:
        rr=[]
        for h in highs:
            diff=[a-b for a,b in zip(l,h)];peak=max(diff[:6]);rr.append([diff[6]+3*peak,diff[7]+peak])
        table.append(rr)
    assert table==[[[3,1],[2,1],[1,1]],[[0,0],[2,1],[1,1]],[[1,0],[3,1],[2,1]],[[2,1],[1,1],[3,2]],[[1,0],[3,1],[2,1]],[[2,0],[1,0],[0,0]]]
    groups={}
    for row in layouts():
        if row['empty']:continue
        key=(tuple(row['abc']),tuple(row['slopes']),len(row['pref']),row['k'])
        groups[key]=groups.get(key,0)+(3 if row['moment']==0 else 1)
    assert len(groups)==45
    # Relative point slacks after S=1,U=2,D=1 and endpoint minimization in tail index.
    point_slacks={'tail_ones':1-F(9,5)/MVAR,'shell_lower':F(9,5)/MVAR,'interface_2':F(8,5)+F(6,5)/MVAR,'interface_3':F(21,10)+F(7,10)/MVAR,'interface_4':RF(F(27,10)),'tail_ballot_12':F(22,5)-F(3,5)/MVAR,'tail_ballot_23':F(19,10)-F(1,2)/MVAR,'tail_ballot_34':1-F(1,2)/MVAR}
    certs={name:certificate(v,True) for name,v in point_slacks.items()}
    put(dest/'CHECKS.json',dict(status='PASS',printed_closed_rational_forms='all 3 exact',whole_three_variable_fixed_height_derivative_slots=derivative_counts,full_interval_bound_table=table,raw_bound_groups=len(groups),strict_point_all_index_residuals=certs,zero_width_and_zero_scale_boundaries='exact',new_original_calls=0))
    print('PASS final checks',derivative_counts,flush=True)
if __name__=='__main__':main()
