"""Demonstration agent loop with bounded routing and escalation."""
import argparse, json
from pathlib import Path

def process(claim):
    trace=[]
    for turn in range(1, 4):
        if not claim.get('claim_id'):
            trace.append({'turn':turn,'tool_use':'validate','stop_reason':'missing_claim_id'})
            return {'status':'escalated','trace':trace}
        if claim.get('amount',0)>1000:
            trace.append({'turn':turn,'tool_use':'risk_review','stop_reason':'escalation_required'})
            return {'status':'escalated','trace':trace}
        trace.append({'turn':turn,'tool_use':'validate','stop_reason':'end_turn'})
        return {'status':'routed','trace':trace}
    return {'status':'escalated','trace':trace}

def main():
    p=argparse.ArgumentParser();p.add_argument('--all',action='store_true');p.parse_args()
    claims=[{'claim_id':'DEMO-1','amount':100},{'claim_id':'DEMO-2','amount':2000}, {'amount':50}]
    results=[process(c) for c in claims];out=Path('runs/claims_demo');out.mkdir(parents=True,exist_ok=True)
    (out/'summary.md').write_text('# Demo claims summary\n'+ '\n'.join(f'- Case {i}: {r["status"]}' for i,r in enumerate(results,1))+'\n')
    (out/'traces.jsonl').write_text(''.join(json.dumps({'case':i,**r})+'\n' for i,r in enumerate(results,1)))
    (out/'queues.jsonl').write_text(''.join(json.dumps({'case':i,'status':r['status']})+'\n' for i,r in enumerate(results,1) if r['status']=='routed'))
    (out/'escalations.jsonl').write_text(''.join(json.dumps({'case':i,'status':r['status']})+'\n' for i,r in enumerate(results,1) if r['status']=='escalated'))
    print('Demo artifacts:',out)
if __name__=='__main__':main()
