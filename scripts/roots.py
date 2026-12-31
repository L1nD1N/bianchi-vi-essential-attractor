"""Reproduce the list of public Lean claims and add upstream interfaces."""
from pathlib import Path
import re
base = Path(__file__).resolve().parents[1]
names = []
for f in sorted((base/'Proof'/'Bianchi51').glob('*.lean')):
    stack = []
    for line in f.read_text(encoding='utf-8-sig').splitlines():
        if line.startswith('namespace '):
            stack.append(line.split()[1])
        elif line.startswith('end '):
            assert stack.pop() == line.split()[1]
        elif m := re.match(r"^(?:@\[.*\] )?(?:lemma|theorem) ([\w'.]+)",line):
            names.append('.'.join([*stack, m[1]]))
    assert not stack, f
for key in ("essential_attractor","typical_attractor","unavoidable",
            "least_attractor","least_capture","singles_invariant","exact_family",
            "typical_equations","HHW.vacuum_attractor","HHW.equilibrium_scope",
            "HHW.full_family_can_exceed","kasner_contact","saturation",
            "sample_centers","steer","route","passage","follow","all_chords","Cao.nonisolated_contact"):
    if "Bianchi51."+key not in names:
        raise RuntimeError("Missing public theorem "+key)
print("Local claims",len(names))
names += [
    "Bianchi32.singles_exact","Bianchi32.solution_iff",
    "Bianchi32.source_measure","Bianchi32.measure_equations",
    "Bianchi32.singles_closed","Bianchi32.Occ.single_limits",
    "Bianchi32.Occ.pick_time","Bianchi32.Occ.terminal_centers",
    "Bianchi32.Flight.enter","Bianchi32.Flight.pass","Bianchi32.Flight.finish",
    "Bianchi32.Flight.propagate","BianchiAttractor.equations_match",
    "BianchiAttractor.lu_chart","BianchiAttractor.ratio_chart",
]
assert len(set(names))==len(names)
def write(name,lines):
    (base/'audit'/name).write_text(''.join(f'{s}\n' for s in lines),encoding='utf-8',newline='\n')
write('roots.txt',names)
write('Axioms.lean',['import Bianchi51','']+['#print axioms '+n for n in names])
print(f'{len(names)} audit roots')
