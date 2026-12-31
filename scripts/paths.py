"""Trace selected dependencies through the project part of the proof graph."""
from collections import defaultdict, deque
from pathlib import Path
import json
base = Path(__file__).resolve().parents[1]
ev = base/'evidence'
roots = (base/'audit/roots.txt').read_text(encoding="utf-8").split()
edges = defaultdict(set)
for line in (ev/'direct-uses.tsv').read_text(encoding="utf-8").splitlines():
    a,b = line.split('\t')
    if b.startswith(("Bianchi51.","Bianchi32.","BianchiAttractor.","BianchiPast.",
                     "BianchiZero.","_private.Bianchi")):
        edges[a].add(b)

def shortest(entry):
    paths = {entry:[entry]}
    queue = deque(paths)
    while queue:
        cur = queue.popleft()
        for other in sorted(edges.get(cur,())):
            if other not in paths:
                paths[other] = paths[cur]+[other]
                queue.append(other)
    return paths

keys = ['HHW.vacuum_attractor','essential_attractor','least_attractor','unavoidable',
        'exact_family','typical_equations','Cao.nonisolated_contact','HHW.full_family_can_exceed']
out = ['entry\tdependency\tedges\tshortest_project_path']
counts = {}
for k in keys:
    entry = 'Bianchi51.'+k
    assert entry in roots, entry
    paths = shortest(entry)
    if k not in ('HHW.full_family_can_exceed',):
        for req in ('Bianchi51.saturation','Bianchi51.sample_centers','Bianchi51.steer',
                    'Bianchi51.magnify','Bianchi51.route','Bianchi51.passage',
                    'Bianchi51.slice_centers','Bianchi51.incident_chord',
                    'Bianchi32.Flight.propagate','Bianchi32.Occ.pick_time',
                    'Bianchi32.Occ.single_limits'):
            if req not in paths:
                raise RuntimeError(f"No recorded path from {entry} to {req}")
    if k=='HHW.vacuum_attractor':
        for req in ('Bianchi51.HHW.essential_iff','Bianchi51.HHW.target_iff',
                    'Bianchi32.source_measure','Bianchi51.essential_attractor'):
            assert req in paths, req
    counts[entry] = dict(project_nodes=len(paths),audit_roots=len(set(roots)&set(paths)))
    for name in sorted(set(roots)&set(paths)):
        path = paths[name]
        out.append('\t'.join([entry,name,str(len(path)-1),' -> '.join(path)]))
(ev/'proof-paths.tsv').write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')
(ev/'reachability.json').write_text(json.dumps(counts,indent=2)+'\n',encoding='utf8',newline='\n')
print(f"{len(keys)} entry points, {len(out)-1} audited project paths")
