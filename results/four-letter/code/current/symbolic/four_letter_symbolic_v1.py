"""Independent all-index algebra from the written Unit09 proof only; no arrays/code intake."""
from __future__ import annotations
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
import datetime
from fractions import Fraction as F
import hashlib
import json
from math import comb
import os
from pathlib import Path
import resource
import stat
import sys
import time
from exact_polynomial_v1 import Poly,X,Y,Z,product,rising,falling,choose_polynomial,exact_univariate_quotient,self_check

M=Path(__file__).resolve().parent
SOURCE=Path(__file__).resolve().parents[3]/'proofs/A84-FOUR-LETTER-ALL-HEIGHT-v1.md'
SOURCE_HASH='00d4f74fab55136e5febd32eaf91b72af568481a3ded3388beb0a047c83b4376'
U3=F(7,30)*Z+Z**2+F(4,9)*Z**3+F(2,9)*Z**4+F(1,36)*Z**5
N5=Z+F(1361,1680)*Z**2+F(427,1080)*Z**3
HBAR=sum(c*Z**i for i,c in enumerate([F(409,1458),F(603,1540),F(37207,110880),F(22387,110880),F(2599,36960),F(367,36960)]))
PBAR=2+2*Z+Z**2/2


def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()


def put(path,value):
    assert path.parent.resolve()==path.parent
    data=(json.dumps(value,indent=2)+'\n').encode()
    with path.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    assert path.read_bytes()==data
    return dict(path=str(path),bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def zero(poly,label):
    assert not poly,(label,poly.dump())
    return dict(label=label,status='PASS',zero_residual=poly.dump())


def positive(poly,label):
    assert poly.nonnegative(),(label,[dict(powers=e,coefficient=str(c)) for e,c in poly.terms.items() if c<0])
    return dict(label=label,status='PASS',coefficient_count=len(poly.terms),all_coefficients_nonnegative=True,polynomial=poly.dump())


def shifted(poly):return poly.substitute([X+3,Y,Z])


def kernel_numerator(p,m,q,second=False):
    L=2*m+1+q-p
    if second:
        total=Poly();qb=Poly.constant(1)
        for k in range(p+1):
            low=product(Z-j for j in reversed(range(k+2)))
            high=product(Z+L+j for j in reversed(range(1,p-k+1)))
            total=total+comb(p,k)*qb*low*high
            qb=qb*(q-k)/(k+1)
    else:
        total=Z*(Z-1)*sum(comb(p,k)*choose_polynomial(q,k)*falling(Z-2,k)*rising(Z+L+1,p-k) for k in range(p+1))
    return total,product(L+j for j in range(1,p+1)),L


def kernel_case(p,label,m,q,domain):
    a,D,L=kernel_numerator(p,m,q)
    b,D2,L2=kernel_numerator(p,m,q,True)
    assert D==D2 and L==L2 and a.degree(2)<=p+2
    denominator=positive(D,label+' denominator')
    assert D.evaluate([0,0,0])>0
    rows=[]
    for degree in range(p+3):
        N=a.coefficient(2,degree)
        identity=zero(N-b.coefficient(2,degree),label+' degree '+str(degree)+' independent factor identity')
        row=dict(degree=degree,identity=identity,numerator=N.dump(),numerator_zero=not bool(N))
        if p==3:
            c=U3.coefficient(2,degree)
            assert c.degree(0)<=0 and c.degree(1)<=0 and c.degree(2)<=0
            row['upper_residual']=positive(c*D-N,label+' degree '+str(degree)+' U3 upper')
        elif p==5:
            c=N5.coefficient(2,degree)
            row['lower_residual']=positive(N+c*D,label+' degree '+str(degree)+' -N5 lower')
        else:
            target=-(2*m+1-q)*Z+(2*m-2*q)*Z**2+(q+1)*Z**3
            row['eq13']=zero(N-target.coefficient(2,degree),label+' degree '+str(degree)+' Eq13')
            if degree in (2,3):row['eq13_sign']=positive(N,label+' nonnegative p1 degree '+str(degree))
        rows.append(row)
    return dict(p=p,label=label,substitution=dict(m=m.dump(),q=q.dump()),domain=domain,L=L.dump(),denominator=denominator,denominator_positive_constant=str(D.evaluate([0,0,0])),whole_numerator=a.dump(),degrees=rows,exterior_v_degrees='All degrees above '+str(p+2)+' identically zero; constant degree included explicitly')


def kernels():
    cases=[]
    for p in (1,3,5):
        for q in range(p):
            cases.append(kernel_case(p,'p'+str(p)+'-q'+str(q),max(3,q)+X,Poly.constant(q),'x>=0; q fixed; m=max(3,q)+x'))
        cases.append(kernel_case(p,'p'+str(p)+'-bulk',p+Y+X,p+Y,
            'x,y>=0; q=p+y,m=p+y+x. For p=1 this harmless stronger kernel domain includes m=1,2; requested domain is x+y>=2. No m=q or m=q+1 case is omitted.'))
    assert sum(len(case['degrees']) for case in cases)==80
    p1,_,_=kernel_numerator(1,X,Y)
    eq13=-(2*X+1-Y)*Z+(2*X-2*Y)*Z**2+(Y+1)*Z**3
    return dict(status='PASS',case_count=len(cases),case_degree_identities=80,p3_upper_case_degrees=24,p5_lower_case_degrees=48,p1_control_case_degrees=8,cases=cases,unbounded_eq13_identity=zero(p1-eq13,'Eq13 unbounded m,q'),coverage='p3/p5 cases partition every m>=3,0<=q<=m. p1 q0 uses m>=3; bulk proves stronger m>=q>=1, then restricts m>=3.',normalization_derivation='Each Eq10 binomial has factors v-1-k through v+L+p-k. Remove factors v+1 through v+L; d!/[L!]=(L+1)_rise_p*d*(d-1). Remaining factors are (v)_fall_(k+2)*(v+L+1)_rise_(p-k).')


def h1():
    m,S=X,Z
    offsets=tuple(range(-3,4));E=product(3*m+j for j in offsets)
    def complement(used):
        assert len(used)==len(set(used)) and set(used)<=set(offsets)
        return product(3*m+j for j in offsets if j not in used)
    cs=[(S+3)*(S+2)/2,S+3,Poly.constant(1)]
    ds=[sum(cs[j]*cs[h-j] for j in range(3) if 0<=h-j<3) for h in range(5)]
    qnum=Poly()
    qterms=[]
    for h in range(5):
        used=[-2]+list(range(-1,h-1))
        term=m*ds[h]*falling(S-2,h)*complement(used)/6
        qnum=qnum+term;qterms.append(dict(h=h,numerator_over_E=term.dump(),denominator_offsets=used))
    rnum=Poly();rterms=[];omitted=None
    for h in range(3):
        for a in range(3-h):
            for i in range(4+h):
                index=3+h-i
                factor=comb(4,index) if 0<=index<=4 else 0
                count=4-h-a+i;used=list(range(-3,-3+count))
                term=m*(m-1)/2*((-1)**h)*comb(2,h)*comb(2-h,a)*(S+1)**a*factor
                term=term*choose_polynomial(2*m+1-h-a+i,i)*falling(S-2,i)*rising(S+3*m-3,2-h-a)*complement(used)
                rnum=rnum+term
                rterms.append(dict(h=h,a=a,i=i,binomial_4_factor=factor,denominator_offsets=used,numerator_over_E=term.dump()))
                if (h,a,i)==(2,0,5):omitted=term
    H=(S+1)*qnum-4*rnum
    assert qnum.degree(2)<=4 and rnum.degree(2)<=5 and H.degree(2)<=5
    D=(3*m-2)*(3*m-1)*(3*m+1)*(3*m+2)
    cancellation=(3*m-3)*(3*m)*(3*m+3)
    assert E==D*cancellation
    reported=[([12,44,-179,-166,409],18),([120,-439,-1871,2156,2184],90),([-516,-4826,3863,8578,13433],648),([-516,1834,-1063,4606,8471],648),([372,-406,-251,2390,2707],648),([-300,-86,911,2074,1661],3240)]
    coefficients=[]
    for degree,(values,scalar) in enumerate(reported):
        direct=exact_univariate_quotient(H.coefficient(2,degree),cancellation)
        printed=sum(F(value,scalar)*m**j for j,value in enumerate(values))
        coefficients.append(dict(degree=degree,direct_numerator_over_D=direct.dump(),reported_identity=zero(direct-printed,'Eq23 reported coefficient '+str(degree)),
            lower=positive(shifted(direct),'H1 coefficient '+str(degree)+' >=0 at m=x+3'),
            upper=positive(shifted(HBAR.coefficient(2,degree)*D-direct),'Hbar-H1 coefficient '+str(degree)+' >=0 at m=x+3')))
    assert omitted and omitted.coefficient(2,5)
    return dict(status='PASS',method='Direct full finite Eq23 polynomial expansion with m formal; no interpolation or m samples',common_denominator_E=E.dump(),denominator_certificate=positive(shifted(E),'E denominator m=x+3'),reduced_denominator_D=D.dump(),q_terms=qterms,r_terms=rterms,q_term_count=5,r_term_count=28,q_numerator_over_E=qnum.dump(),r_numerator_over_E=rnum.dump(),H1_numerator_over_E=H.dump(),degree_S_bound=5,coefficients=coefficients,Hbar=HBAR.dump(),negative_control_omitted_r_term=dict(omitted_h_a_i=[2,0,5],wrong_minus_right_numerator_over_E=(4*omitted).dump(),degree5_difference=(4*omitted.coefficient(2,5)).dump(),identity_change_detected=True))


def telescopes():
    m,q=X,Y;a=2*m+q+1;B=3*m+3
    rows=[zero(-q*(a+2)+(q+1)*a-(2*m+1-q),'kappa=f(q)-f(q+1), complete denominator cleared'),
          zero(3*(m+1)-B,'sum kappa endpoint equals 1/[3(3m+2)]'),
          zero((2*m+1+q)-(2*m+1)-q,'weighted summand partial fractions'),
          zero((2*m+1)-B+(m+2),'weighted harmonic endpoint constant'),
          zero(6*(m+1)**2-(2*m+2)*(3*m+3),'sum 1/[d_q(d_q-1)] endpoint equals 1/[6(m+1)]')]
    inequalities=[positive(shifted(m-3),'e upper bound <=5/48 after positive denominator 48(m+1)'),
                  positive(shifted(3*(3*m+2)-33),'1/[3n]<=1/33 positive denominators'),
                  positive(shifted((3*m+3)*(3*m+2)-44*m),'4m/[(3m+3)(3m+2)]<=1/11'),
                  positive(shifted(F(3,4)*(2*m+3)*(2*m+2)-3*m*(m-1)),'6 binom(m,2)/[(2m+3)(2m+2)]<=3/4'),
                  positive(shifted((3*m+2)*(3*m+1)-110),'1/[n(n-1)]<=1/110')]
    factor=zero((3*m+3)*(3*m+2)-44*m-(m-3)*(9*m-2),'Eq20 exact boundary factor')
    return dict(status='PASS',rational_identities=rows,inequalities=inequalities,eq20_factor=factor,
        unbounded_sum_proof=[
            'f(q)=-q/[(2m+q+1)(2m+q+2)]. Telescope q=0..m: f(0)-f(m+1)=1/[3(3m+2)].',
            'With weights m-q+1, summation by parts gives e=-sum(q=1..m+1)f(q). Set j=2m+1+q and decompose q/[j(j+1)]=1/(j+1)-(2m+1)(1/j-1/(j+1)).',
            'The exact endpoints yield e=sum(j=2m+2..3m+3)1/j-(m+2)/(3m+3)=sum(j=2m+2..3m+3)(3m+3-j)/[j(3m+3)].',
            'All summands are nonnegative. Since j>=2m+2, replace j by 2m+2 in the denominator. The numerator sum 0+...+(m+1) is (m+1)(m+2)/2, giving e<=(m+2)/[12(m+1)]<=5/48 for m>=3.',
            'For d_q=2m+3+q, 1/[d_q(d_q-1)]=1/(d_q-1)-1/d_q. Its endpoints give 1/(2m+2)-1/(3m+3)=1/[6(m+1)].'],
        positivity_domain='m>=3; 0<=q<=m; every displayed denominator is positive; all summation proofs retain both endpoints',finite_index_sampling=False)


def ratios():
    m,S=X,Z;n=3*m+2;Dstar=[n+1+i for i in range(3)]
    A=product(d+3*S for d in Dstar);DA=product(Dstar)
    pairs=[(2,1),(2,2),(2,3),(2,4),(1,2),(1,4),(1,6)]
    slope_rows=[];whole_rows=[]
    for c,j in pairs:
        denominators=[n-j+1+i for i in range(3)]
        for i in range(3):
            direct=3*denominators[i]-c*Dstar[i]
            claimed=(3-c)*(n+1+i)-3*j
            slope_rows.append(dict(c=c,j=j,i=i,identity=zero(direct-claimed,'Eq30 slope identity'),sign=positive(shifted(direct),'Eq30 affine difference m=x+3')))
        numerator=A*product(denominators)-product(d+c*S for d in denominators)*DA
        whole_rows.append(dict(c=c,j=j,positive_denominator=positive(shifted(DA*product(denominators)),'ratio positive denominator'),full_degree_coefficients=[positive(shifted(numerator.coefficient(2,k)),'whole ratio difference degree '+str(k)) for k in range(4)],cleared_whole_difference=numerator.dump()))
    pden=[m+1,2*m+3,m+2];pslope=[1,2,1]
    differences=[3*pden[i]-pslope[i]*Dstar[i] for i in range(3)]
    assert differences==[Poly.constant(0),Poly.constant(1),Poly.constant(1)]
    Pdiff=A*product(pden)-product(pden[i]+pslope[i]*S for i in range(3))*DA
    pcheck=dict(slopes=[dict(numerator=pslope[i],denominator=pden[i].dump()) for i in range(3)],cross_differences=[d.dump() for d in differences],full_coefficients=[positive(shifted(Pdiff.coefficient(2,k)),'P full ratio difference degree '+str(k)) for k in range(4)],cleared_full_difference=Pdiff.dump(),positive_denominator=positive(shifted(DA*product(pden)),'P ratio denominator'))
    factors=[('P',F(8,3)*S),('2,3',S*(S+1)*PBAR),('1,6',S*HBAR),('2,1',F(4,33)*S+F(3,22)*S**2),('1,4',S*(2*S+1)*(S+3)*(S+2)/72),('1,2',S*(2*S+1)/110),('2,2',F(4,33)*S),('1,4',U3/11),('2,4',U3),('1,6',F(3,4)*N5)]
    fchecks=[dict(ratio=label,coefficient_sign=positive(f,'Eq29 whole subtracted prefactor '+label)) for label,f in factors]
    main=zero((S+1)*(1+3*S)-6*F(5,48)*S-(1+F(27,8)*S+3*S**2),'Eq29 main prefactor including E0 reserve')
    assert len(slope_rows)==21
    return dict(status='PASS',eq30_affine_identities=21,slope_rows=slope_rows,whole_a_ratios=whole_rows,P_ratio=pcheck,all_ten_negative_prefactors=fchecks,main_prefactor_identity=main,conditional_induction='All eight base ratio types are dominated in every ordinary S degree. For the complete Eq29 decomposition, Eq31 follows by exact distributivity. Strict induction remains conditional on an independently verified complete G19 base; this lane does not read or compute that base.',finite_index_sampling=False)


def caps():
    m,S,v=X,Z,Y;r=3*m+1;D=r*(r+1);c0=(S+3)*(S+2)/2
    B0=c0*D-2*(S+3)*(r+1)+6
    B1=(S+3)*(r+1)-5;B2=Poly.constant(1)
    full=v*(v-1)*(c0*D+(S+3)*(v-2)*(r+1)+(v-2)*(v-3))
    expected=[Poly(),-B0,B0-B1,B1-B2,B2]
    identities=[zero(full.coefficient(1,k)-expected[k],'Eq26 whole v numerator degree '+str(k)) for k in range(5)]
    signs=[positive(shifted(poly),label) for poly,label in [(B0,'B0>=0'),(c0*D-B0,'B0<=c0'),(B0-B1,'B0-B1>=0'),(B1-B2,'B1-B2>=0'),(B2,'B2>=0'),(D,'r(r+1)>0 denominator'),(3*m-9,'2/[9(3m-1)]<=1/36 cleared numerator')]]
    pD=(3*m+1)*(3*m+2)
    pnum=F(2,3)*(c0*pD+(S+3)*(2*S-1)*(3*m+2)+(2*S-1)*(2*S-2))
    pchecks=[]
    for k in range(3):
        pchecks.append(dict(degree=k,nonnegative=positive(shifted(pnum.coefficient(2,k)),'p_m coefficient >=0'),upper=positive(shifted((PBAR*pD-pnum).coefficient(2,k)),'p_m<=pbar coefficient')))
    return dict(status='PASS',Pcap_denominator_shape='v(v-1)*a_(3m-2)(v)/[(3m)(3m-1)] times B',whole_cap_numerator_cleared=full.dump(),whole_cap_v_coefficient_identities=identities,coefficient_sign_bounds=signs,positive_denominator=D.dump(),p_m_cleared_numerator=pnum.dump(),p_m_denominator=pD.dump(),p_m_coefficient_checks=pchecks,strict_births='v=0,1 vanish exactly; no continuation of A2 for w<0 is used',negative_control_missing_j2=dict(wrong_minus_right_numerator=(-v*(v-1)*(v-2)*(v-3)).dump(),v_degree4_difference='-1',detected=True))


def shapes():
    m,q=X,Y;l=m-q;n=3*m+2
    identities=[zero(l+(2*m+q)-(n-2),'X0/E0 full product length'),zero(l+(2*m+q-2)-(n-4),'E1 full product length'),zero((2*m+m-2)-(n-4),'X1 surviving q=m length'),zero((n-6)-l-(2*m+q-4),'E2 full Vandermonde length')]
    signs=[positive(shifted(2*m-4),'N=n-6>=m'),positive(shifted(2*m-4),'minimum p5 L at q=0 nonnegative'),positive(HBAR,'Hbar all coefficients'),positive(PBAR,'pbar all coefficients'),positive(U3,'U3 all coefficients'),positive(N5,'N5 all coefficients')]
    qnums=[(4*m**3+10*m**2+15*m+7),(26*m**3+83*m**2+71*m+18),(51*m**3+96*m**2+58*m+11)]
    rnums=[(12*m**2+6*m),(46*m**2+41*m+6),(21*m**2+51*m+18),(2*m**2+10*m+12)]
    onecap=[positive(shifted(p),'displayed J1 positive Q/R numerator') for p in qnums+rnums]
    return dict(status='PASS',product_length_identities=identities,nonnegative_shape_parameters=signs,
        universal_factor_proofs=[
            'Eq15: For each z>0, the number of slopes >=z in a_l(A)a_k(B) is min(l,floor(A/z))+min(k,floor(B/z)). It is <=min(l+k,floor((A+B)/z)), the right count. Hence each sorted left slope is <= its sorted right partner; multiply all nonnegative linear factors.',
            'Eq16: Assume A>=B>=0. If A<z both left counts vanish. Otherwise the shifted A count plus unshifted B count is <=floor(A/z)-1+floor(B/z)<=floor((A+B)/z)-1 and <=l+k. This is the shifted right count. Sorted matching proves full coefficient dominance, including zeros and empty products.',
            'On the lower homogeneous band put U=S+zeta and v=S-zeta with 0<=zeta<=S. Thus S+v<=2S, U+v=2S, A=U-S=zeta>=0, S+U>=v, and A+v=S.',
            'X0 uses a_l(S), E1 uses a_l(U), and X1 has A=0 so every l>0 rising prefactor vanishes; l=0 remains 1. E0 uses (l+1) times the shifted product starting at r=2, through r=n-1 after Eq16; R_m has one additional nonnegative factor through r=n.',
            'E2: for N=n-6>=m, [z^N](1-z)^(-A)(1-z)^(-v-1) gives sum(l=0..N)(A)_rise_l/l!*a_(N-l)(v)=a_N(A+v). Every omitted l>m term has nonnegative ordinary coefficients for A,v>=0. This establishes the full truncated-sum bound without finite m samples.',
            'For w>=0, 0<=w<=S and A2=w(w-1)a_(n-2)(w)/[n(n-1)], so only the linear part needs the lower reserve. For w<0 A2 is identically zero; the same nonpositive reserve remains a valid lower bound.'],
        onecap_Q_R_numerator_checks=onecap,onecap_scope_limit='Positivity of the displayed Q/R factors is checked. Their equality to the complete J1 is an inherited Unit4 dependency, not independently reconstructed by this restricted lane.',
        additional_dependency_limits=['Complete geometry/actual degree and the Eq1 character/cap derivation are root analytic dependencies.','All-index ordinary positivity of W is inherited.','G19 and the finite two-chamber bridge belong to the numerical lanes and are not read here.'],finite_index_sampling=False)


def negative_controls():
    a,D,_=kernel_numerator(3,Poly.constant(3),Poly.constant(0))
    actual=a.coefficient(2,5).evaluate([0,0,0])/D.evaluate([0,0,0])
    omitted=a.coefficient(2,5).evaluate([0,0,0])
    assert actual<=F(1,36) and omitted>F(1,36)
    n,d,_=kernel_numerator(1,Poly.constant(3),Poly.constant(0))
    wrong=Z**2*(Z+7)
    assert n.evaluate([0,0,1])==0 and wrong.evaluate([0,0,1])/d.evaluate([0,0,0])==F(8,7)
    right=(1+Z/2)*(1+Z/3);left=1+Z
    difference=right-left
    assert difference.coefficient(2,1)==F(-1,6)
    return dict(status='PASS_DETECTS_MUTATIONS',controls=[dict(mutation='Omit positive kernel denominator',p=3,m=3,q=0,degree=5,correct_coefficient=str(actual),wrong_coefficient=str(omitted),upper='1/36',wrong_upper_residual=str(F(1,36)-omitted),detected=True),dict(mutation='Replace strict v(v-1) by v^2',p=1,m=3,q=0,v=1,correct_value='0',wrong_value='8/7',detected=True),dict(mutation='Drop A>=B in Eq16',l=1,k=1,A=0,B=1,linear_right_minus_left='-1/6',detected=True)],counts=dict(LR_calls=0,table_calls=0,Sage_calls=0,new_originals=0))


def price():
    started=time.monotonic();cpu=time.process_time()
    case=kernel_case(5,'price-p5-bulk',5+Y+X,5+Y,'Unbounded x,y>=0; one complete p5 case')
    elapsed=time.monotonic()-started
    return dict(status='PASS',priced_scope='One whole p5 bulk case, eight complete ordinary v degrees, independent identities and lower-envelope residuals',seconds=elapsed,cpu_seconds=time.process_time()-cpu,case=case,pricing_limit='Actual bounded exact algebra cost only; not an LR/table/original evaluation',full_followup='At most eleven additional kernel cases, 28 fixed r terms plus five q terms, and fixed-degree rational ratio/cap checks; full run retains a hard separate guard.')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--id',required=True);parser.add_argument('--mode',choices=('price','full'),required=True);args=parser.parse_args()
    root=Path(args.id).resolve();root.mkdir(parents=True,exist_ok=False)
    started=time.monotonic();cpu=time.process_time();completed=[]
    source=SOURCE.read_bytes();assert hashlib.sha256(source).hexdigest()==SOURCE_HASH
    source_pin=dict(path=str(SOURCE),bytes=len(source),sha256=SOURCE_HASH,readable_formulas_only=True,source_status='CURATED_ROOT_MATHEMATICAL_PROOF')
    files=[put(root/'SOURCE-INPUT.json',source_pin)]
    try:
        self_check()
        suites=[('PRICE',price)] if args.mode=='price' else [('KERNELS',kernels),('H1',h1),('TELESCOPES',telescopes),('RATIOS',ratios),('CAPS',caps),('SHAPES',shapes),('NEGATIVE-CONTROLS',negative_controls)]
        for label,operation in suites:
            t=time.monotonic();p=time.process_time();value=operation()
            value.update(suite_wall_seconds=time.monotonic()-t,suite_cpu_seconds=time.process_time()-p)
            pin=put(root/(label+'.json'),value);files.append(pin);completed.append(dict(suite=label,receipt=pin,seconds=value['suite_wall_seconds'],cpu_seconds=value['suite_cpu_seconds']))
            print(json.dumps(dict(suite=label,status=value['status'],seconds=value['suite_wall_seconds'])),flush=True)
        summary=dict(schema='a84-four-letter-symbolic/v1',status='PASS',mode=args.mode,identity=args.id,utc=utc(),source=source_pin,independent_of_numerical_lanes=True,provider_code_or_arrays_read=False,source_array_join_performed=False,only_readable_source_formulas_used=True,sympy_in_default_python_available=False,arithmetic='Independent sparse Fraction polynomial ring',completed_suites=completed,files=files,seconds=time.monotonic()-started,cpu_seconds=time.process_time()-cpu,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,LR_calls=0,table_calls=0,Sage_calls=0,new_originals=0,finite_m_sampling_for_universal_claims=False,claim_boundary='Exact all-index algebra and factor hypotheses only; no whole-family adoption, finite bridge/base validation, geometry adoption, or inherited J1 equality reproof')
        summary_pin=put(root/'SUMMARY.json',summary)
        print(json.dumps(dict(status='PASS',mode=args.mode,summary=summary_pin,seconds=summary['seconds'],cpu_seconds=summary['cpu_seconds'],process_peak_rss_bytes=summary['process_peak_rss_bytes'])),flush=True)
        return 0
    except BaseException as error:
        failure=dict(schema='a84-four-letter-symbolic-failure/v1',status='FAIL',mode=args.mode,identity=args.id,utc=utc(),source=source_pin,error=type(error).__name__+': '+str(error),completed_suites=completed,files=files,seconds=time.monotonic()-started,cpu_seconds=time.process_time()-cpu,used_code=[dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in (M/'four_letter_symbolic_v1.py',M/'exact_polynomial_v1.py')],original_code_and_partial_results_retained=True)
        put(root/'FAILURE.json',failure)
        raise


if __name__=='__main__':
    raise SystemExit(main())
