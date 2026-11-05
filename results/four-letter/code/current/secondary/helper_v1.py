"""A84 secondary Fraction certificate fields; independent author, no provider imports.

All fields are reconstructed algebraically from written identities. The variables
are S,v=2S-U until the final cone substitutions. There is no LR oracle, source
numeric input, interpolation, Sage, or comparison with another lane here.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import platform
import sys
import time

PROOF_PINS = {'proofs/A84-FOUR-LETTER-ALL-HEIGHT-v1.md': '00d4f74fab55136e5febd32eaf91b72af568481a3ded3388beb0a047c83b4376', 'proofs/A82-FOUR-LETTER-HEIGHT-v1.md': '6e2d3216d2d03aa67f397e5c531b097bb110cd9c0eb23d4dd0bbb2683b145864'}


def trimmed(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a or [F(0)]


def ua(*terms):
    out = [F(0)] * max((len(p) for c, p in terms), default=1)
    for c, p in terms:
        c = F(c)
        for i, x in enumerate(p):
            out[i] += c * x
    return trimmed(out)


def um(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i+j] += x*y
    return trimmed(out)


def up(a, n):
    out = [F(1)]
    for unused in range(n):
        out = um(out, a)
    return out


@lru_cache(maxsize=None)
def uc(slope, intercept, k):
    """Entire falling-product binomial, including polynomial zero slots."""
    out = [F(1)]
    for i in range(k):
        out = um(out, [F(intercept-i, i+1), F(slope, i+1)])
    return tuple(out)


def ak(k, slope=1):
    return uc(slope, k, k)


def ueval(a, x):
    out = F(0)
    for v in reversed(a):
        out = out*x+v
    return out


def bclean(p):
    return {k: v for k, v in p.items() if v}


def ba(*terms):
    out = defaultdict(F)
    for c, p in terms:
        c = F(c)
        for key, value in p.items():
            out[key] += c*value
    return bclean(out)


def bm(a, b):
    out = defaultdict(F)
    for (p, q), x in a.items():
        for (r, s), y in b.items():
            out[p+r, q+s] += x*y
    return bclean(out)


def bs(p):
    return {(i, 0): x for i, x in enumerate(p) if x}


def bv(p):
    return {(0, i): x for i, x in enumerate(p) if x}


@lru_cache(maxsize=None)
def bc(ss, vv, intercept, k):
    # Expand binom(Z+intercept,k) first; only then set Z=ss*S+vv*v.
    out = {}
    for d, x in enumerate(uc(1, intercept, k)):
        if x:
            for p in range(d+1):
                y = x*comb(d, p)*ss**p*vv**(d-p)
                if y:
                    out[p, d-p] = y
    return out


def beval(p, s, v):
    return sum((x*s**i*v**j for (i, j), x in p.items()), F(0))


def degree(p):
    return max((i+j for i, j in p), default=-1)


def rows(p, d):
    return [[str(p.get((k-j, j), F(0))) for j in range(k+1)]
            for k in range(d+1)]


def univ_slots(p, d=None):
    d = len(p)-1 if d is None else d
    return [str(p[i] if i < len(p) else F(0)) for i in range(d+1)]


@lru_cache(maxsize=None)
def cone_basis(p, q, chart):
    if chart == 'lower':
        ss, sb, vs, vb = 1, 2, 1, 1
    else:
        ss, sb, vs, vb = 2, 1, 1, 0
    x = [comb(p, j)*ss**(p-j)*sb**j for j in range(p+1)]
    y = [comb(q, j)*vs**(q-j)*vb**j for j in range(q+1)]
    out = [0]*(p+q+1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    return tuple(out)


def chamber(p, chart):
    out = defaultdict(F)
    for (s, v), x in p.items():
        for j, value in enumerate(cone_basis(s, v, chart)):
            if value:
                out[s+v-j, j] += x*value
    return bclean(out)


def w_numerator(m, shift=1):
    """Coefficient of z^(3S) in f_S(z)^m/(1-z)^3.

    Each specified tail contributes the full numerator
    -alpha*z^(S+1)+beta*z^(S+2)-gamma*z^(S+3). Terms with
    three specified violations have empty support and are absent by proof.
    shift=0 is a deliberately wrong strict-translation control.
    """
    n = 3*m+2
    cap = [ua((-1, uc(1, 3, 2))), um([1, 1], [3, 1]),
           ua((-1, uc(1, 2, 2)))]
    zero = list(uc(3, n, n))
    one = [F(0)]
    two = [F(0)]
    for i, a in enumerate(cap):
        one = ua((1, one), (1, um(a, uc(2, n-shift-i, n))))
        for j, b in enumerate(cap):
            term = um(um(a, b), uc(1, n-2*shift-i-j, n))
            two = ua((1, two), (1, term))
    entire = ua((1, zero), (m, one), (comb(m, 2), two))
    return entire, {'zero': zero, 'one_specified_signed': one,
                    'two_specified_signed': two,
                    'cap_numerator_signed': cap}


def j_telescopers(m):
    n = 3*m+2
    j0 = ua((F(2, 3), um([0, 1], um(ak(m+1), ak(2*m+1, 2)))))
    delta = 9*(m+1)*(2*m+1)*(3*m+1)*(3*m+2)
    q = [F(2*(51*m**3+96*m**2+58*m+11), delta),
         F(2*(26*m**3+83*m**2+71*m+18), delta),
         F(2*(4*m**3+10*m**2+15*m+7), delta)]
    rd = 9*(3*m+1)*(3*m+2)
    rj = [F(2*(12*m*m+6*m), rd),
          F(2*(46*m*m+41*m+6), rd),
          F(2*(21*m*m+51*m+18), rd),
          F(2*(2*m*m+10*m+12), rd)]
    v_sum = [F(0)]
    for k in range(2*m+1):
        term = um(uc(1, 3*m-k-1, 3*m-k), uc(1, k-1, k))
        v_sum = ua((1, v_sum), (1, term))
    j1 = ua((1, um(um([0, 0, 1], um(ak(m-1), ak(2*m))), q)),
            (1, um(rj, v_sum)))
    # Direct complete j=2 expression. Every h,a,i partner is included.
    j2 = [F(0)]
    for h in range(3):
        for a in range(3-h):
            pref = (-1)**h*comb(2, h)*comb(2-h, a)
            subtotal = [F(0)]
            for i in range(2*m+2-h-a):
                left = uc(0, 2*m-a, 2*m+1-h-a-i)
                right = uc(1, m+1, m+h+2+i)
                term = um(left, right)
                subtotal = ua((1, subtotal), (comb(3+h+i, i), term))
            j2 = ua((1, j2), (pref, um(up([1, 1], a), subtotal)))
    j = ua((1, j0), (-m, j1), (comb(m, 2), j2))
    return j, dict(J0=j0, J1=j1, J2=j2, V=v_sum, Q=q, Rj=rj)


def phi_inverse(m, j, total, strict=True):
    """Inverse Vandermonde Eq7, full i=0..m in variables (S,v)."""
    if total == 'T1':
        ks, kv, kc = 1-j, 1, -1-j
    elif total == '3S':
        ks, kv, kc = 3-j, 0, -j
    else:
        raise ValueError(total)
    out = {}
    for i in range(m+1):
        left = bc(ks, kv, kc+m-i, m-i)
        # Q=v-1 is essential; strict=False is a hostile birth control.
        right = bv(uc(1, 2*m+1+(not strict), 2*m+3+i))
        factor = (-1)**i*comb(2*m-2*j+1+i, i)
        out = ba((1, out), (factor, bm(left, right)))
    return out


def make_fields(m):
    started = time.monotonic()
    n, d = 3*m+2, 3*m+3
    w, w_parts = w_numerator(m)
    j, j_parts = j_telescopers(m)
    t_uni = time.monotonic()-started
    h = {(0, 0): F(1), (1, 0): F(2), (0, 1): F(-1)}
    c = [list(uc(1, 3, 2)), [F(3), F(1)], [F(1)]]
    pcap = {}
    for k in range(3):
        pcap = ba((1, pcap), (1, bm(bs(c[k]), bv(uc(1, 3*m-2, 3*m+k)))))
    phis = {f'X{k}': phi_inverse(m, k, 'T1') for k in range(2)}
    phis.update({f'E{k}': phi_inverse(m, k, '3S') for k in range(3)})
    x = ba((1, phis['X0']), (-m, phis['X1']))
    e = ba((1, phis['E0']), (-m, phis['E1']), (comb(m, 2), phis['E2']))
    partners = {
        'H_W': bm(h, bs(w)),
        'minus4_J': ba((-4, bs(j))),
        'minus2H_over3_B': ba((F(-2, 3), bm(h, bc(1, 1, n-1, n)))),
        'plus2mH_over3_Pcap': ba((F(2*m, 3), bm(h, pcap))),
        'plus4_X': ba((4, x)),
        'plus6_E': ba((6, e)),
    }
    base = ba(*[(1, p) for p in partners.values()])
    a2 = bc(-1, 2, n-2, n)
    wall_partner = bm(h, a2)
    lower_sv = ba((1, base), (1, wall_partner))
    t_sv = time.monotonic()-started-t_uni
    lower = chamber(lower_sv, 'lower')
    upper = chamber(base, 'upper')
    elapsed = time.monotonic()-started
    aux = {
        'univariate_S': {'W': univ_slots(w), 'J': univ_slots(j),
            **{name: univ_slots(p) for name, p in j_parts.items()},
            **{f'W_{name}': univ_slots(p) for name, p in w_parts.items()
               if name != 'cap_numerator_signed'}},
        'cap_numerator_signed': [univ_slots(p) for p in w_parts['cap_numerator_signed']],
        'full_S_v': {name: {'degree': degree(p), 'rows': rows(p, d)}
                      for name, p in {**phis, **partners, 'Pcap': pcap,
                      'X': x, 'E': e, 'A2_on_w_nonnegative': a2,
                      'H_A2_on_w_nonnegative': wall_partner,
                      'C_upper_S_v': base, 'C_lower_S_v': lower_sv}.items()},
        'labeled_cap_multiplicities': {'W': [1, m, comb(m, 2)],
            'J': [1, -m, comb(m, 2)], 'X': [1, -m],
            'E': [1, -m, comb(m, 2)]},
        'strict_shifts': {'tail_cap': 'S+1', 'H': 'U+1',
            'T1': 'S+v-1', 'T2': '2v-S-2', 'Q': 'v-1'},
        'upper_A2': 'IDENTICALLY_ZERO (w=-b)',
    }
    field = {'schema': 'a84-secondary-four-letter-fields/v1', 'm': m,
        'formal_certificate_fields_only': True, 'degree_bound': d,
        'row_convention': 'row[k][j] is coefficient of a^(k-j)b^j',
        'charts': {'lower': {'S': [1, 2], 'U': [1, 3], 'v': [1, 1], 'w': [1, 0]},
                   'upper': {'S': [2, 1], 'U': [3, 2], 'v': [1, 0], 'w': [0, -1]}},
        'lower': {'actual_degree': degree(lower), 'rows': rows(lower, d)},
        'upper': {'actual_degree': degree(upper), 'rows': rows(upper, d)},
    }
    timing = dict(m=m, total_seconds=elapsed, univariate_seconds=t_uni,
                  S_v_seconds=t_sv, chart_seconds=elapsed-t_uni-t_sv)
    return field, aux, timing


def reserve(m):
    n = 3*m+2
    r = [F(1)]
    for k in range(2, n+1):
        r = um(r, [F(1), F(3, k)])
    p = um(ak(m+1), ak(2*m+1, 2))
    c0 = uc(1, 3, 2)
    pbar = [F(2), F(2), F(1, 2)]
    hbar = [F(409, 1458), F(603, 1540), F(37207, 110880),
            F(22387, 110880), F(2599, 36960), F(367, 36960)]
    u3 = [F(0), F(7, 30), F(1), F(4, 9), F(2, 9), F(1, 36)]
    n5 = [F(0), F(1), F(1361, 1680), F(427, 1080)]
    signed = {
        'main': um([F(1), F(27, 8), F(3)], r),
        'P': ua((F(-8, 3), um([0, 1], p))),
        'pbar': ua((-1, um(um([0, 1, 1], pbar), ak(n-3, 2)))),
        'Hbar': ua((-1, um(um([0, 1], hbar), ak(n-6)))),
        'B': ua((-1, um([F(0), F(4, 33), F(3, 22)], ak(n-1, 2)))),
        'Pcap': ua((F(-1, 36), um(um([0, 1, 2], c0), ak(n-4)))),
        'A2': ua((F(-1, 110), um([0, 1, 2], ak(n-2)))),
        'X0': ua((F(-4, 33), um([0, 1], ak(n-2, 2)))),
        'X1': ua((F(-1, 11), um(u3, ak(n-4)))),
        'E1': ua((-1, um(u3, ak(n-4, 2)))),
        'E2': ua((F(-3, 4), um(n5, ak(n-6)))),
    }
    g = ua(*[(1, p) for p in signed.values()])
    return g, signed


def write_json(p, value):
    p.write_text(json.dumps(value, indent=2, sort_keys=True)+'\n')


def digest(p):
    return {'bytes': p.stat().st_size, 'sha256': sha256(p.read_bytes()).hexdigest()}


def metadata():
    return {'python': sys.version, 'executable': sys.executable,
            'platform': platform.platform(), 'helper': str(Path(__file__).resolve()),
            'helper_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
            'written_input_pins_from_root_dependency_manifest': PROOF_PINS,
            'source_numeric_arrays_or_provider_code_read': False,
            'other_lane_code_or_output_read': False}


def new_out(name):
    out = Path(name).resolve()
    out.mkdir(parents=True, exist_ok=False)
    return out


def freeze(out, files):
    record = {'schema': 'a84-secondary-frozen-fields/v1', **metadata(),
              'files': {p.name: digest(p) for p in files},
              'before_external_or_other_lane_comparison': True,
              'source_numeric_comparison': 'NOT_PERFORMED',
              'primary_lane_comparison': 'NOT_PERFORMED'}
    write_json(out/'FREEZE.json', record)
    return record


def read_frozen(out):
    record = json.loads((out/'FREEZE.json').read_text())
    for name, pin in record['files'].items():
        if digest(out/name) != pin:
            raise AssertionError(f'frozen field changed: {name}')
    return record


def build(args):
    out = new_out(args.output)
    files, times, fields = [], [], []
    for m in args.heights:
        f, a, t = make_fields(m)
        fp, ap = out/f'bridge-m{m:02d}.json', out/f'components-m{m:02d}.json'
        write_json(fp, f)
        write_json(ap, a)
        files.extend([fp, ap])
        fields.append(f)
        times.append(t)
        print(json.dumps({'constructed_m': m, **t}), flush=True)
    fr = freeze(out, files)
    # Only after all requested full arrays have been frozen inspect coverage/signs.
    checks = []
    for f in fields:
        d = f['degree_bound']
        for chart in ('lower', 'upper'):
            values = [F(x) for row in f[chart]['rows'] for x in row]
            checks.append({'m': f['m'], 'chart': chart, 'slots': len(values),
                'zero_slots': sum(x == 0 for x in values),
                'negative_slots': sum(x < 0 for x in values),
                'all_strictly_positive': all(x > 0 for x in values),
                'constant': f[chart]['rows'][0][0],
                'degree': f[chart]['actual_degree'],
                'full_triangular_rows': len(f[chart]['rows']) == d+1 and
                    all(len(row) == k+1 for k, row in enumerate(f[chart]['rows']))})
    summary = {'schema': 'a84-secondary-build-summary/v1', **metadata(),
        'checks_after_freeze': checks, 'timings': times,
        'full_slots': sum(z['slots'] for z in checks),
        'freeze_sha256': digest(out/'FREEZE.json')['sha256'],
        'no_numerical_original_oracle_calls': True}
    write_json(out/'SUMMARY.json', summary)
    print(json.dumps(summary), flush=True)
    if not all(z['all_strictly_positive'] and z['constant'] == '1' and
               z['degree'] == 3*z['m']+3 and z['full_triangular_rows'] for z in checks):
        raise AssertionError('frozen full-field acceptance check failed')


def build_reserve(args):
    out = new_out(args.output)
    start = time.monotonic()
    g, signed = reserve(19)
    p = out/'reserve-G19.json'
    write_json(p, {'schema': 'a84-secondary-complete-G19/v1', 'm': 19,
        'auxiliary_lower_reserve_only': True, 'degree_bound': 60,
        'coefficient_order': 'ordinary S^k, k=0..60',
        'actual_degree': len(g)-1, 'coefficients': univ_slots(g, 60),
        'complete_signed_partners': {name: univ_slots(p, 60) for name, p in signed.items()}})
    freeze(out, [p])
    checked = {'slots': 61, 'actual_degree': len(g)-1, 'constant': str(g[0]),
               'all_strictly_positive': all(x > 0 for x in g),
               'seconds': time.monotonic()-start, 'checks_after_freeze': True}
    write_json(out/'SUMMARY.json', checked)
    print(json.dumps(checked), flush=True)
    if len(g) != 61 or g[0] != 1 or not checked['all_strictly_positive']:
        raise AssertionError('G19 complete reserve failed')


def nncomb(n, k):
    if n < 0 or k < 0:
        raise ValueError((n, k))
    return comb(n, k) if n >= k else 0


def defining_phi(m, j, s, v, total):
    if v < 2:
        return 0
    t = s+v-1 if total == 'T1' else 3*s
    k, p, alpha = t-j*(s+1), 2*j+1, 2*m-2*j+2
    if k < v-2:
        raise ValueError('outside written support')
    return sum(nncomb(r+alpha-1, alpha-1)*nncomb(v-2-r+p, p)*
               nncomb(k-r+m, m) for r in range(v-1))


def capped_auxiliary(m, s):
    """Bounded integer convolution of character-tail counts, not LR data."""
    dp = {(0, 0): 1}
    choices = [(total, b, total-b+1) for total in range(s+1)
               for b in range(total+1)]
    for unused in range(m):
        nxt = defaultdict(int)
        for (total, bsum), value in dp.items():
            for add, b, multiplicity in choices:
                if total+add <= 3*s:
                    nxt[total+add, bsum+b] += value*multiplicity
        dp = nxt
    w, j = 0, 0
    for (total, bsum), value in dp.items():
        outer = 3*s-total
        w += value*comb(outer+2, 2)
        j += value*sum((outer-x+1)*max(x+bsum-s, 0) for x in range(outer+1))
    return w, j


def get_poly(data):
    return {(k-j, j): F(x) for k, row in enumerate(data['rows'])
            for j, x in enumerate(row) if F(x)}


def controls(args):
    source = Path(args.input).resolve()
    read_frozen(source)
    out = new_out(args.output)
    all_results = []
    for fp in sorted(source.glob('bridge-m*.json')):
        field = json.loads(fp.read_text())
        m, d = field['m'], field['degree_bound']
        components = json.loads((source/f'components-m{m:02d}.json').read_text())
        lower, upper = field['lower']['rows'], field['upper']['rows']
        knot = all(lower[k][k] == upper[k][0] for k in range(d+1))
        # Both wall endpoints are complete field restrictions, including degree 0.
        endpoint_s_u = [lower[k][0] for k in range(d+1)]
        endpoint_u_2s = [upper[k][k] for k in range(d+1)]
        walls = {'knot_all_slots_agree': knot, 'slots': d+1,
            's_eq_u_endpoint_all_slots_positive': all(F(x) > 0 for x in endpoint_s_u),
            'u_eq_2s_endpoint_all_slots_positive': all(F(x) > 0 for x in endpoint_u_2s),
            's_eq_u_endpoint': endpoint_s_u, 'u_eq_2s_endpoint': endpoint_u_2s}
        a2 = get_poly(components['full_S_v']['A2_on_w_nonnegative'])
        birth_w = all(beval(a2, 2*v-w, v) == 0 for w in (0, 1) for v in (1, 2, 3))
        polynomials = {name: get_poly(components['full_S_v'][name])
                       for name in ('X0', 'X1', 'E0', 'E1', 'E2', 'Pcap')}
        birth_v = all(beval(p, s, v) == 0 for p in polynomials.values()
                      for s in (0, 1, 2, 3) for v in (0, 1))
        all_results.append({'m': m, 'walls': walls,
                            'strict_w_births_zero': birth_w, 'strict_v_births_zero': birth_v})
        if not (knot and walls['s_eq_u_endpoint_all_slots_positive'] and
                walls['u_eq_2s_endpoint_all_slots_positive'] and birth_v and birth_w):
            raise AssertionError(f'wall or birth defect m={m}')
    auxiliary = []
    phi_count = 0
    for m in (3, 6):
        w, wp = w_numerator(m)
        j, unused = j_telescopers(m)
        for s in range(4):
            dw, dj = capped_auxiliary(m, s)
            auxiliary.append({'m': m, 'S': s, 'W_convolution_equal': ueval(w, s) == dw,
                'J_convolution_equal': ueval(j, s) == dj,
                'W_auxiliary_value': str(dw), 'J_auxiliary_value': str(dj)})
        for total, maxj in (('T1', 1), ('3S', 2)):
            for cap in range(maxj+1):
                polynomial = phi_inverse(m, cap, total)
                for s in range(4):
                    for v in range(s+1):
                        if beval(polynomial, s, v) != defining_phi(m, cap, s, v, total):
                            raise AssertionError((m, cap, total, s, v))
                        phi_count += 1
    if not all(z['W_convolution_equal'] and z['J_convolution_equal'] for z in auxiliary):
        raise AssertionError('auxiliary convolution defect')
    w, wp = w_numerator(3)
    wrong, unused = w_numerator(3, shift=0)
    missing_two = ua((1, wp['zero']), (3, wp['one_specified_signed']))
    ph = phi_inverse(3, 0, '3S')
    wrong_phi = phi_inverse(3, 0, '3S', strict=False)
    missing_e2 = phi_inverse(3, 2, '3S')
    hostile = {
        'W_wrong_strict_shift_rejected_by_auxiliary_convolution': ueval(wrong, 2) != capped_auxiliary(3, 2)[0],
        'W_missing_two_cap_rejected_by_auxiliary_convolution': ueval(missing_two, 2) != capped_auxiliary(3, 2)[0],
        'Phi_wrong_strict_shift_rejected_at_v1': beval(ph, 2, 1) == 0 and beval(wrong_phi, 2, 1) != 0,
        'E_missing_two_cap_changes_full_polynomial': bool(missing_e2),
        'E_two_cap_birth_v2_nonzero': beval(missing_e2, 2, 2) != 0,
    }
    if not all(hostile.values()):
        raise AssertionError('hostile control did not distinguish mutation')
    report = {'schema': 'a84-secondary-targeted-controls/v1', **metadata(),
        'frozen_input_root': str(source), 'input_freeze': digest(source/'FREEZE.json'),
        'complete_wall_and_birth_controls': all_results,
        'bounded_auxiliary_convolutions': auxiliary,
        'inverse_Phi_vs_defining_convolution_checks': phi_count,
        'hostile_controls': hostile, 'no_original_scalar_or_LR_oracle_calls': True}
    rp = out/'CONTROLS.json'
    write_json(rp, report)
    freeze(out, [rp])
    print(json.dumps({'m_fields': len(all_results), 'Phi_checks': phi_count,
        'auxiliary_W_J_checks': len(auxiliary)*2, 'hostile_controls': hostile}), flush=True)


def main():
    parser = argparse.ArgumentParser()
    subs = parser.add_subparsers(dest='action', required=True)
    p = subs.add_parser('build')
    p.add_argument('--heights', nargs='+', type=int, required=True)
    p.add_argument('--output', required=True)
    p.set_defaults(func=build)
    p = subs.add_parser('reserve')
    p.add_argument('--output', required=True)
    p.set_defaults(func=build_reserve)
    p = subs.add_parser('controls')
    p.add_argument('--input', required=True)
    p.add_argument('--output', required=True)
    p.set_defaults(func=controls)
    a = parser.parse_args()
    a.func(a)


if __name__ == '__main__':
    main()
