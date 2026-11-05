#!/usr/bin/env python3
"""Independent A90 finite-index gluing reconstruction; returned programs stay inert."""
from __future__ import annotations
import argparse, hashlib, importlib.util, itertools, json, math, sys, time, traceback
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
DATA = HERE/'data'
ACCEPTED = HERE/'lib'
START = time.monotonic()
LIMIT = 285

def require(condition, text):
    if not condition:
        raise AssertionError(text)

def tick():
    require(time.monotonic()-START < LIMIT, 'Internal complete-pass wall cap')

def pin(path):
    path = Path(path)
    data = path.read_bytes()
    return {'path':str(path),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}

def encoded(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'))+'\n').encode()

def write(path, obj):
    body = encoded(obj)
    used = sum(p.stat().st_size for p in path.parent.rglob('*') if p.is_file())
    require(used+len(body) <= 30*2**20, 'Artifact output reserve exceeded')
    with path.open('xb') as stream:
        stream.write(body)
    return pin(path)

def matrix_inverse(rows):
    size = len(rows)
    a = [[Q(x) for x in row]+[Q(i==j) for j in range(size)] for i,row in enumerate(rows)]
    for j in range(size):
        k = next(i for i in range(j,size) if a[i][j])
        a[j],a[k] = a[k],a[j]
        factor = a[j][j]
        a[j] = [x/factor for x in a[j]]
        for i in range(size):
            if i != j and a[i][j]:
                factor = a[i][j]
                a[i] = [x-factor*y for x,y in zip(a[i],a[j])]
    return tuple(tuple(row[size:]) for row in a)

def rank(rows):
    a = [[Q(x) for x in row] for row in rows]
    height = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(height,len(a)) if a[i][column]),None)
        if pivot is None:
            continue
        a[height],a[pivot] = a[pivot],a[height]
        scale = a[height][column]
        a[height] = [x/scale for x in a[height]]
        for i in range(height+1,len(a)):
            scale = a[i][column]
            a[i] = [x-scale*y for x,y in zip(a[i],a[height])]
        height += 1
    return height

def gram(rows):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in rows) for a in rows)

def qmatrix(rows):
    return [[str(x) for x in row] for row in rows]

def authenticate():
    frozen=json.loads((DATA/'FROZEN.json').read_text())
    deps=[]
    for row in frozen['files']:
        path=HERE/row['path'];actual=pin(path)
        require((actual['bytes'],actual['sha256'])==(row['bytes'],row['sha256']),'Complete portable source/data binding')
        deps.append(actual)
    return {'provider_members':[], 'accepted_local_dependencies':deps, 'provider_code_executed_or_imported':False, 'custody_boundary':'Only curated mathematical data and root code; original provider/source pins remain in the public source map.'}


