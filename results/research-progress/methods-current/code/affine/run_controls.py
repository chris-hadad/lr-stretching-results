"""One complete input-chart API control; never a full chart/map census."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse,json
from pathlib import Path
import affine_api as a

def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);z=p.parse_args()
 record=json.loads((Path(__file__).resolve().parent/'data/complete-chart-87.json').read_text())
 checks=a.controls([record])
 d=a.transport.describe(record);U=[row[:] for row in a.IDENTITY];U[0][1]=1;N=a.transport.mul(d['N'],U)
 synthetic={'source_chart':{'mask':-1},'reduction':{'reduced_primitive_normal_bindings':[{'normal':x} for x in N]}}
 e=a.transport.describe(synthetic)
 gm=a.nx.algorithms.isomorphism.GraphMatcher(d['G'],e['G'],node_match=lambda x,y:x['color']==y['color'],edge_match=lambda x,y:x['color']==y['color'])
 assert gm.is_isomorphic()
 witness=a.transport.witness(d,e,gm.mapping)
 V=[row[:] for row in a.IDENTITY];V[0][0]=2;NN=a.transport.mul(d['N'],V);index,L=a.transport.lattice_inverse(NN)
 assert index==2 and L is None
 result={'status':'PASS_SINGLE_COMPLETE_MAP_API_CONTROL','source_chart_mask':87,'complete_source_normals':d['N'],'integer_left_inverse':d['L'],'target_normals':e['N'],'whole_map_witness':witness,'nonsaturated_control_normals':NN,'nonsaturated_control_index':index,'checks':checks,'full_census_or_field_claim':False,'geometry_premise':'The complete source chart/old reduction is source-authenticated; this is a per-chart map/affine-method control, not a fresh all-chart geometry or coefficient proof.'}
 with z.output.open('x') as f:json.dump(result,f,indent=2,default=str);f.write('\n')
 print(json.dumps({'status':result['status'],'mask':87,'checks':checks,'normal_count':len(d['N'])}))
if __name__=='__main__':main()
