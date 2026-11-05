"""Complete literal mass-alphabet and N24/N30 spanning controls; no dual or atlas claim."""
import argparse,itertools,json,math
from pathlib import Path
from mass_api import mass,admissible,alphabet_pairs,need

def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 data=json.loads((Path(__file__).resolve().parents[1]/'data/mass/literal-N24-N30.json').read_text())
 n24=[tuple(n) for n in data['N24']];n30=[tuple(n) for n in data['N30']]
 need(len(n24)==len(set(n24))==24 and len(n30)==len(set(n30))==30,'Complete literal normal rosters')
 need(all(math.gcd(*n)==1 for n in n24+n30),'Every literal normal primitive')
 forbidden=data['forbidden_pair'];left,right=tuple(forbidden['a']),tuple(forbidden['b'])
 need(left in n24 and right in n24 and left!=right and tuple(x+y for x,y in zip(left,right))==(4,0,0,0),'Complete forbidden pair')
 need(not admissible(left) and admissible(right),'Literal alphabet failure')
 generators=data['integer_spanning']['generator_order'];identities=data['integer_spanning']['identities']
 need(all(tuple(n) in n24 for n in generators) and len(identities)==4,'Full integer-spanning roster')
 for row in identities:
  j=row['unit_coordinate'];values=[sum(c*n[k] for c,n in zip(row['coefficients'],generators)) for k in range(4)]
  need(values==row['result']==[int(k==j) for k in range(4)],'Every integer basis identity')
 expected30=sorted([(*n,0,0,0) for n in n24]+[tuple(s*int(k==j) for k in range(7)) for j in range(4,7) for s in (-1,1)])
 need(n30==expected30,'Complete product-lift roster')
 all_alphabet=[n for n in itertools.product(range(-2,3),repeat=7) if admissible(n,primitive=False)]
 primitive_alphabet=[n for n in all_alphabet if math.gcd(*n)==1]
 primitive_pairs=alphabet_pairs(primitive_alphabet,primitive=True)
 full_pairs=alphabet_pairs(all_alphabet,primitive=False)
 need(full_pairs['pair_counts']['nonzero_divisible_pairs']==56,'All extended root-pair equality witnesses')
 need(primitive_pairs['pair_counts']['nonzero_divisible_pairs']==0,'Complete primitive exclusion')
 result={'status':'PASS_LITERAL_MASS_METHOD_CONTROLS','N24':n24,'N30':n30,'integer_spanning':data['integer_spanning'],'forbidden_pair':forbidden,'primitive_alphabet':primitive_alphabet,'full_alphabet_including_zero':all_alphabet,'primitive_pairs':primitive_pairs,'full_pairs':full_pairs,'scope':'Complete declared literal alphabet/roster method only; no dual/scalar population, chart census, actual-field or LR sign claim.'}
 with a.output.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps({'status':result['status'],'N24':24,'N30':30,'primitive_alphabet':len(primitive_alphabet),'full_alphabet':len(all_alphabet),'source_integer_spanning_identities':4}))
if __name__=='__main__':main()
