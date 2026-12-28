import argparse,json,sqlite3
from pathlib import Path

def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True)
    s=sub.add_parser('run-shift');s.add_argument('--shift',required=True);s.add_argument('--since',required=True);s.add_argument('--recorded-response',required=True)
    a=p.parse_args();path=Path(a.recorded_response);data=json.loads(path.read_text());defects=data.get('defects',[])
    if not isinstance(defects,list):raise ValueError('defects must be a list')
    out=Path('data');out.mkdir(exist_ok=True)
    state={'shift':a.shift,'since':a.since,'new_defects':len(defects),'source':'demonstration_fixture'}
    (out/'hot_state.json').write_text(json.dumps(state,separators=(',',':')))
    with (out/'shift_scratchpad.jsonl').open('a') as f:f.write(json.dumps(state)+'\n')
    print(f'Shift {a.shift}: {len(defects)} new defects (demo fixture)')
if __name__=='__main__':main()