def geometry():
    points = [(i,j) for i in range(8) for j in range(8-i)]
    interior = [p for p in points if p[0]>0 and p[1]>0 and sum(p)<7]
    point_id = {p:i for i,p in enumerate(points)}
    inner_id = {p:i for i,p in enumerate(interior)}
    families = [[],[],[]]
    interleaved = []
    for i in range(7):
        for j in range(7-i):
            local = []
            if i+j<=5:
                local.append((0,[((i+1,j),1),((i,j+1),1),((i,j),-1),((i+1,j+1),-1)]))
            if j>0:
                local.append((1,[((i,j),1),((i+1,j),1),((i,j+1),-1),((i+1,j-1),-1)]))
            if i>0:
                local.append((2,[((i,j),1),((i,j+1),1),((i+1,j),-1),((i-1,j+1),-1)]))
            for family, terms in local:
                vector = [0]*len(points)
                a = [0]*len(interior)
                b = [0]*21
                for (u,v),coefficient in terms:
                    vector[point_id[u,v]] += coefficient
                    if (u,v) in inner_id:
                        a[inner_id[u,v]] += coefficient
                    elif v==0:
                        for k in range(u): b[7+k] += coefficient
                    elif u==0:
                        for k in range(v): b[k] += coefficient
                    else:
                        require(u+v==7,'Boundary stencil')
                        for k in range(7): b[7+k] += coefficient
                        for k in range(v): b[14+k] += coefficient
                item = {'full_height_row':vector,'A':a,'B':b}
                families[family].append(item)
                interleaved.append(item)
    grouped = sum(families,[])
    system = json.loads((DATA/'SYSTEM-v1.json').read_text())
    require(len(grouped)==63 and len(interior)==15 and len(points)==36,'Complete physical geometry size')
    require([x['A'] for x in interleaved]==system['A'],'All original A rows')
    require([x['B'] for x in interleaved]==system['B'],'All original B rows')
    require([list(p) for p in interior]==system['interior_points'],'Original interior order')
    original_index = {tuple(x['full_height_row']):i for i,x in enumerate(interleaved)}
    require(len(original_index)==63,'Duplicate full physical row')
    permutation = [original_index[tuple(x['full_height_row'])] for x in grouped]
    require(sorted(permutation)==list(range(63)),'Complete physical row permutation')
    source = DATA
    control = json.loads((source/'COUPLED-PRODUCT-CONTROL.json').read_text())
    physical_ids = control['inputs'][0]['I']
    require(physical_ids==[0,1,2,3,10,31],'Root selected physical tuple')
    rows = [grouped[i]['A'] for i in physical_ids]
    require(rows==control['inputs'][0]['N'],'Source normals versus rebuilt geometry')
    require(rows[:5]==control['inputs'][1]['N'] and rows[5:]==control['inputs'][2]['N'],'Complete literal component matrices')
    closure = json.loads((source/'COUPLED-CONTROL-CLOSURE.json').read_text())
    slacks = [sum(a*b for a,b in zip(x['full_height_row'],closure['integer_height'])) for x in grouped]
    require(slacks==closure['all_physical_slacks'],'All physical source-height slacks')
    require(all(s>=0 for s in slacks),'Source height has a negative physical slack')
    require([i for i,s in enumerate(slacks) if not s]==closure['closure'],'Complete zero-row closure')
    require(rank([grouped[i]['A'] for i in closure['closure']])==6==closure['interior_rank'],'Complete closure interior rank')
    for step in closure['forcing_steps']:
        terms = step['nonnegative_rows']+step['equality_rows']
        require(all(sum(Q(c)*grouped[i]['full_height_row'][j] for i,c in terms)==0 for j in range(36)),'Full-height forcing identity')
        require(all(Q(c)>0 for i,c in step['nonnegative_rows']),'Forcing sign')
        require(set(i for i,c in step['equality_rows'])<=set(step['previous_forced']),'Forcing antecedents')
        require(set(i for i,c in step['nonnegative_rows'])==set(step['newly_forced']),'Forcing consequent roster')
    g = gram(rows)
    require(all(g[i][5]==0 for i in range(5)),'Whole metric split')
    require(all(sum(row[j] for row in rows)%2==0 for j in range(15)),'Full image parity containment')
    return {'provider_physical_ids':physical_ids,'accepted_A89_row_ids':[permutation[i] for i in physical_ids],'provider_to_A89_all_63_permutation':permutation,'interior_points':[list(p) for p in interior],'normals':rows,'gram':[list(r) for r in g],'metric':qmatrix(matrix_inverse(g)),'block_positions':[[0,1,2,3,4],[5]],'closure':{'source':pin(source/'COUPLED-CONTROL-CLOSURE.json'),'all_slacks':slacks,'rows':closure['closure'],'interior_rank':6,'full_height_forcing_checked':True},'ordinary_original_or_LR_face_realization_claim':False}

def compositions(total, size):
    if size==1:
        yield (total,)
        return
    for head in range(total+1):
        for tail in compositions(total-head,size-1):
            yield (head,)+tail

@lru_cache(None)
def bernoulli(number):
    if number==0:return Q(1)
    return -sum(Q(math.comb(number+1,k))*bernoulli(k) for k in range(number))/Q(number+1)

@lru_cache(None)
def geometric_coefficient(period,residue,order):
    point = Q(residue,period)
    polynomial = sum(Q(math.comb(order,k))*bernoulli(k)*point**(order-k) for k in range(order+1))
    return -Q(period)**(order-1)*polynomial/Q(math.factorial(order))

