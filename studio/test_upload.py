# fake YouTube: drops one connection and fails one chunk; must end with an intact file, sent once
import http.server,threading,json,os,sys,pathlib,re,tempfile
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import upload as u, queue_state as q
got=bytearray(); n={'put':0,'sessions':0,'thumb':0}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def r(s,c,b=b'{}',**h):
        s.send_response(c); [s.send_header(k,v) for k,v in h.items()]; s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_POST(s):
        s.rfile.read(int(s.headers['Content-Length']))
        if 'thumb' in s.path: n['thumb']+=1; return s.r(403)
        n['sessions']+=1; s.r(200,Location=B+'/s')
    def do_PUT(s):
        d=s.rfile.read(int(s.headers.get('Content-Length') or 0)); n['put']+=1; m=re.match(r'bytes (\d+)-',s.headers['Content-Range'])
        if n['put']==2: return s.r(503)
        if m:
            assert int(m[1])==len(got); got.extend(d)
            if n['put']==4: s.connection.close(); return
        if len(got)==T: return s.r(200,json.dumps({'id':'abc','status':{'privacyStatus':'private'}}).encode())
        s.r(308,**({'Range':f'bytes=0-{len(got)-1}'} if got else {}))
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); B=f'http://127.0.0.1:{srv.server_port}'; threading.Thread(target=srv.serve_forever,daemon=True).start()
u.API=B; u.token=lambda:'t'; u.CHUNK=1000; u.time.sleep=lambda x:0
d=pathlib.Path(tempfile.mkdtemp()); q.STATE=d/'p.json'; data=os.urandom(4500); T=len(data)
(d/'video.mp4').write_bytes(data);(d/'thumb.jpg').write_bytes(b'x');(d/'meta.json').write_text(json.dumps(dict(slug='x',title='t',description='d',tags=[])))
u.main(d); assert bytes(got)==data and n['sessions']==1; print(n,q.state())
ok={'status':{'uploadStatus':'processed','madeForKids':False},'contentDetails':{'duration':'PT9S','contentRating':{}}}
assert u.trouble(ok)==[] and u.trouble({'status':{'uploadStatus':'rejected','rejectionReason':'claim'}})==['rejected claim']
bad=u.trouble({'status':{'uploadStatus':'processed','madeForKids':True},'contentDetails':{'contentRating':{'ytRating':'ytAgeRestricted'},'regionRestriction':{'blocked':['US','DE']}}}); assert len(bad)==3 and 'blocked in 2' in bad[2],bad
