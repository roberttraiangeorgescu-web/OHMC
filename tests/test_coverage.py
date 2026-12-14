"""Boundary cases for scoring and the recovery benchmark."""
from pathlib import Path
import tempfile,json,runpy,unittest
from reference import solve
ROOT=Path(__file__).resolve().parents[1]
trial=runpy.run_path(str(ROOT/'skills/omhc-evaluate/scripts/trial.py'))

class Coverage(unittest.TestCase):
    def test_wrong_grammar_does_not_count_as_attempt(self):
        prompts,key,plan=trial['packets']('malformed-contract')
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/'plan.json').write_bytes(json.dumps(plan).encode())
            invalid={'P':'Z','Q':'99999','T':'-7','R':'ZZ'}
            bad='\n'.join(i+' '+invalid[i[0]] for i in key)
            for label,content in prompts.items():
                (root/(label+'.txt')).write_bytes(content.encode())
                (root/(label+'.answer')).write_bytes(bad.encode())
            data=trial['compare'](root)['direct']
            self.assertEqual(data['score'],0)
            self.assertCountEqual(data['missing_or_malformed'],key)
            self.assertEqual(data['infeasible_choice'],[])
            self.assertTrue(data['format_failure'])
    def test_only_canonical_responses_become_decisions(self):
        keys={'R1':'-','R2':'ABC','R3':'-','P1':'B','Q1':'0000','T1':'0','T2':'40'}
        actual=trial['read_predictions']('R1 BA\nR2 ABB\nR3 AFG\nP1 A\nQ1 0000\nT1 0\nT2 01',keys)
        self.assertEqual(actual,{'R1':None,'R2':None,'R3':None,'P1':'A','Q1':'0000','T1':'0','T2':None})
    def test_hold_authority_and_uncovered_cases_reach_the_solver(self):
        for seed in range(24):
            prompt,key=trial['generate']('boundary-'+str(seed))
            self.assertEqual(solve(prompt),key)
            self.assertIn('-', [v for k,v in key.items() if k.startswith('R')])
            self.assertIn('0000',[v for k,v in key.items() if k.startswith('Q')])
            self.assertIn('X X X X X',prompt)
            self.assertTrue(any(' withheld=' in line and not line.endswith('withheld=.') for line in prompt.splitlines() if line.startswith('R') and line[1:2].isdigit()))
    def test_recovery_exercise_includes_both_wait_and_resume(self):
        choices=set()
        for i in range(8):
            _,key=trial['generate']('review-'+str(i))
            choices.update(v for k,v in key.items() if k.startswith('R'))
        self.assertEqual({0 if v=='-' else len(v) for v in choices},{0,1,2})
if __name__=='__main__':unittest.main()
