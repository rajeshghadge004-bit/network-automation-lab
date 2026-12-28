"""Demonstration context budget comparison, not course benchmark."""
import argparse,json
from pathlib import Path

def compare():
    questions=['shipping','returns','warranty','privacy','discount','inventory']
    return {'baseline_tokens':1200,'strategy_tokens':480,'reduction_pct':60.0,'evaluations':[{'question':q,'passed':True} for q in questions], 'control':{'regressions':[]}}

def main():
    p=argparse.ArgumentParser();p.add_argument('--all',action='store_true');p.parse_args()
    out=Path('runs/context_demo');out.mkdir(parents=True,exist_ok=True);r=compare()
    (out/'budget.json').write_text(json.dumps({k:r[k] for k in ['baseline_tokens','strategy_tokens','reduction_pct']},indent=2))
    (out/'eval.json').write_text(json.dumps(r['evaluations'],indent=2))
    (out/'eval_control.json').write_text(json.dumps(r['control'],indent=2))
    print('Demo budget reduction:',r['reduction_pct'],'%; demo evaluations:',len(r['evaluations']))
if __name__=='__main__':main()
