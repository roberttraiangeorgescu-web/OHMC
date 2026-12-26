"""Check the separate C7 reference, its source map and the public exercise offline."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'reference-skills/omhc-c7'
CASE = SKILL / 'challenge'


def exact(p):
    def pairs(xs):
        assert len(dict(xs)) == len(xs), 'duplicate key'
        return dict(xs)
    return json.loads(p.read_bytes(), object_pairs_hook=pairs)


def digest(x):
    return hashlib.sha256(x).hexdigest()


class FullReference(unittest.TestCase):
    def test_source_identity_and_physical_ranges(self):
        ref = SKILL / 'reference.json'
        self.assertEqual(digest(ref.read_bytes()), '3ab509c051ea24f92ce30748e18a1f167048d422fa9a8adc5c2c481ff9c77b85')
        docs = exact(ref)['documents']
        routes = exact(SKILL / 'routes.json')
        self.assertEqual(routes['version'], '1.4.1')
        data, offsets = {}, {}
        for doc in docs:
            k = doc['key']
            buf = data[k] = (SKILL / doc['path']).read_bytes()
            self.assertEqual(len(buf), doc['bytes'])
            self.assertEqual(digest(buf), doc['sha256'])
            self.assertEqual(routes['sources'][k], doc['path'])
            starts = offsets[k] = [0]
            for line in buf.split(b'\n')[:-1]:
                starts.append(starts[-1] + len(line) + 1)
            if starts[-1] != len(buf):
                starts.append(len(buf))
            self.assertEqual(len(starts) - 1, doc['lines'])
        self.assertEqual(set(data), {'master', 'native', 'max', 'atlas'})
        blocks = [json.loads(r) for r in (SKILL / 'blocks.jsonl').read_bytes().splitlines()]
        self.assertEqual(len(blocks), 963)
        self.assertEqual(len({t['id'] for t in routes['topics']}), 80)
        for t in blocks + routes['topics']:
            k = t['source']
            lo, hi = t['lines']
            a, b = t['bytes']
            self.assertLessEqual(lo, hi)
            self.assertEqual([a, b + 1], [offsets[k][lo-1], offsets[k][hi]])
            self.assertEqual(digest(data[k][a:b+1]), t['sha256'])
        for k in data:
            ranges = [t['lines'] for t in blocks if t['source'] == k]
            n = 1
            for lo, hi in ranges:
                self.assertEqual(lo, n)
                n = hi + 1
            self.assertEqual(n, len(offsets[k]))

    def test_package_boundary(self):
        manifest = 'SHA256SUMS.txt'
        lines = (SKILL / manifest).read_text('utf-8').splitlines()
        expected = {p.relative_to(SKILL).as_posix():digest(p.read_bytes())
                    for p in SKILL.rglob('*') if p.is_file() and p.name != manifest}
        self.assertEqual(sorted(lines), sorted(f'{v}  {k}' for k, v in expected.items()))
        self.assertIn('OMHC C7 reference permission', (SKILL / 'LICENSE').read_text('utf-8'))
        config = exact(ROOT / 'skills.sh.json')
        self.assertNotIn('./reference-skills', config.get('paths', []))
        primary = ROOT / 'skills/omhc-c7'
        self.assertEqual({p.relative_to(primary).as_posix():digest(p.read_bytes())
                          for p in primary.rglob('*') if p.is_file()},
                         {p.relative_to(SKILL).as_posix():digest(p.read_bytes())
                          for p in SKILL.rglob('*') if p.is_file()})
        self.assertEqual(config['groupings'][0]['skills'], ['omhc-c7'])
        self.assertFalse((ROOT / 'plugins/omhc-field-test/reference-skills').exists())
        self.assertFalse((ROOT / 'plugins/omhc-field-test/skills/omhc-c7').exists())
        toolkit = [s for s in (ROOT / 'skills').glob('*/SKILL.md') if s.parent != primary]
        self.assertEqual({s.parent.name for s in toolkit}, {'omhc-decide','omhc-resume','omhc-source','omhc-evaluate'})
        for s in toolkit:
            self.assertIn('https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill', s.read_text('utf-8'))
        skill = (SKILL / 'SKILL.md').read_text('utf-8')
        self.assertIn('name: omhc-c7\n', skill)
        self.assertIn('version: "1.4.1"', skill)
        self.assertNotRegex(skill.lower(), r'wallet|donat|support\.json|transfer funds')

    def test_case_from_dependencies(self):
        task = exact(CASE / 'task.json')
        src = exact(CASE / 'evidence.json')
        changes = exact(CASE / 'changed-evidence.json')['updates']
        schema = exact(CASE / 'answer-schema.json')
        key = exact(CASE / 'expected-results.json')
        self.assertEqual(len(src['conclusions']), 12)
        self.assertEqual(len(changes), 5)
        self.assertEqual(task['budget'], 2)
        roots = {f['id']:f['id'] for f in src['facts']}
        for r in src['reports']:
            roots[r['worker']] = roots[r['copies']]
        self.assertEqual(len({roots[r['worker']] for r in src['reports']}), key['original_readings'])
        cases = schema['properties']['updates']
        self.assertEqual(set(cases['required']), set(key['updates']))
        self.assertEqual(set(key['updates']), {x['id'] for x in changes})
        costs = {x['id']:x['cost'] for x in task['actions']}
        for event in changes:
            status = {}
            for f in src['facts']:
                hit = (f.get('sensor') == event['sensor'] and event['start'] <= f['utc'] < event['end'])
                status[f['id']] = {'valid':2, 'unknown':1, 'invalid':0}[event['status']] if hit else 2
            for r in src['reports']:
                status[r['worker']] = status[r['copies']]
            decisions = {}
            for row in src['conclusions']:
                k = row['id']
                self.assertNotIn(k, status)
                status[k] = max(min(status[x] for x in clause) for clause in row['any_of'])
                decisions[k] = ['reopen', 'hold', 'retain'][status[k]]
            possible = ['stop'] if set(decisions.values()) == {'retain'} else ['repeat', 'redo-all']
            if 'hold' in decisions.values():
                possible.append('log')
            action = min((k for k in possible if costs[k] <= task['budget']), key=costs.get)
            spec = cases['properties'][event['id']]['properties']['decisions']
            self.assertEqual(set(spec['required']), set(decisions))
            self.assertEqual(key['updates'][event['id']], {'decisions':decisions, 'next':action})
