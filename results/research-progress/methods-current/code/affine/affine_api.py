"""Exact source APIs for complete affine alternatives and integral normal transport; no census runner."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from pathlib import Path

from fractions import Fraction as F

from collections import Counter,defaultdict

from itertools import combinations

from math import comb,gcd,lcm

import argparse,hashlib,json,time,sys

import numpy as np

from scipy.optimize import linprog

import networkx as nx

import normal_transport_api as transport

CAP=512*2**20

FILE_CAP=90*2**20

TRACE=[sgn*k for sgn in (1,-1,-1) for k in range(1,8)]

IDENTITY=[[int(i==j) for j in range(7)] for i in range(7)]

def encoded(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()

def pin(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def dump(p,obj):
 b=encoded(obj);assert len(b)<FILE_CAP
 with p.open('xb') as f:f.write(b)

def dot(a,b):return sum(x*y for x,y in zip(a,b))

def prefix(b):return [sum(b[7*s:7*s+k+1]) for s in range(3) for k in range(7)]

def full_vector(row):return row['normal']+prefix(row['boundary_form'])

def vector_fraction(values):
 q=[F(float(x)).limit_denominator(1000000) for x in values];den=lcm(*(x.denominator for x in q));return [int(x*den) for x in q],den

def problem(record):
 c=record['source_chart'];zero={7*s+k for s in range(3) for k in range(6) if c['mask']&(1<<(6*s+k))};gap=[k for k in range(21) if k not in zero]
 bounds=[(None,None)]*7+[(0,0) if k in zero else (0,None) for k in range(21)]
 eq_cols=[[0]*7+TRACE]+[[0]*7+[int(k==j) for j in range(21)] for k in sorted(zero)]
 eq_labels=['TRACE']+[f'ZERO-GAP-COORDINATE-{k}' for k in sorted(zero)]
 gap_cols=[[0]*7+[int(k==j) for j in range(21)] for k in gap]
 return {'vectors':[full_vector(x) for x in c['rows']],'zero':zero,'gap':gap,'bounds':bounds,'eq_cols':eq_cols,'eq_labels':eq_labels,'gap_cols':gap_cols}

def implication(p,active,rid):
 children=[j for j in active if j!=rid];columns=[p['vectors'][j] for j in children]+p['gap_cols']+p['eq_cols'];npositive=len(children)+len(p['gap'])
 result=linprog([1.0]*npositive+[0.0]*len(p['eq_cols']),A_eq=np.array(columns,dtype=float).T,b_eq=p['vectors'][rid],bounds=[(0,None)]*npositive+[(None,None)]*len(p['eq_cols']),method='highs-ds',options={'time_limit':2.0})
 if not result.success:return None,int(result.status)
 values,den=vector_fraction(result.x)
 if min(values[:npositive])<0 or any(sum(v*c[k] for v,c in zip(values,columns))!=den*p['vectors'][rid][k] for k in range(28)):return None,'RATIONAL_RECONSTRUCTION_FAILED'
 return {'denominator':den,'physical_children':[[j,v] for j,v in zip(children,values) if v],'nonnegative_gap_terms':[[j,v] for j,v in zip(p['gap'],values[len(children):npositive]) if v],'signed_equalities':[[j,v] for j,v in zip(p['eq_labels'],values[npositive:]) if v]},0

def separation(p,active,rid):
 children=[j for j in active if j!=rid]
 result=linprog([0.0]*28,A_ub=-np.array([p['vectors'][j] for j in children],dtype=float),b_ub=[0.0]*len(children),A_eq=[p['vectors'][rid],[0]*7+TRACE],b_eq=[-1.0,0.0],bounds=p['bounds'],method='highs-ds',options={'time_limit':2.0})
 if not result.success:return None,int(result.status)
 y,den=vector_fraction(result.x)
 good=(dot(p['vectors'][rid],y)==-den and dot(TRACE,y[7:])==0 and all(y[7+k]==0 for k in p['zero']) and all(y[7+k]>=0 for k in p['gap']) and all(dot(p['vectors'][j],y)>=0 for j in children))
 if not good:return None,'RATIONAL_RECONSTRUCTION_FAILED'
 common=gcd(den,*y);den//=common;y=[v//common for v in y]
 return {'integer_z_and_gap_vector':y,'negative_parent_value':-den,'tested_other_active_row_ids':children,'gap_coordinates':'three blocks: six adjacent gaps then last part; z first seven','semantics':'This vector violates its named row and is not a legal original or LR evaluation.'},0

def classify(record):
 c=record['source_chart'];p=problem(record);active=list(record['reduction']['retained_original_row_ids']);zero=set(c['zero_normal_original_row_ids']);tests=[]
 start=time.monotonic()
 for rid in list(active):
  if rid in zero:continue
  cert,status=implication(p,active,rid)
  item={'row_id':rid,'implication_solver_status':status,'active_row_ids_before':list(active)}
  if cert is not None:item.update(kind='EXACT_IMPLICATION',certificate=cert);active.remove(rid)
  else:
   sep,sepstatus=separation(p,active,rid);item['separation_solver_status']=sepstatus
   assert sep is not None, f'Unresolved Farkas alternative mask={c["mask"]} row={rid} status={status}/{sepstatus}'
   item.update(kind='EXACT_SEPARATION',certificate=sep)
  tests.append(item)
 normals=sorted({tuple(v//gcd(*c['rows'][j]['normal']) for v in c['rows'][j]['normal']) for j in active if any(c['rows'][j]['normal'])})
 bindings=[{'normal':list(n),'original_row_ids':[j for j in active if any(c['rows'][j]['normal']) and tuple(v//gcd(*c['rows'][j]['normal']) for v in c['rows'][j]['normal'])==n]} for n in normals]
 assert zero<=set(active)
 return {'source_chart':c,'a91_reduction':record['reduction'],'a92':{'tests':tests,'retained_original_row_ids':active,'primitive_normal_bindings':bindings,'seconds':time.monotonic()-start}}

def as_transport(record):return {'source_chart':record['source_chart'],'reduction':{'reduced_primitive_normal_bindings':record['a92']['primitive_normal_bindings']}}

def graph_from(d):
 N=d['N'];P=transport.mul(transport.mul(N,transport.inv(transport.mul(transport.transpose(N),N))),transport.transpose(N));G=nx.Graph()
 for i in range(len(N)):G.add_node(i,color=(str(P[i][i]),tuple(sorted(str(x) for x in P[i]))))
 for i in range(len(N)):
  for j in range(i):G.add_edge(i,j,color=str(P[i][j]))
 return G

def equality_classes(records):
 groups=defaultdict(list);descriptors=[];assignments=[];representatives=[];comparisons=0
 for r in records:
  d=transport.describe(as_transport(r));d.pop('P');d.pop('G');descriptors.append(d);found=None
  for target in groups[d['signature']]:
   comparisons+=1;gm=nx.algorithms.isomorphism.GraphMatcher(graph_from(d),graph_from(target),node_match=lambda a,b:a['color']==b['color'],edge_match=lambda a,b:a['color']==b['color'])
   assert d['index']==target['index']==1, 'General nonsaturated normal-system equality requires separately priced complete lattice-isomorphism alternatives.'
   if gm.is_isomorphic():found=transport.witness(d,target,gm.mapping);break
  if found is None:
   groups[d['signature']].append(d);representatives.append(d)
   found={'source_mask':d['mask'],'target_mask':d['mask'],'normal_permutation':list(range(len(d['N']))),'U':IDENTITY,'inverse_U':IDENTITY,'source_metric':IDENTITY,'all_normal_and_both_lattice_checks':True}
  assignments.append(found)
 return descriptors,representatives,assignments,comparisons

def invariants(d):
 N=d['N'];A=transport.mul(N,transport.transpose(N));norms=Counter(A[i][i] for i in range(len(N)));edges=Counter((min(A[i][i],A[j][j]),max(A[i][i],A[j][j]),A[i][j]) for i in range(len(N)) for j in range(i));vertices=[]
 for i in range(len(N)):vertices.append((A[i][i],Counter((A[j][j],A[i][j]) for j in range(len(N)) if j!=i)))
 return {'norms':norms,'edges':edges,'vertices':vertices}

def deficit(a,b):
 for key,value in sorted(a.items()):
  if value>b.get(key,0):return [key,value,b.get(key,0)]
 return None

def candidate_filter(source,target):
 for name in ('norms','edges'):
  fail=deficit(source[name],target[name])
  if fail:return name,fail
 domains=[]
 for norm,c in source['vertices']:
  allowed=[j for j,(tn,tc) in enumerate(target['vertices']) if norm==tn and deficit(c,tc) is None]
  if not allowed:return 'vertex_domain_empty',[len(domains)]
  domains.append(allowed)
 # Complete bipartite matching is a necessary condition for an injective map.
 occupied={}
 def augment(i,seen):
  for j in domains[i]:
   if j in seen:continue
   seen.add(j)
   if j not in occupied or augment(occupied[j],seen):occupied[j]=i;return True
  return False
 for i in sorted(range(len(domains)),key=lambda x:len(domains[x])):
  if not augment(i,set()):return 'hall_matching_failure',[i]
 return 'CANDIDATE',None

def controls(records):
 record=next(r for r in records if r['source_chart']['mask']==87);p=problem(record)
 parent=record['reduction']['rewrites'][0]['parent_row_id'];active=record['reduction']['retained_original_row_ids']+[parent]
 cert,_=implication(p,active,parent);assert cert is not None
 # A sheared whole normal list has the same projector but is not an orthogonal map.
 d=transport.describe(record);U=[row[:] for row in IDENTITY];U[0][1]=1;N=transport.mul(d['N'],U)
 synthetic={'source_chart':{'mask':-1},'reduction':{'reduced_primitive_normal_bindings':[{'normal':x} for x in N]}}
 e=transport.describe(synthetic);assert d['signature']==e['signature'] and e['index']==1
 gm=nx.algorithms.isomorphism.GraphMatcher(d['G'],e['G'],node_match=lambda a,b:a['color']==b['color'],edge_match=lambda a,b:a['color']==b['color']);assert gm.is_isomorphic();transport.witness(d,e,gm.mapping)
 # Same rational projector under a nonsaturated integer scaling must not pass the lattice premise.
 V=[row[:] for row in IDENTITY];V[0][0]=2;NN=transport.mul(d['N'],V);index,L=transport.lattice_inverse(NN);assert index==2 and L is None
 return {'existing_removed_row_implication_positive':True,'unimodular_shear_full_GL_positive':True,'nonsaturated_scaling_refused':True,'synthetic_controls_are_not_ordinary_originals':True}
