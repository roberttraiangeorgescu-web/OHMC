"""Offline checks for study integrity and the public reader. No private collection needed."""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

from reference import solve

BASE=Path(__file__).resolve().parents[1]
SKILLS=BASE/'skills'
TRIAL=SKILLS/'omhc-evaluate'/'scripts'/'trial.py'
READER=SKILLS/'omhc-source'/'scripts'/'read_source.py'
suite=runpy.run_path(str(TRIAL))
reader=runpy.run_path(str(READER))

def run(*args):
    return subprocess.run([sys.executable,*args],capture_output=True,timeout=20,encoding='utf-8')

class StudyTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.folder=self.root/'study'

    def prepare(self):
        r=run(TRIAL,'prepare',self.folder,'--seed','study-integrity')
        self.assertEqual(r.returncode,0,r.stderr)
        self.digest=hashlib.sha256((self.folder/'plan.json').read_bytes()).hexdigest()
        self.assertIn(self.digest,r.stdout)
        self.plan=json.loads((self.folder/'plan.json').read_bytes())
        self.keys=solve((self.folder/'alpha.txt').read_text(encoding='utf-8'))
        return self.folder

    def answers(self,changes=None):
        for label,arm in self.plan['assignments'].items():
            correct='\n'.join(i+' '+a for i,a in self.keys.items())+'\n'
            (self.folder/(label+'.answer')).write_bytes((changes or {}).get(arm,correct.encode()))

    def test_all_generated_cases_match_independent_rendered_reference(self):
        for n in range(100):
            packets,key,plan=suite['packets']('public-validation-'+str(n))
            self.assertEqual(solve(packets['alpha']),key)
            self.assertEqual(len(set(plan['assignments'].values())),3)
            self.assertEqual(len({text[text.index('Solve the 16'):] for text in packets.values()}),1)

    def test_method_is_the_compact_skill(self):
        original=(SKILLS/'omhc-decide'/'SKILL.md').read_text(encoding='utf-8').split('---',2)[-1].strip()
        self.assertEqual(suite['METHOD'].read_text(encoding='utf-8').strip(),original)
        self.assertEqual(len(original)>0,True)

    def test_prepare_does_not_overwrite_and_empty_answers_remain_failures(self):
        folder=self.prepare()
        self.assertNotEqual(run(TRIAL,'prepare',folder).returncode,0)
        self.assertNotEqual(run(TRIAL,'score',folder).returncode,0)
        self.answers({'direct':b'','checklist':b'unrecognized extra text'})
        r=run(TRIAL,'score',folder,'--plan-sha256',self.digest)
        self.assertEqual(r.returncode,0,r.stderr)
        public=json.loads(r.stdout)
        self.assertNotIn('answer_key',public)
        self.assertTrue(public['external_digest_checked'])
        self.assertEqual(public['omhc']['score'],16)
        self.assertTrue(public['direct']['empty'])
        self.assertEqual(public['direct']['score'],0)
        self.assertTrue(public['checklist']['format_failure'])
        self.assertEqual(public['paired']['omhc_vs_direct']['score_difference'],16)
        self.assertEqual(public['paired']['omhc_vs_direct']['loss_ids'],[])
        self.assertEqual(len(public['paired']['omhc_vs_checklist']['gain_ids']),16)

    def test_exact_scoring_preserves_negative_and_equal_results(self):
        folder=self.prepare()
        self.answers()
        equal=suite['compare'](folder,True)
        self.assertEqual(equal['answer_key'],self.keys)
        self.assertEqual(equal['paired']['omhc_vs_checklist']['score_difference'],0)
        self.assertGreater(equal['paired']['omhc_vs_checklist']['extra_prompt_bytes'],0)
        item=next(iter(self.keys))
        answer=('\n'.join(k+' '+v for k,v in self.keys.items())+'\n'+item+' '+self.keys[item]).encode()
        self.answers({'omhc':answer,'checklist':b'\xff'})
        result=suite['compare'](folder)
        self.assertEqual(result['omhc']['score'],15)
        self.assertTrue(result['checklist']['format_failure'])
        self.assertEqual(result['paired']['omhc_vs_direct']['loss_ids'],[item])
        self.assertEqual(result['paired']['omhc_vs_direct']['score_difference'],-1)
        self.assertEqual(result['omhc']['answer_sha256'],hashlib.sha256(answer).hexdigest())

    def test_packet_plan_and_external_digest_tampering(self):
        folder=self.prepare()
        self.answers()
        with self.assertRaises(ValueError):suite['compare'](folder,plan_sha256='0'*64)
        packet=folder/'alpha.txt'
        original=packet.read_bytes()
        packet.write_bytes(original.replace(b'\n',b'\r\n'))
        with self.assertRaises(ValueError):suite['compare'](folder)
        packet.write_bytes(original)
        self.plan['assignments']['alpha']='bad'
        (folder/'plan.json').write_text(json.dumps(self.plan),encoding='utf-8')
        with self.assertRaises(ValueError):suite['compare'](folder)

    def test_reader_refuses_wrong_or_missing_original(self):
        self.assertEqual(run(READER,self.root,'verify').returncode,2)
        name=reader['PINS']['master'][0]
        (self.root/name).write_text('wrong edition',encoding='utf-8')
        result=run(READER,self.root,'verify')
        self.assertEqual(result.returncode,2)
        self.assertIn('master MISMATCH',result.stdout)
        rejected=run(READER,self.root,'read','master','1','1')
        self.assertEqual(rejected.returncode,2)
        self.assertNotIn('wrong edition',rejected.stdout+rejected.stderr)
        self.assertFalse(any((BASE/name).exists() for name,_,_ in reader['PINS'].values()))

if __name__=='__main__':
    unittest.main()
