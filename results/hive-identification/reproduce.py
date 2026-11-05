#!/usr/bin/env python3
"""Independent exact stdlib readback. Producer/provider programs are data only."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from math import gcd
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
RESULT_PIN = {'path': 'data/IC-RESULT.json', 'bytes': 878977, 'sha256': 'd6657203b12e58597baf556a010169b6f794c33b713cb258c4fc36dd2b77400e'}
FROZEN_PIN = {'path': 'data/FROZEN.json', 'bytes': 1721, 'sha256': '76571af7967491ef94391e904c71dc0b3f8c29459ea7e0c469c1238da992441c'}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def q(value):
    need(type(value) is int or type(value) is str and re.fullmatch(r'-?\d+(?:/[1-9]\d*)?', value), 'nonexact scalar')
    return F(value)


def vector(values):
    return [q(x) for x in values]


def matrix(values, rows=None, cols=None):
    need(type(values) is list and (rows is None or len(values) == rows), 'matrix row count differs')
    out = [vector(row) for row in values]
    width = cols if cols is not None else (len(out[0]) if out else 0)
    need(all(len(row) == width for row in out), 'matrix column count differs')
    return out


def dot(a, b):
    need(len(a) == len(b), 'dot dimensions differ')
    return sum((x*y for x, y in zip(a, b)), F(0))


def transpose(a):
    return [list(x) for x in zip(*a)]


def mul(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def rref(a, width=None):
    a = [list(row) for row in a]
    width = len(a[0]) if a else width
    need(width is not None, 'empty matrix width missing')
    lead, pivots = 0, []
    for col in range(width):
        pivot = next((i for i in range(lead, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[lead], a[pivot] = a[pivot], a[lead]
        scale = a[lead][col]
        a[lead] = [v/scale for v in a[lead]]
        for i in range(len(a)):
            if i != lead and a[i][col]:
                scale = a[i][col]
                a[i] = [x-scale*y for x, y in zip(a[i], a[lead])]
        pivots.append(col)
        lead += 1
        if lead == len(a):
            break
    return a, pivots


def rank(a, width=None):
    return len(rref(a, width)[1])


def kernel(a, width):
    rr, pivots = rref(a, width)
    free = [j for j in range(width) if j not in pivots]
    out = [[F(0) for _ in free] for _ in range(width)]
    for k, col in enumerate(free):
        out[col][k] = F(1)
        for i, pivot in enumerate(pivots):
            out[pivot][k] = -rr[i][col]
    return out


def zeros(a):
    return all(not x for row in a for x in row)


def pin(path):
    path = (ROOT / path).resolve()
    need(path.is_relative_to(ROOT), 'source outside this package')
    need(path.is_absolute() and not any(p.is_symlink() for p in (path, *path.parents)), 'regular absolute source required')
    need(not any(part.casefold() in ('.git', '.aws', '.ssh') for part in path.parts), 'sensitive path refused')
    h, size = hashlib.sha256(), 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1048576), b''):
            h.update(block); size += len(block)
    return {'path': str(path.relative_to(ROOT)), 'bytes': size, 'sha256': h.hexdigest()}


def read_pin(ref):
    actual = pin(ref['path'])
    need(actual['bytes'] == ref['bytes'] and actual['sha256'] == ref['sha256'], 'source pin differs: '+ref['path'])
    return (ROOT/ref['path']).read_bytes()


def row_key(vertices):
    return tuple(sorted(tuple(x) for x in vertices[:2])), tuple(sorted(tuple(x) for x in vertices[2:]))


def geometric_rhombi(n):
    """Six cyclic unit directions in the metric i^2+ij+j^2; acute angle 60 deg."""
    grid = {(i, j) for i in range(n+1) for j in range(n+1-i)}
    directions = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    rows = set()
    for v in grid:
        for k, d in enumerate(directions):
            e = directions[(k+1) % 6]
            a = (v[0]+d[0], v[1]+d[1])
            b = (v[0]+e[0], v[1]+e[1])
            far = (v[0]+d[0]+e[0], v[1]+d[1]+e[1])
            if a in grid and b in grid and far in grid:
                rows.add(row_key((a, b, v, far)))
    need(len(rows) == 3*n*(n-1)//2, 'geometric rhombus enumeration incomplete')
    return grid, rows


def original_rows(labels, n):
    grid, geometric = geometric_rhombi(n)
    interior = sorted((i, j) for i, j in grid if i and j and i+j < n)
    ix = {v: k for k, v in enumerate(interior)}
    width = 3*n-2
    def boundary(v):
        i, j = v
        out = [F(0)]*width
        if i == 0:
            for k in range(j): out[k] = F(1)
        elif j == 0:
            for k in range(min(i, n-1)): out[n+k] = F(1)
        else:
            need(i+j == n, 'nonboundary vertex')
            for k in range(n-1): out[n+k] = F(1)
            for k in range(min(j, n-1)): out[2*n-1+k] = F(1)
        return out
    need(len(labels) == len(geometric), 'missing original rhombus row')
    seen, A, B = set(), [], []
    for label in labels:
        vertices = [tuple(x) for x in label['vertices']]
        need(len(vertices) == 4 and row_key(vertices) in geometric and row_key(vertices) not in seen,
             'foreign or duplicate geometric original rhombus')
        seen.add(row_key(vertices))
        i, j = label['anchor']
        patterns = {'A': [(i+1,j),(i,j+1),(i,j),(i+1,j+1)],
                    'B': [(i,j),(i+1,j),(i,j+1),(i+1,j-1)],
                    'C': [(i,j),(i,j+1),(i+1,j),(i-1,j+1)]}
        need(label['family'] in patterns and vertices == patterns[label['family']], 'row label family/anchor differs')
        need(label['motion_indices'] == [ix.get(v, len(interior)) for v in vertices], 'boundary zero-motion indices differ')
        a, b = [F(0)]*len(interior), [F(0)]*width
        for sign, v in zip((1,1,-1,-1), vertices):
            if v in ix:
                a[ix[v]] += sign
            else:
                b = [x+sign*y for x, y in zip(b, boundary(v))]
        A.append(a); B.append(b)
    need(seen == geometric, 'incomplete full original rhombus set')
    return interior, A, B


def classifications(K):
    grounded, groups = [], {}
    for i, row in enumerate(K):
        if any(row): groups.setdefault(tuple(row), []).append(i)
        else: grounded.append(i)
    return grounded, sorted(groups.values(), key=lambda x: x[0])


def indicator(classes, size):
    return [[F(i in group) for group in classes] for i in range(size)]


def pair_steps(propagation, I, A, K):
    size = len(K)
    parent = list(range(size+1))
    def find(i):
        while parent[i] != i: i = parent[i]
        return i
    for step in propagation['steps']:
        r = step['row']
        need(type(r) is int and r in I, 'pair propagation uses an unforced row')
        quot = {}
        for i, value in enumerate(A[r]):
            root = find(i)
            if root != find(size): quot[root] = quot.get(root, F(0))+value
        quot = {str(i): value for i, value in quot.items() if value}
        need({key:q(value) for key,value in step['quotient_row'].items()} == quot, 'pair quotient row differs')
        a, b = step['merge']
        need(type(a) is int and type(b) is int and 0 <= a <= size and 0 <= b <= size and find(a) != find(b), 'invalid pair merge')
        aroot, broot, ground = find(a), find(b), find(size)
        if len(quot) == 1:
            need(ground in (aroot,broot) and str(broot if aroot == ground else aroot) in quot, 'unsound grounding step')
        else:
            need(len(quot) == 2 and {str(aroot),str(broot)} == set(quot) and sum(quot.values()) == 0, 'unsound equality step')
        left = [F(0)]*len(K[0]) if a == size else K[a]
        right = [F(0)]*len(K[0]) if b == size else K[b]
        need(left == right, 'pair merge fails on full tangent kernel')
        parent[aroot] = broot
    grounded = [i for i in range(size) if find(i) == find(size)]
    groups = {}
    for i in range(size):
        if i not in grounded: groups.setdefault(find(i), []).append(i)
    classes = sorted(groups.values(), key=lambda x:x[0])
    need(propagation['grounded'] == grounded and propagation['classes'] == classes
         and propagation['dimension'] == len(classes) and matrix(propagation['K']) == indicator(classes,size), 'pair output differs from sound steps')
    return len(propagation['steps']), len(classes)


def source_context(frozen):
    need(frozen['schema'] == 'a100-ic-frozen-probe/v2' and frozen['masks'] == [158621,580341,322971,355227,355741,617331], 'frozen roster differs')
    sources, pins = {}, []
    for ref in frozen['sources']:
        need(ref['path'] not in sources, 'duplicate frozen source')
        raw = read_pin(ref); pins.append(ref)
        # Executable sources are authenticated as inert bytes; never parsed as code.
        sources[ref['path']] = json.loads(raw) if ref['path'].endswith('.json') else None
    horn = sources[frozen['horn_path']]
    need(horn['n'] == 8 and horn['convention'] == 'sum_K lambda <= sum_I mu + sum_J nu; lambda outer' and len(horn['rows']) == 8752
         and Counter(row['c'] for row in horn['rows']) == {1:8499,2:247,3:6}, 'complete pinned Horn source/profile differs')
    for row in horn['rows']:
        need(type(row['r']) is int and 1 <= row['r'] < 8 and type(row['c']) is int and row['c'] > 0, 'invalid Horn row')
        for key in ('I','J','K'):
            need(len(row[key]) == row['r'] and row[key] == sorted(set(row[key])) and all(type(x) is int and 1 <= x <= 8 for x in row[key]), 'invalid Horn index set')
    for path, data in sources.items():
        if data is not None and 'source' in data and 'record' in data:
            raw = read_pin(data['source']); pins.append(data['source'])
            line = raw.splitlines(keepends=True)[data['source_line']-1]
            need(hashlib.sha256(line).hexdigest() == data['source_line_sha256'] and json.loads(line) == data['record'], 'chart original source line differs')
    control_raw = (ROOT/frozen['horn_control_path']).read_bytes()
    line = control_raw.splitlines(keepends=True)[frozen['horn_control_line']-1]
    return {'sources':sources, 'horn':[row for row in horn['rows'] if row['c'] == 1], 'horn_source_rows':len(horn['rows']), 'pins':pins, 'control':json.loads(line), 'control_line_sha256':hashlib.sha256(line.rstrip(b'\r\n')).hexdigest()}


def lr_tableaux(outer, inner, content):
    """Literal seven-cell semistandard LR tableaux, reading rows right to left."""
    need(len(outer) == len(inner), 'LR shape dimensions differ')
    cells = [(r,c) for r in range(len(outer)) for c in range(outer[r],inner[r],-1)]
    need(len(cells) == sum(content) <= 8, 'literal tableaux control exceeded small cap')
    content = list(content)
    while content and content[-1] == 0: content.pop()
    placed, used, total = {}, [0]*len(content), 0
    def visit(k):
        nonlocal total
        if k == len(cells): total += 1; return
        r,c = cells[k]
        for v in range(1,len(content)+1):
            if used[v-1] == content[v-1]: continue
            if (r,c+1) in placed and v > placed[r,c+1]: continue
            if (r-1,c) in placed and v <= placed[r-1,c]: continue
            used[v-1] += 1
            if all(used[j] >= used[j+1] for j in range(len(used)-1)):
                placed[r,c] = v; visit(k+1); del placed[r,c]
            used[v-1] -= 1
    visit(0)
    return total


def check_case(case, frozen, context):
    name, n, size = case['name'], case['rank'], 21
    need(n == 8, 'case rank differs')
    interior,A,B = original_rows(case['row_labels'],n)
    need(case['interior_coordinates'] == [list(x) for x in interior], 'complete interior coordinates differ')
    need(matrix(case['original_A'],84,size) == A and matrix(case['original_B'],84,22) == B, 'original A/B or boundary constants differ')
    lam,mu,nu = (vector(case[k]) for k in ('lambda','mu','nu'))
    for partition in (lam,mu,nu):
        need(len(partition) == n and all(x.denominator == 1 and x >= 0 for x in partition) and partition == sorted(partition,reverse=True), 'invalid boundary partition')
    need(mu[-1] == nu[-1] == 0 and sum(lam) == sum(mu)+sum(nu), 'normalization or partition trace differs')
    b = lam+mu[:-1]+nu[:-1]
    need(vector(case['boundary']) == b, 'reduced boundary constants differ')
    source = case['source']; need(source['path'] in context['sources'], 'case source not frozen')
    ref = next(row for row in frozen['sources'] if row['path'] == source['path'])
    need(source['sha256'] == ref['sha256'], 'case source digest differs')
    positive = name.startswith('mask-')
    record = context['sources'][source['path']]['record'] if positive else context['control']
    need(vector(record['b']) == b and record['I'] == case['implicit_rows'], 'source boundary or complete forced-row set differs')
    if positive: need(record['mask'] == int(name[5:]), 'source mask differs')
    else:
        need(source['line'] == frozen['horn_control_line'] and source['line_sha256'] == context['control_line_sha256'], 'Horn control source line differs')
    I = case['implicit_rows']
    need(type(I) is list and I == sorted(set(I)) and all(type(i) is int and 0 <= i < 84 for i in I), 'invalid complete forced rows')
    constants = [dot(row,b) for row in B]
    xint = vector(case['relative_interior']); need(len(xint) == size, 'relative interior dimension differs')
    slacks = [dot(row,xint)+c for row,c in zip(A,constants)]
    need(vector(case['slacks']) == slacks and all(x >= 0 for x in slacks) and [i for i,x in enumerate(slacks) if not x] == I, 'strict relative interior or complete implicit rows differ')
    AI, cI, y = [A[i] for i in I], [constants[i] for i in I], vector(case['positive_forcing_multiplier'])
    need(len(y) == len(I) and all(x > 0 for x in y) and all(dot(y,col) == 0 for col in transpose(AI)) and dot(y,cI) == 0, 'positive forcing certificate fails')
    r = rank(AI); d = size-r
    need(case['forced_rank'] == r == 17 and case['actual_dimension'] == d == record['dim'] == 4, 'exact rank/dimension differs')
    K = matrix(case['kernel_basis'],size,d)
    need(zeros(mul(AI,K)) and rank(K) == d, 'reported kernel is not a full basis')
    ownK = kernel(AI,size)
    grounded,classes = classifications(ownK)
    need(case['grounded'] == grounded and case['coordinate_classes'] == classes, 'complete grounded coordinates/classes differ')
    C, Q = matrix(case['class_indicator_matrix'],size,len(classes)), matrix(case['class_selector'],len(classes),size)
    need(all(x.denominator == 1 for row in C+Q for x in row), 'class lattice matrices not integral')
    identity = [[F(i == j) for j in range(len(classes))] for i in range(len(classes))]
    need(mul(Q,C) == identity, 'unsaturated class chart: Q C is not I')
    need(C == indicator(classes,size), 'class chart is not the complete literal indicator')
    need(all(sum(row) == 1 and set(row) <= {F(0),F(1)} and all(not row[i] or i in classes[j] for i in range(size)) for j,row in enumerate(Q)), 'class selector is not a literal class coordinate')
    residual = mul(AI,C)
    need(matrix(case['class_residual_matrix'],len(I),len(classes)) == residual, 'class residual matrix differs')
    identification = zeros(residual) and rank(C) == d
    need(case['identification'] is identification and identification is positive, 'fixed-case identification differs')
    step_count,pair_dim = pair_steps(case['pair_propagation'],I,A,K)
    # Exhaust all basis products, and check the forced-rhombus factor identity.
    closure = True
    Kzero = K+[[F(0)]*d]
    tensors = {}
    for rowno in I:
        a,bv,c,dv = [Kzero[i] for i in case['row_labels'][rowno]['motion_indices']]
        tensor = [[a[p]*a[q]+bv[p]*bv[q]-c[p]*c[q]-dv[p]*dv[q] for q in range(d)] for p in range(d)]
        factor = [[(a[p]-c[p])*(a[q]-dv[q])+(a[p]-dv[p])*(a[q]-c[q]) for q in range(d)] for p in range(d)]
        need(tensor == factor, 'forced rhombus square factor identity fails')
        closure = closure and zeros(tensor); tensors[rowno] = tensor
    need(closure is identification, 'basis-product closure and fixed-case IC disagree')
    horn_slacks = [sum(mu[i-1] for i in row['I'])+sum(nu[j-1] for j in row['J'])-sum(lam[k-1] for k in row['K']) for row in context['horn']]
    tight = [[row['r'],row['I'],row['J'],row['K'],str(s)] for row,s in zip(context['horn'],horn_slacks) if not s]
    need(min(horn_slacks) >= 0 and case['horn_rows_checked'] == len(horn_slacks) == 8499 and q(case['horn_minimum']) == min(horn_slacks) and case['tight_horn_rows'] == tight, 'complete Horn fields differ')
    if positive:
        need(min(horn_slacks) > 0 and not tight and case['square_obstruction'] is None, 'positive fixture is not Horn strict')
        offset = vector(case['integer_offset'])
        need(len(offset) == size and all(x.denominator == 1 for x in offset) and all(dot(row,offset)+c == 0 for row,c in zip(AI,cI)), 'integral affine offset fails')
        normals = mul(A,C)
        need(matrix(case['chart_normals'],84,d) == normals, 'original chart normals differ')
        norms = []
        for row in normals:
            need(all(x.denominator == 1 for x in row), 'nonintegral chart normal')
            divisor = 0
            for x in row: divisor = gcd(divisor,abs(int(x)))
            norms.append(sum((int(x)//divisor)**2 for x in row) if divisor else 0)
        need(case['max_primitive_normal_squared_norm'] == max(norms) == 6, 'primitive chart norm bound differs')
        extra = {'integer_offset_and_full_lattice_selector':True, 'max_primitive_normal_squared_norm':max(norms)}
    else:
        obstruction = case['square_obstruction']; need(obstruction['row'] == 19 and 19 in I, 'designated obstruction row differs')
        need(obstruction['row_label'] == case['row_labels'][19], 'obstruction original row label differs')
        motion,coeff = vector(obstruction['motion']),vector(obstruction['basis_coefficients'])
        need(len(motion) == size and len(coeff) == d and [dot(row,coeff) for row in K] == motion and all(dot(row,motion) == 0 for row in AI), 'obstruction motion not in full tangent kernel')
        extended = motion+[F(0)]; values = [extended[i] for i in case['row_labels'][19]['motion_indices']]
        residual19 = dot(A[19],[x*x for x in motion])
        need(vector(obstruction['rhombus_motion_values']) == values == [0,0,1,-1]
             and q(obstruction['square_residual']) == residual19 == -2
             and vector(obstruction['factor_differences']) == [values[0]-values[2],values[0]-values[3]]
             and 2*(values[0]-values[2])*(values[0]-values[3]) == residual19
             and matrix(obstruction['tensor'],d,d) == tensors[19], 'exact square obstruction or factor tensor differs')
        eps = q(case['legal_motion_epsilon']); endpoints = matrix(case['two_feasible_endpoints'],2,size)
        need(eps == F(1,2) and endpoints == [[a+s*eps*m for a,m in zip(xint,motion)] for s in (-1,1)], 'symmetric endpoint fields differ')
        need(all(dot(row,end)+c >= 0 for end in endpoints for row,c in zip(A,constants)), 'full original-row endpoint legality fails')
        facet = case['designated_horn_facet']
        need([facet[k] for k in ('r','I','J','K')] == context['control']['row'] and any(row[:4] == context['control']['row'] for row in tight), 'designated Horn facet field/tightness differs')
        def grassmannian(indices): return [indices[i]-(i+1) for i in reversed(range(len(indices)))]
        outer = grassmannian(facet['K']); inners = [grassmannian(facet[k]) for k in ('I','J')]
        need(facet['grassmannian_outer'] == outer and facet['grassmannian_inners'] == inners, 'Grassmannian shapes differ')
        multiplicity = lr_tableaux(outer,inners[0],inners[1])
        need(facet['lrcalc_multiplicity'] == multiplicity == 1, 'literal LR multiplicity differs')
        extra = {'row19_square_residual':str(residual19), 'legal_endpoints_all_84_rows':True, 'literal_seven_cell_LR_multiplicity':multiplicity}
    return {'name':name,'original_rhombi':84,'original_zero_A_rows':sum(not any(row) for row in A),
            'original_duplicate_A_rows':84-len({tuple(row) for row in A}), 'forced_rows':len(I),'forced_rank':r,
            'dimension':d,'coordinate_classes':len(classes),'grounded_coordinates':len(grounded),
            'complete_basis_products_checked':len(I)*d*d,'identification':identification,'pair_steps_sound':step_count,
            'pair_output_dimension':pair_dim,'pair_completeness_asserted_globally':False,'horn_rows':8499,
            'horn_minimum':str(min(horn_slacks)),**extra}


def check_data(data,frozen,context):
    need(data['schema'] == 'a100-ic-exact-probe/v1' and data['status'] == 'PASS' and data['returned_programs_executed'] is False and data['sources_frozen'] == FROZEN_PIN['path'], 'root result contract differs')
    need([c['name'] for c in data['cases']] == ['mask-'+str(x) for x in frozen['masks']]+['proper-Horn-facet-control'], 'seven fixed cases differ')
    return [check_case(case,frozen,context) for case in data['cases']]


def corruptions(data,frozen,context):
    fixtures = []
    def refuse(label, mutate):
        bad = deepcopy(data); mutate(bad)
        try: check_data(bad,frozen,context)
        except (ValueError,KeyError,IndexError) as error:
            fixtures.append({'control':label,'status':'REFUSED_BY_ACTUAL_CHECKER','reason':str(error)})
        else: raise ValueError('corruption accepted: '+label)
    refuse('missing-forced-row',lambda d:d['cases'][0]['implicit_rows'].pop())
    def missing(d):
        for key in ('original_A','original_B','row_labels'): d['cases'][0][key].pop()
    refuse('missing-original-rhombus',missing)
    refuse('mutated-positive-forcing-multiplier',lambda d:d['cases'][0]['positive_forcing_multiplier'].__setitem__(0,'11'))
    def double_chart(d):
        for row in d['cases'][0]['class_indicator_matrix']: row[0]=str(2*q(row[0]))
    refuse('doubled-unsaturated-class-chart',double_chart)
    refuse('altered-square-obstruction',lambda d:d['cases'][-1]['square_obstruction'].__setitem__('square_residual','0'))
    refuse('altered-obstruction-motion',lambda d:d['cases'][-1]['square_obstruction']['motion'].__setitem__(0,'2'))
    refuse('altered-Horn-field',lambda d:d['cases'][-1]['designated_horn_facet']['I'].__setitem__(0,1))
    refuse('false-Horn-strict-minimum',lambda d:d['cases'][0].__setitem__('horn_minimum',0))
    refuse('missing-kernel-basis-column',lambda d:[row.pop() for row in d['cases'][0]['kernel_basis']])
    refuse('altered-original-boundary-constant',lambda d:d['cases'][0]['original_B'][0].__setitem__(0,'2'))
    refuse('unsound-pair-merge',lambda d:d['cases'][0]['pair_propagation']['steps'][0].__setitem__('merge',[5,21]))
    refuse('altered-source-pin',lambda d:d['cases'][0]['source'].__setitem__('sha256','0'*64))
    return fixtures


def run():
    frozen = json.loads(read_pin(FROZEN_PIN)); data = json.loads(read_pin(RESULT_PIN))
    context = source_context(frozen)
    cases = check_data(data,frozen,context)
    refused = corruptions(data,frozen,context)
    # A second readback seals the fixed input/source byte contract after all checks.
    read_pin(FROZEN_PIN); read_pin(RESULT_PIN)
    for ref in context['pins']: read_pin(ref)
    return {'status':'PASS_EXACT_SEVEN_FIXED_CASES_AND_CORRUPTION_CONTROLS','input_pins':[RESULT_PIN,FROZEN_PIN],
            'source_pins_verified':len(context['pins']), 'horn_full_source_rows':context['horn_source_rows'],
            'horn_checked_roster':'All 8,499 multiplicity-one rows from the pinned complete 8,752-row source; multiplicities 2 and 3 remain authenticated source data.', 'cases':cases,'corruption_controls':refused,
            'producer_Sage_provider_programs_imported_executed_or_compiled':False,
            'uniform_IC_census_or_KTT_claim':False,'scientific_adoption':False}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
