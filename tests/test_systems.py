import json
from pathlib import Path
from claims_intake.run import process
from retail_context.run import compare
from ecommerce_team_config import validate
from shift_monitor.warm import WarmStore

def test_claim_routes():assert process({'claim_id':'X','amount':10})['status']=='routed'
def test_claim_escalates():assert process({'claim_id':'X','amount':2000})['status']=='escalated'
def test_missing_claim():assert process({'amount':10})['status']=='escalated'
def test_context_reduction():assert compare()['reduction_pct']>=50
def test_context_eval():assert all(x['passed'] for x in compare()['evaluations'])
def test_config():validate(Path(__file__).resolve().parents[1])
def test_warm_idempotent(tmp_path):
    w=WarmStore(tmp_path/'warm.sqlite');w.initialize();w.insert_many([{'id':'a','severity':'low'}]);w.insert_many([{'id':'a','severity':'low'}])
    import sqlite3
    with sqlite3.connect(w.path) as db:assert db.execute('SELECT COUNT(*) FROM defects').fetchone()[0]==1
def test_recorded_fixture():
    data=json.loads((Path(__file__).resolve().parents[1]/'fixtures/recorded_responses/shift_C_2026-04-30.json').read_text())
    assert len(data['defects'])==17
