"""Black-box acceptance checks, selected by task number. Starter fails unfinished features intentionally."""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path
from mock_api import Handler, RECORDS, TOKEN

ROOT=Path(__file__).resolve().parent


def run_task(task):
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    server.quiet=True; server.rate_limit_once=(task==4)
    worker=threading.Thread(target=server.serve_forever,daemon=True); worker.start()
    try:
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/('issues.csv' if task>=2 else 'issues.json')
            args=[sys.executable,str(ROOT/'extractor.py'),'--base-url',f'http://127.0.0.1:{server.server_port}','--output',str(path)]
            if task>=2: args+=['--format','csv']
            if task==3: args+=['--status','done','--project','PAY']
            env=dict(os.environ,ISSUE_API_TOKEN=TOKEN)
            result=subprocess.run(args,capture_output=True,text=True,env=env,cwd=ROOT,timeout=25)
            assert result.returncode==0, result.stderr or result.stdout
            if task==1:
                actual=json.loads(path.read_text(encoding='utf-8'))
                assert actual==RECORDS,'Expected all 37 original JSON records in API order.'
            else:
                with path.open(newline='',encoding='utf-8-sig') as f:
                    reader=csv.DictReader(f); actual=list(reader)
                    assert reader.fieldnames==['key','title','status','project','assignee','updated_at'],f'Unexpected headers: {reader.fieldnames}'
                expected=[r for r in RECORDS if task!=3 or (r['status']=='done' and r['project']['key']=='PAY')]
                expected=[{'key':r['key'],'title':r['title'],'status':r['status'],'project':r['project']['key'],'assignee':(r['assignee'] or {}).get('name',''),'updated_at':r['updated_at']} for r in expected]
                assert actual==expected,f'Expected {len(expected)} correctly transformed rows in API order, received {len(actual)}.'
            if task==4: assert server.limited,'The rate-limit path was not exercised.'
    finally:
        server.shutdown(); server.server_close(); worker.join()


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('task',type=int,choices=range(1,5)); args=p.parse_args()
    try: run_task(args.task)
    except (AssertionError, OSError, subprocess.TimeoutExpired, ValueError) as e:
        print(f'NOT YET — {e}'); raise SystemExit(1)
    print(f'PASS — feature {args.task}')

if __name__=='__main__': main()
