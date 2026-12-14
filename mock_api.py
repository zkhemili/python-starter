"""Local deterministic third-party API. This is infrastructure, not a task file."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, urlencode

RECORDS = [
    {'id': i, 'key': f'ENG-{100+i}', 'title': f'Engineering request {i}',
     'status': ['open','done','in_progress','done'][i % 4],
     'updated_at': f'2026-11-{1+i%28:02d}T10:00:00Z',
     'assignee': None if i % 5 == 0 else {'name': ['Amira Khan','Ben Carter','Chloe Martin'][i%3]},
     'project': {'key': ['PLAT','PAY','WEB'][i%3]}, 'estimate': None if i%7==0 else i%8+1}
    for i in range(1, 38)
]
TOKEN = 'practice-token'

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, data, headers=None):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        for key,value in (headers or {}).items(): self.send_header(key,value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == '/health': return self.reply(200, {'ok': True})
        if url.path != '/v1/issues': return self.reply(404, {'error':'not found'})
        if self.headers.get('Authorization') != f'Bearer {TOKEN}':
            return self.reply(401, {'error':'invalid or missing bearer token'})
        qs = parse_qs(url.query)
        try:
            page = int(qs.get('page',['1'])[0]); size = int(qs.get('per_page',['10'])[0])
            if page<1 or not 1<=size<=20: raise ValueError()
        except ValueError: return self.reply(400, {'error':'invalid pagination'})
        if getattr(self.server,'rate_limit_once',False) and not getattr(self.server,'limited',False) and page==2:
            self.server.limited = True
            return self.reply(429, {'error':'rate limited'}, {'Retry-After':'1'})
        start = (page-1)*size
        next_page = f'/v1/issues?{urlencode({"page":page+1,"per_page":size})}' if start+size<len(RECORDS) else None
        return self.reply(200, {'items': RECORDS[start:start+size], 'next': next_page, 'total':len(RECORDS)})

    def log_message(self, fmt, *args):
        if not getattr(self.server,'quiet',False): super().log_message(fmt,*args)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port',type=int,default=8765)
    p.add_argument('--rate-limit-once',action='store_true')
    args=p.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    server.rate_limit_once=args.rate_limit_once
    print(f'Practice API listening on http://127.0.0.1:{args.port}',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=='__main__': main()
