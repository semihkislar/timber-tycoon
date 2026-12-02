# Static HTTP server for the multi-file build (ES/classic scripts and assets need http://, not file://).
# Importing this module starts a server on a free port in a background thread; BASE is its root URL.
import http.server,threading,functools,os,socketserver
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# v2.64.2: the older suites measure the economy and the price formulas of earlier releases, so the page they load turns the
# Market truck waves and the per-level price lock off (window.__ttLegacy). test/v264.py sets TT_NEW=1 before importing this
# module and checks both rules as players see them.
LEGACY=not os.environ.get('TT_NEW')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        path=self.path.split('?')[0]
        if LEGACY and path.endswith('.html') and not path.startswith('/releases/'):
            f=os.path.join(ROOT,path.lstrip('/'))
            if os.path.isfile(f):
                body=open(f,'rb').read().replace(b'<head>',b'<head><script>window.__ttLegacy=1</script>',1)
                self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body);return
        return super().do_GET()
    def end_headers(self):
        self.send_header('Cache-Control','no-store'); super().end_headers()
class S(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True; allow_reuse_address=True
_srv=S(('127.0.0.1',int(os.environ.get('TT_PORT','0'))),functools.partial(Q,directory=ROOT))
threading.Thread(target=_srv.serve_forever,daemon=True).start()
BASE=f'http://127.0.0.1:{_srv.server_address[1]}/'
URL=BASE+'index.html'

def ver(s):
    '''version string -> comparable tuple ("2.10" > "2.9"; float() would read 2.10 as 2.1)'''
    return tuple(int(x) for x in str(s).split('.'))
