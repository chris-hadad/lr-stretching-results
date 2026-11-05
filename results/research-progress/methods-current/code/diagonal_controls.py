"""Explicit opt-in dimensions-zero-through-six arithmetic controls."""
import argparse,json
from pathlib import Path
import diagonal_checker as checker

def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 result=checker.unit_controls()
 result['scope']='Complete declared synthetic arithmetic controls only. BV analyticity, full quotient geometry, lattice/numerator/transition joins and any population acceptance remain explicit premises; no old production trace or population is claimed.'
 with a.output.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result))
if __name__=='__main__':main()
