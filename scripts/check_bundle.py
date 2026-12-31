"""Verify the shipped checksums and cross-check the formal evidence."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import re

base = Path(__file__).resolve().parents[1]
ev = base/'evidence'
proof = base/'Proof'

def ensure(ok, msg):
    if not ok:
        raise ValueError(msg)

def text(path):
    return path.read_text(encoding="utf-8-sig")

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def evidence(name):
    return json.loads(text(ev/(name+'.json')))

def checked_list():
    out = {}
    for line in text(base/'SHA256SUMS').splitlines():
        h, name = line.split('  ', 1)
        p = PurePosixPath(name)
        ensure(re.fullmatch(r'[0-9a-f]{64}', h), 'Malformed digest')
        ensure(name == p.as_posix() and not p.is_absolute() and
               '\\' not in name and ':' not in name and '..' not in p.parts,
               'Invalid relative name')
        ensure(name not in out, 'Repeated path '+name)
        path = base/p
        ensure(path.resolve().is_relative_to(base) and path.is_file(), 'Bad path '+name)
        out[name] = h
    return out

def check(after):
    dist = checked_list()
    for name, value in dist.items():
        if after and name.startswith('evidence/') and name not in (
                'evidence/upstream.json', 'evidence/reproduction.json'):
            continue
        ensure(digest(base/name) == value, 'Checksum mismatch '+name)
    result = evidence('verification')
    src = [*proof.glob('*.lean'), *proof.glob('Bianchi*/*.lean'),
           proof/'lean-toolchain', proof/'lakefile.toml', proof/'lake-manifest.json',
           *(base/'audit').glob('*.*')]
    actual = {f.relative_to(base).as_posix():digest(f) for f in src}
    ensure(actual == result['sources'] and len(actual) == 253, 'Audit source mismatch')
    ensure(all(dist.get(p) == h for p,h in actual.items()), 'Incomplete checksums')
    old = evidence('upstream')
    ensure(len(old['sha256']) == old['files'] == 219, 'Upstream count')
    ensure(all(actual.get(p) == h for p,h in old['sha256'].items()), 'Upstream source mismatch')
    pins = evidence('pins')
    deps = json.loads(text(proof/'lake-manifest.json'))['packages']
    ensure({d['package']:d['rev'] for d in pins} ==
           {d['name']:d['rev'] for d in deps} and len(pins) == len(deps) == 9, 'Pin mismatch')
    ensure(all(p['matches_manifest'] and p['tracked_changes'] == 0 and
               p['untracked_nonignored_lean_files'] == 0 for p in pins), 'Dependency status')
    ensure(evidence('build')['exit'] == 0 and result['dependency_pins_verified'], 'Build failed')
    roots = text(base/'audit/roots.txt').split()
    ensure(roots == result['roots'] and len(set(roots)) == len(roots) == 169, 'Root mismatch')
    for test in ('version','contract','axioms','replay','nanoda'):
        record = result[test]
        ensure(record['exit'] == 0 and digest(ev/(test+'.log')) == record['sha256'],
               'Log or status mismatch at '+test)
    lines = re.findall(r"'([^\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",
                       text(ev/'axioms.log'))
    ensure(len(lines) == len(roots) and set(n for n,_ in lines) == set(roots), 'Axiom coverage')
    for n,uses in lines:
        ensure(set(filter(None,re.split(r',\s*',uses))) <=
               {'propext','Quot.sound','Classical.choice'}, 'Axiom at '+n)
    ensure('PASS: empty kernel accepted and matched 52181 declarations' in text(ev/'replay.log'),
           'Kernel replay result')
    ensure(result['export']['theorem_records_verified'] == len(roots), 'Export coverage')
    graph = text(ev/'modules.dot')
    ensure(graph.count(' -> ') == 341 and graph.count('[fillcolor=') == 246, 'Module graph')
    paths = text(ev/'proof-paths.tsv').splitlines()
    ensure(len(paths) == 805 and len(evidence('reachability')) == 8, 'Dependency paths')
    for line in paths[1:]:
        a,b,d,seq = line.split('\t')
        chain = seq.split(' -> ')
        ensure(chain[0] == a and chain[-1] == b and len(chain) == int(d)+1 and
               a in roots and b in roots, 'Malformed proof path')
    print('Formal inputs, pins, audit records and graphs agree.')
    if after:
        print('Rebuilt evidence checked against immutable source checksums.')
    else:
        print(f'{len(dist)} distributed checksums verified.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--after-build', action='store_true',
                        help='check new formal evidence instead of its original byte checksums')
    check(parser.parse_args().after_build)
