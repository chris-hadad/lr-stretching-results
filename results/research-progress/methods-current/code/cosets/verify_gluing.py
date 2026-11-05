#!/usr/bin/env python3
"""Separate A90 gluing replay using Sage arithmetic and formal series division.

This checker imports neither the A90 producer nor any returned provider program.
The accepted A89 trace checker is the independent complete face-recursion path.
"""
from __future__ import annotations
import argparse, copy, hashlib, importlib.util, itertools, json, math, sys, time, traceback
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector, IntegerVectors
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
DATA=HERE/'data'
START=time.monotonic()

class Rejected(Exception): pass

def need(ok, reason):
    if not ok: raise Rejected(reason)

class Clock:
    def check(self):need(time.monotonic()-START<285,'Independent internal wall boundary')

CLOCK=Clock()

def digest(path):
    body=Path(path).read_bytes()
    return {'path':str(path),'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest()}

def emit(path, obj):
    body=(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
    need(sum(p.stat().st_size for p in path.parent.rglob('*') if p.is_file())+len(body)<=30*2**20,'Independent output reserve')
    with path.open('xb') as stream:stream.write(body)

def series_coefficient(period, residue, number):
    # Divide z/(1-exp(period*z)) and multiply exp(residue*z), with exact
    # coefficients through the required degree. No Bernoulli routine is used.
    inverse=[QQ(1)]
    for degree in range(1,number+1):
        inverse.append(-sum(QQ(period)**j/QQ(math.factorial(j+1))*inverse[degree-j] for j in range(1,degree+1)))
    return -sum(QQ(residue)**j/QQ(math.factorial(j))*inverse[number-j] for j in range(number+1))/QQ(period)

def atom_constant(exponents, metric, cache):
    if exponents in cache:return cache[exponents]
    need(sum(exponents)==0 and all(e>=-1 for e in exponents),'Exact homogeneous atom domain')
    poles=[i for i,e in enumerate(exponents) if e==-1]
    if not poles:
        need(all(e==0 for e in exponents),'Constant holomorphic terminal')
        return QQ(1)
    numerator=max(i for i,e in enumerate(exponents) if e>0)
    coefficients=metric.matrix_from_rows_and_columns(poles,poles).solve_right(vector(QQ,[metric[i,numerator] for i in poles]))
    answer=QQ(0)
    for pole,coefficient in zip(poles,coefficients):
        if coefficient:
            remaining=list(exponents);remaining[pole]+=1;remaining[numerator]-=1
            answer+=coefficient*atom_constant(tuple(remaining),metric,cache)
    cache[exponents]=answer
    return answer

def replay_kernel(trace, expected_gram):
    CLOCK.check()
    size=len(expected_gram)
    g=matrix(QQ,expected_gram)
    need(trace['dimension']==size and matrix(QQ,trace['gram'])==g,'Literal block metric binding')
    metric=g.inverse()
    need(matrix(QQ,trace['metric'])==metric,'Inverse metric binding')
    need(trace['group_elements']==[0,1] and trace['group_law']=='addition modulo 2','Complete group including zero kernels')
    need(set(trace['kernels'])=={'0','1'},'Complete kernel coordinate roster')
    periods=trace['periods']
    need(len(periods)==size and all(type(d) is int and d>0 and d%2==0 for d in periods),'Denominator periods lie in the actual lattice')
    wanted=[{'point':list(p),'coset':sum(p)%2} for p in itertools.product(*(range(d) for d in periods))]
    need(trace['complete_half_open_numerator']==wanted,'Complete numerator, translated cosets and closed endpoints')
    need(trace['closed_cone_endpoints_retained'] is True,'Endpoint contract')
    atoms=trace['degree_zero_atoms']
    by_orders={tuple(row['orders']):row for row in atoms}
    wanted_orders={tuple(int(x) for x in row) for row in IntegerVectors(size,size)}
    need(len(by_orders)==len(atoms) and set(by_orders)==wanted_orders,'Complete degree-zero atom roster')
    cache={}; factors={}; total=[QQ(0),QQ(0)]
    for orders in sorted(wanted_orders):
        CLOCK.check()
        row=by_orders[orders];powers=tuple(n-1 for n in orders)
        need(row['exponents']==list(powers),'Atom exponent binding')
        weight=atom_constant(powers,metric,cache)
        need(QQ(row['projection'])==weight,'Independent reverse-order metric projection')
        coefficients=[QQ(0),QQ(0)]
        for point in wanted:
            value=QQ(1)
            for d,p,n in zip(periods,point['point'],orders):
                key=(d,p,n)
                if key not in factors:factors[key]=series_coefficient(d,p,n)
                value*=factors[key]
            coefficients[point['coset']]+=value
        need(set(row['complete_coset_coefficients'])=={'0','1'} and set(row['contributions'])=={'0','1'},'Every coset in every atom')
        for c in range(2):
            need(QQ(row['complete_coset_coefficients'][str(c)])==coefficients[c],'Independent entire coset numerator coefficient')
            need(QQ(row['contributions'][str(c)])==weight*coefficients[c],'Independent atom contribution')
            total[c]+=weight*coefficients[c]
    need([QQ(trace['kernels'][str(c)]) for c in range(2)]==total,'Complete kernel sum')
    return {'dimension':size,'group_elements':2,'numerator_points':len(wanted),'degree_zero_atoms':len(atoms),'kernels':{str(c):str(total[c]) for c in range(2)},'formal_division_factors':len(factors),'reverse_projection_states':len(cache)}

def verify_lattice(u,h,index):
    need(abs(h.det())==index,'Declared full image determinant')
    coordinates=h.inverse()*u
    need(all(x in ZZ for x in coordinates.list()),'Full image inclusion, not only Gram and index')
    all_minors=[int(u.matrix_from_columns(cols).det()) for cols in itertools.combinations(range(u.ncols()),u.nrows())]
    need(math.gcd(*all_minors)==index,'Complete maximal-minor gcd')
    return {'index':index,'minor_count':len(all_minors),'nonzero_minor_count':sum(x!=0 for x in all_minors)}

def refuse(name, callback):
    try:callback()
    except (Rejected,ValueError,TypeError,ZeroDivisionError) as exc:
        return {'mutation':name,'status':'REFUSED','reason':type(exc).__name__+': '+str(exc)}
    raise AssertionError('Mutation unexpectedly accepted: '+name)

def main(source,out):
    out.mkdir(exist_ok=False)
    result=json.loads((source/'RESULT.json').read_text())
    pins=json.loads((source/'SOURCE-PINS-v1.json').read_text())
    for record in pins['provider_members']:
        actual=digest(Path(record['file']['path']))
        need(actual==record['file'],'Source member byte identity')
        manifest=json.loads(Path(record['manifest']['path']).read_text())
        need(digest(Path(record['manifest']['path']))==record['manifest'],'Manifest byte identity')
        need(digest(Path(record['import_receipt']['path']))==record['import_receipt'],'Import byte identity')
        entry=next(x for x in manifest['files'] if x['path']==record['logical_path'])
        need((entry['bytes'],entry['sha256'])==(actual['bytes'],actual['sha256']),'Independent exact member manifest join')
    for dependency in pins['accepted_local_dependencies']:
        need(digest(Path(dependency['path']))==dependency,'Accepted dependency byte identity')
    geometry=json.loads((source/'GEOMETRY-v1.json').read_text())
    original=json.loads((DATA/'COUPLED-PRODUCT-CONTROL.json').read_text())
    system=json.loads((DATA/'SYSTEM-v1.json').read_text())
    need(geometry['provider_physical_ids']==[0,1,2,3,10,31],'Literal selected physical tuple')
    need(sorted(geometry['provider_to_A89_all_63_permutation'])==list(range(63)),'Complete physical-order permutation roster')
    need(geometry['accepted_A89_row_ids']==[0,1,3,5,23,26],'Explicit row-order join')
    need(geometry['normals']==original['inputs'][0]['N']==[system['A'][i] for i in geometry['accepted_A89_row_ids']],'Independent original physical matrix binding')
    u=matrix(ZZ,geometry['normals']);g=u*u.transpose()
    need(matrix(ZZ,geometry['gram'])==g,'Original literal Gram')
    need(all(g[i,5]==0 for i in range(5)),'Whole 5+1 orthogonality')
    need(all(sum(u.column(j))%2==0 for j in range(15)),'Actual parity image containment')
    spec=importlib.util.spec_from_file_location('a90_independent_a89_trace_check',HERE/'lib/character_trace_check_v2.py')
    checker=importlib.util.module_from_spec(spec);spec.loader.exec_module(checker)
    checked=[];trace_objects=[]
    for item in result['scalar_traces']:
        path=Path(item['file']['path'])
        need(digest(path)==item['file'],'Complete scalar trace bytes')
        trace=json.loads(path.read_text());trace_objects.append(trace)
        counts=checker.check_trace(trace,CLOCK)
        checked.append({'id':trace['id'],'alpha':trace['alpha'],'checker_result':counts,'trace':digest(path)})
    need([t['normals'] for t in trace_objects]==[geometry['normals'],geometry['normals'][:5],geometry['normals'][5:]],'Complete independent trace input roster')
    h=matrix(ZZ,next(row for row in trace_objects[0]['subsets'] if row['subset']==list(range(6)))['image_hnf'])
    lattice=verify_lattice(u,h,2)
    need([next(row for row in t['subsets'] if row['subset']==list(range(t['root_dimension'])))['image_index'] for t in trace_objects]==[2,1,1],'Full and marginal lattice indices')
    traces={name:json.loads((source/(name+'-kernel-trace.json')).read_text()) for name in ('full','five','line','enlarged_full','metric_mutation')}
    expected={'full':g,'five':g[:5,:5],'line':g[5:6,5:6],'enlarged_full':g,'metric_mutation':matrix(QQ,6,6,lambda i,j:g[i,i] if i==j else 0)}
    kernels={name:replay_kernel(trace,expected[name].rows()) for name,trace in traces.items()}
    f=[QQ(kernels['five']['kernels'][str(c)]) for c in range(2)]
    l=[QQ(kernels['line']['kernels'][str(c)]) for c in range(2)]
    convolution=[sum(f[a]*l[(c-a)%2] for a in range(2)) for c in range(2)]
    need([QQ(kernels['full']['kernels'][str(c)]) for c in range(2)]==convolution,'Every full convolution state')
    need(kernels['enlarged_full']['kernels']==kernels['full']['kernels'],'Enlarged period complete identity')
    need(convolution[0]==QQ(trace_objects[0]['alpha']) and sum(f)==QQ(trace_objects[1]['alpha']) and sum(l)==QQ(trace_objects[2]['alpha']),'Complete Euler–Maclaurin alpha and projection joins')
    emit(out/'SCIENTIFIC-REPLAY-BEFORE-CONTROLS.json', {'status':'COMPLETE_SCALAR_AND_KERNEL_REPLAY_PENDING_CONTROLS','scalar_traces':checked,'kernel_replays':kernels,'full_image_certificate':lattice,'seconds':time.monotonic()-START})
    controls=[]
    mutant=copy.deepcopy(traces['line']);mutant['group_elements']=[0];mutant['kernels'].pop('1')
    controls.append(refuse('omitted_zero_kernel_coset',lambda:replay_kernel(mutant,expected['line'].rows())))
    mutant=copy.deepcopy(traces['five']);mutant['complete_half_open_numerator'].pop()
    controls.append(refuse('omitted_translated_numerator_point',lambda:replay_kernel(mutant,expected['five'].rows())))
    mutant=copy.deepcopy(traces['line']);mutant['complete_half_open_numerator'][0]['point']=[2]
    controls.append(refuse('closed_zero_endpoint_replaced_by_open_endpoint',lambda:replay_kernel(mutant,expected['line'].rows())))
    mutant=copy.deepcopy(traces['line']);mutant['complete_half_open_numerator'][1]['coset']=0
    controls.append(refuse('wrong_correlated_coset_label',lambda:replay_kernel(mutant,expected['line'].rows())))
    mutant=copy.deepcopy(traces['full']);mutant['gram']=[list(row) for row in expected['metric_mutation'].rows()]
    controls.append(refuse('lost_cross_metric_entries',lambda:replay_kernel(mutant,expected['full'].rows())))
    mutant=copy.deepcopy(traces['five']);mutant['degree_zero_atoms'].pop()
    controls.append(refuse('missing_complete_degree_zero_atom',lambda:replay_kernel(mutant,expected['five'].rows())))
    controls.append(refuse('marginal_product_replaces_complete_gluing',lambda:need(sum(f)*sum(l)==convolution[0],'Ordinary marginal product differs from the complete scalar')))
    controls.append(refuse('full_image_replaced_by_marginal_product_lattice',lambda:verify_lattice(u,matrix(ZZ,6,6,lambda i,j:int(i==j)),1)))
    wrong=matrix(ZZ,h);wrong[0,5]=0 if h[0,5] else 1
    controls.append(refuse('same_index_changed_full_image',lambda:verify_lattice(u,wrong,2)))
    need(kernels['metric_mutation']['kernels']['0']!=kernels['full']['kernels']['0'],'Metric control value separation')
    need(series_coefficient(2,2,1)==-QQ(1)/2 and series_coefficient(2,0,1)==QQ(1)/2,'Closed endpoint coefficient separation')
    record={'schema':'a90-selected-complete-coset-gluing-independent/v1','status':'PASS_SELECTED_COMPLETE_LOCAL_IDENTITY','scalar_traces':checked,'kernel_replays':kernels,'full_image_certificate':lattice,'complete_convolution':{str(c):str(v) for c,v in enumerate(convolution)},'ordinary_product':str(sum(f)*sum(l)),'difference':str(convolution[0]-sum(f)*sum(l)),'controls':controls,'new_named_ordinary_originals':0,'new_LR_count_engine_calls':0,'provider_classes_independently_replayed':1,'all467_provider_classes_replay':False,'returned_code_executed_or_imported':False,'seconds':time.monotonic()-START,'independence':'No A90 producer import and no provider program import; accepted A89 standalone trace checker plus Sage arithmetic, formal geometric-series division and reverse-order projection replay. Both paths share the accepted BV analytic theorem and literal geometric input.','limits':'Finite verification is one retained physical cone and both complete blocks; the unbounded gluing proof is separate. No original face-volume realization, field feasibility, positivity or LR coefficient conclusion.'}
    emit(out/'RESULT.json',record)
    emit(out/'CONTROLS-v1.json',{'controls':controls,'metric_mutation_alpha':kernels['metric_mutation']['kernels']['0'],'closed_line_even_kernel':'1/2','open_line_even_kernel':'-1/2','omitted_coset_control_would_escape_scalar_only_check':True})
    print(json.dumps({k:v for k,v in record.items() if k not in ('scalar_traces','kernel_replays','controls')},sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    a.source=a.source.resolve();a.output=a.output.resolve()
    try:main(a.source,a.output)
    except BaseException as exc:
        a.output.mkdir(exist_ok=True)
        failure={'status':'FAILED_ATTEMPT_RETAINED','error':type(exc).__name__+': '+str(exc),'traceback':traceback.format_exc(),'seconds':time.monotonic()-START}
        try:emit(a.output/'FAILURE.json',failure)
        finally:print(json.dumps(failure),flush=True)
        raise