class Projection:
    def __init__(self, metric):
        self.metric = metric
        self.cache = {}
        self.maps = {}
    def __call__(self, exponents):
        if exponents in self.cache:return self.cache[exponents]
        require(sum(exponents)==0 and min(exponents)>=-1,'Degree-zero simple-pole atom')
        poles = tuple(i for i,e in enumerate(exponents) if e<0)
        if not poles:
            require(not any(exponents),'Nonconstant holomorphic atom')
            return Q(1)
        numerator = next(i for i,e in enumerate(exponents) if e>0)
        key = (poles,numerator)
        if key not in self.maps:
            inverse = matrix_inverse([[self.metric[i][j] for j in poles] for i in poles])
            self.maps[key] = tuple(sum(inverse[a][b]*self.metric[poles[b]][numerator] for b in range(len(poles))) for a in range(len(poles)))
        value = Q(0)
        for pole,coefficient in zip(poles,self.maps[key]):
            if coefficient:
                smaller = list(exponents)
                smaller[numerator]-=1; smaller[pole]+=1
                value += coefficient*self(tuple(smaller))
        self.cache[exponents] = value
        return value

def kernels(g,periods):
    dimension = len(g)
    require(all(d>0 and d%2==0 for d in periods),'Every denominator period is in the parity kernel')
    numerator = [{'point':list(p),'coset':sum(p)%2} for p in itertools.product(*(range(d) for d in periods))]
    projection = Projection(matrix_inverse(g))
    totals = {0:Q(0),1:Q(0)}
    atoms = []
    for orders in compositions(dimension,dimension):
        tick()
        powers = tuple(x-1 for x in orders)
        weight = projection(powers)
        coefficients = {0:Q(0),1:Q(0)}
        for item in numerator:
            coefficients[item['coset']] += math.prod(geometric_coefficient(d,p,n) for d,p,n in zip(periods,item['point'],orders))
        for c in totals:totals[c] += weight*coefficients[c]
        atoms.append({'orders':list(orders),'exponents':list(powers),'projection':str(weight),'complete_coset_coefficients':{str(c):str(v) for c,v in coefficients.items()},'contributions':{str(c):str(weight*v) for c,v in coefficients.items()}})
    return {'dimension':dimension,'gram':[list(r) for r in g],'metric':qmatrix(matrix_inverse(g)),'periods':periods,'group_elements':[0,1],'group_law':'addition modulo 2','complete_half_open_numerator':numerator,'degree_zero_atoms':atoms,'kernels':{str(c):str(v) for c,v in totals.items()},'closed_cone_endpoints_retained':True,'projection_cache_entries':len(projection.cache)}

def convolution(left,right):
    return {str(c):str(sum(Q(left[str(a)])*Q(right[str((c-a)%2)]) for a in range(2))) for c in range(2)}

