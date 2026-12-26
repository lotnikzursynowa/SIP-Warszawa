import http.server, os, socket, sys, threading, webbrowser
PORT = 8080
HOME = 'http://127.0.0.1:%d' % PORT
BASE = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
class pack:
    @staticmethod
    def read(name):
        with open(os.path.join(BASE, name), 'rb') as f:
            return f.read()
state = b'null'
EXTRA = b'''<style>@media(min-width:900px){body{padding-right:56%;font-size:20px}
iframe{position:fixed;right:1%;top:12px;width:53%;height:70vh;border:2px solid #24498a}}</style>
<script>if(innerWidth>=900){const f=document.createElement('iframe');f.src='/';document.body.append(f)}
addEventListener('keydown',e=>{if(e.target.tagName!=='INPUT'){if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)}})</script>'''

def address():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('10.255.255.255', 1))
        return 'http://%s:%d' % (s.getsockname()[0], PORT)
    except OSError:
        return 'brak sieci'
    finally:
        s.close()

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def reply(self, code, body=b'', kind='text/html', gz=False):
        self.send_response(code)
        self.send_header('Content-Type', kind + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        if gz: self.send_header('Content-Encoding', 'gzip')
        self.end_headers()
        self.wfile.write(body)
    def local(self):
        return self.client_address[0] == '127.0.0.1'
    def do_GET(self):
        p = self.path
        if p == '/': self.reply(200, pack.read('display.html'))
        elif p == '/boczny': self.reply(200, pack.read('boczny.html'))
        elif p == '/controller' and self.local(): self.reply(200, pack.read('controller.html') + EXTRA)
        elif p == '/state': self.reply(200, state, 'application/json')
        elif p == '/data': self.reply(200, pack.read('data.bin'), 'application/json', True)
        elif p == '/halo':
            f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'halo.png')
            if os.path.isfile(f):
                with open(f, 'rb') as img: self.reply(200, img.read(), 'image/png')
            else: self.reply(404)
        elif p == '/info': self.reply(200, address().encode(), 'text/plain')
        else: self.reply(404)
    def do_POST(self):
        global state
        n = int(self.headers.get('Content-Length', 0))
        if self.path == '/state' and self.local() and self.headers.get('Origin', HOME) == HOME and 0 < n < 100000:
            state = self.rfile.read(n)
            self.reply(200)
        else: self.reply(403)

class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = False

try:
    server = Server(('0.0.0.0', PORT), H)
except OSError:
    input('Port 8080 jest zajęty. Naciśnij Enter.')
    sys.exit(1)
print('Sterownik:', HOME + '/controller')
print('Wyświetlacz w sieci:', address())
print('Zamknięcie tego okna wyłącza system.')
threading.Timer(1, webbrowser.open, [HOME + '/controller']).start()
server.serve_forever()
