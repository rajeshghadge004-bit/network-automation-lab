"""Seed demonstration warm state once; idempotent."""
import json,sqlite3
from pathlib import Path
class WarmStore:
    def __init__(self,path):self.path=Path(path)
    def initialize(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with sqlite3.connect(self.path) as db:db.execute('CREATE TABLE IF NOT EXISTS defects (id TEXT PRIMARY KEY, severity TEXT)')
    def insert_many(self,items):
        with sqlite3.connect(self.path) as db:db.executemany('INSERT OR IGNORE INTO defects VALUES (?,?)',[(x['id'],x['severity']) for x in items])
if __name__=='__main__':
    w=WarmStore('data/warm.sqlite');w.initialize();w.insert_many(json.load(open('fixtures/defects.json')));print('Warm state seeded')