def main(out):
    out.mkdir(exist_ok=False)
    sources = authenticate(); write(out/'SOURCE-PINS-v1.json',sources)
    data = geometry(); write(out/'GEOMETRY-v1.json',data)
    spec=importlib.util.spec_from_file_location('a90_accepted_character_scalar',ACCEPTED/'character_scalar_v1.py')
    accepted=importlib.util.module_from_spec(spec);spec.loader.exec_module(accepted)
    roster={'schema':accepted.ROSTER_SCHEMA,'cones':[{'id':'selected-full','normals':data['normals']},{'id':'selected-five','normals':data['normals'][:5]},{'id':'selected-line','normals':data['normals'][5:]}]}
    accepted.validate(roster); write(out/'ALPHA-FREE-ROSTER-v1.json',roster)
    clock=accepted.Clock(max(1,LIMIT-(time.monotonic()-START)))
    plans=[accepted.plan(row,clock,max_index=2) for row in roster['cones']]
    price=accepted.price(plans);write(out/'EXACT-ARITHMETIC-PRICE-v1.json',price)
    require([p['subsets'][tuple(range(p['Q']))]['index'] for p in plans]==[2,1,1],'Complete image and marginal indices')
    traces=[]
    for p in plans:
        trace=accepted.build(p,clock);write(out/(p['id']+'-trace.json'),trace)
        traces.append({'id':p['id'],'alpha':trace['alpha'],'file':pin(out/(p['id']+'-trace.json'))})
    g=tuple(tuple(r) for r in data['gram'])
    full=kernels(g,[2]*6)
    five=kernels(tuple(tuple(g[i][j] for j in range(5)) for i in range(5)),[2]*5)
    line=kernels(((g[5][5],),),[2])
    conv=convolution(five['kernels'],line['kernels'])
    require(conv==full['kernels'],'All convolution coefficients versus full projected kernel')
    marginal_five=sum(Q(v) for v in five['kernels'].values())
    marginal_line=sum(Q(v) for v in line['kernels'].values())
    require(Q(full['kernels']['0'])==Q(traces[0]['alpha']),'Complete full alpha between independent methods')
    require(marginal_five==Q(traces[1]['alpha']) and marginal_line==Q(traces[2]['alpha']),'Both complete marginal alphas between independent methods')
    enlarged=kernels(g,[4]+[2]*5)
    require(enlarged['kernels']==full['kernels'],'Complete period enlargement invariance')
    metric_control=kernels(tuple(tuple(g[i][i] if i==j else 0 for j in range(6)) for i in range(6)),[2]*6)
    require(metric_control['kernels']['0']!=full['kernels']['0'],'Metric mutation must change the complete value')
    open_line_even=geometric_coefficient(2,2,1)
    require(open_line_even!=Q(line['kernels']['0']),'Closed endpoint mutation must change the value')
    controls={'full_diagonal_metric_alpha':metric_control['kernels']['0'],'correct_metric_alpha':full['kernels']['0'],'open_even_line_endpoint_kernel':str(open_line_even),'closed_even_line_endpoint_kernel':line['kernels']['0'],'ordinary_product':str(marginal_five*marginal_line),'full_minus_ordinary_product':str(Q(full['kernels']['0'])-marginal_five*marginal_line),'omitted_odd_coset_note':'The odd line kernel is zero, so scalar equality alone cannot detect omission; complete group and numerator rosters are mandatory.','complete_group_convolution':conv,'period_enlargement_all_cosets_equal':True}
    require(Q(controls['full_minus_ordinary_product'])!=0,'Marginal-product falsifier')
    trace_records={'full':full,'five':five,'line':line,'enlarged_full':enlarged,'metric_mutation':metric_control}
    for label,trace in trace_records.items():write(out/(label+'-kernel-trace.json'),trace)
    write(out/'CONTROLS-v1.json',controls)
    provider_first=json.loads((DATA/'RETAINED-KERNEL-108.json').read_text())
    require(provider_first['id']==108,'Selected provider kernel record')
    expected={'full':str(Q(traces[0]['alpha'])),'five':str(marginal_five),'line':str(marginal_line),'ordinary_product':controls['ordinary_product'],'difference':controls['full_minus_ordinary_product']}
    require(provider_first['alpha']==expected['full'] and provider_first['ordinary_product']==expected['ordinary_product'] and provider_first['difference']==expected['difference'],'Computed scalar join to source expectations')
    for block,computed in zip(provider_first['blocks'],(five,line)):
        values={str(item['coset'][0]):item['value'] for item in block['kernel']}
        require(values==computed['kernels'],'Computed complete component kernel source join')
    result={'schema':'a90-selected-complete-coset-gluing-primary/v1','status':'PASS_SELECTED_COMPLETE_MECHANISM_CANDIDATE','scalars':expected,'complete_convolution':conv,'source_class':108,'source_physical_ids':data['provider_physical_ids'],'accepted_A89_row_ids':data['accepted_A89_row_ids'],'scalar_traces':traces,'complete_group_size':2,'full_image_index':2,'marginal_image_indices':[1,1],'source_provider_classes_replayed':1,'all467_provider_classes_replay':False,'new_named_ordinary_originals':0,'LR_count_engine_calls':0,'returned_code_executed_or_imported':False,'seconds':time.monotonic()-START,'scope':'Selected complete local scalar composition identity; no field, actual face-volume, original coefficient, positivity or universal atlas assertion.'}
    write(out/'RESULT.json',result)
    print(json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    args.output=args.output.resolve()
    try:main(args.output)
    except BaseException as exc:
        args.output.mkdir(exist_ok=True)
        failure={'status':'FAILED_ATTEMPT_RETAINED','error':type(exc).__name__+': '+str(exc),'traceback':traceback.format_exc(),'seconds':time.monotonic()-START}
        try:write(args.output/'FAILURE.json',failure)
        finally:print(json.dumps(failure),flush=True)
        raise
