from pathlib import Path
from subprocess import run
import sys
import tempfile
import shutil
import json
import csv

def test_replay():
    source=Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as folder:
        target=Path(folder)
        for name in ('run.py','analysis.sql','events.jsonl'):
            if (source/name).exists():
                shutil.copy(source/name,target/name)
        snapshots=[]
        for _ in range(2):
            run([sys.executable,'run.py'],check=True,cwd=target)
            metrics=json.loads((target/'metrics.json').read_text())
            report=(target/'results.csv').read_text(encoding='utf8')
            assert len(metrics)==3 and len(list(csv.reader(report.splitlines())))>1
            assert 'SYNTHETIC DATA' in (target/'index.html').read_text(encoding='utf8')
            snapshots.append((metrics,report))
        assert snapshots[0]==snapshots[1]

if __name__=='__main__':
    test_replay()
    print('Replay passed')
