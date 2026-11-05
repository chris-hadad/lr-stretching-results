"""Compare every selected public snapshot with freshly reconstructed complete fields."""
from __future__ import annotations
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
import json
from pathlib import Path

TIMINGS={'suite_wall_seconds','suite_cpu_seconds'}

def mathematical(obj):
    if isinstance(obj,dict):return {k:mathematical(v) for k,v in obj.items() if k not in TIMINGS}
    if isinstance(obj,list):return [mathematical(v) for v in obj]
    return obj

def main():
    p=argparse.ArgumentParser()
    for name in ('primary','symbolic','finite','connected-symbolic','connected-controls','output'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();canonical=Path(__file__).resolve().parents[1]/'data/current'
    pairs=[]
    for path in sorted((canonical/'primary').glob('*.json')):
        if path.name!='FROZEN.json':pairs.append((path,a.primary/path.name))
    for path in sorted((canonical/'symbolic').glob('*.json')):
        if path.name!='FROZEN.json':pairs.append((path,a.symbolic/path.name))
    pairs += [(canonical/'connected/finite/FIELDS.json',a.finite/'FIELDS.json'),
        (canonical/'connected/finite/SUPPORT.json',a.finite/'SUPPORT.json'),
        (canonical/'connected/symbolic/SYMBOLIC.json',a.connected_symbolic/'SYMBOLIC.json'),
        (canonical/'connected/controls/MAP-NEGATIVE-CONTROL.json',a.connected_controls/'MAP-NEGATIVE-CONTROL.json')]
    assert len(pairs)==31
    for expected,observed in pairs:
        assert mathematical(json.loads(expected.read_text()))==mathematical(json.loads(observed.read_text())),str(expected.relative_to(canonical))
    result={'status':'PASS','complete_mathematical_snapshots':len(pairs),'primary_files':20,'symbolic_files':7,'connected_files':4,
        'omitted_comparison_keys':sorted(TIMINGS),'scope':'Full JSON equality after removing only the two suite timing keys; not a new original count or proof of the unbounded theorem.'}
    a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
