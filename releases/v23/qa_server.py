import http.server,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve(); qa=Path(__file__).resolve().parent/'qa'
class H(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**k):super().__init__(*a,directory=str(root),**k)
 def do_GET(self):
  if self.path.split('?')[0] in ('/visual-v23.html','/cover-cadence.html'):
   f=qa/self.path.split('?')[0][1:];self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(f.read_bytes());return
  super().do_GET()
http.server.ThreadingHTTPServer(('127.0.0.1',4173),H).serve_forever()
