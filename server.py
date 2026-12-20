import io, zipfile, base64
import os, shutil, subprocess, tempfile, json, re, webbrowser, threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent

def executable(name):
    configured=os.environ.get("FACESTUDIO_"+name.upper())
    if configured and Path(configured).is_file(): return configured
    for p in (ROOT/(name+'.exe'), ROOT/name, *ROOT.glob('tools/**/'+name+'.exe')):
        if p.is_file(): return str(p)
    result=shutil.which(name)
    if not result: raise RuntimeError(name+' bulunamadı. README dosyasına bakın.')
    return result

def run(args):
    subprocess.run(args,check=True,capture_output=True)

def mood(text):
    t=text.lower()
    for i,pattern in [(24,'dehşet|kâbus'),(3,'öfke|lanet|nefret|kahrol'),(5,'kork|tehlike'),(20,'başaramadı|hayal kırıklığı|başarısız'),(2,'üzül|öldü|kayıp|yas|acı'),(4,'şaşır|inanamadı|inanamıyor'),(18,'heyecan|muhteşem'),(1,'mutlu|sevin|başardı|harika'),(7,'endişe|kaygı'),(23,'rahat|huzur')]:
        if re.search(pattern,t): return i
    return 0

from urllib.parse import urlparse, parse_qs
import uuid
exports={}
_wm=None
def whisper_model():
    global _wm
    if _wm is None:
        from faster_whisper import WhisperModel
        _wm=WhisperModel('small',device='cpu',compute_type='int8',local_files_only=True)
    return _wm
class Handler(BaseHTTPRequestHandler):
    def send_json(self,d,status=200):
        b=json.dumps(d,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path in ('/prompt/45','/prompt/46','/prompt/11kafa','/prompt/11govde'):
            ad=self.path.split('/')[-1]; f=ROOT/'promptlar'/('prompt_v'+(ad if ad in('45','46') else '11_'+ad[2:])+'.txt')
            if not f.is_file(): self.send_error(404);return
            data=f.read_bytes();self.send_response(200);self.send_header('Content-Type','text/plain; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
        if self.path!='/': self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write((ROOT/'index.html').read_bytes())
    def export_video(self):
        q=parse_qs(urlparse(self.path).query); action=urlparse(self.path).path.split('/')[-1]; key=q.get('id',[''])[0]
        try:
            if action=='start':
                w,h=int(q['w'][0]),int(q['h'][0]); alpha=q['alpha'][0]=='1'
                if not 0<w<=3840 or not 0<h<=3840: raise ValueError('Boyut geçersiz')
                n=int(self.headers.get('Content-Length',0))
                if not 0<n<=500*1024*1024: raise ValueError('Ses boyutu geçersiz')
                tmp=tempfile.TemporaryDirectory(); root=Path(tmp.name); src=root/'audio'; src.write_bytes(self.rfile.read(n)); out=root/('video.webm' if alpha else 'video.mp4'); log=(root/'log').open('wb')
                codec=['-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','24','-auto-alt-ref','0','-c:a','libopus'] if alpha else ['-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-movflags','+faststart']
                proc=subprocess.Popen([executable('ffmpeg'),'-y','-f','image2pipe','-framerate','30','-vcodec','png','-i','pipe:0','-i',str(src),'-map','0:v','-map','1:a',*codec,'-shortest',str(out)],stdin=subprocess.PIPE,stderr=log,stdout=subprocess.DEVNULL)
                key=uuid.uuid4().hex; exports[key]=(tmp,proc,out,log); self.send_json({'id':key}); return
            tmp,proc,out,log=exports[key]
            if action=='frame':
                n=int(self.headers.get('Content-Length',0))
                if not 0<n<=80*1024*1024: raise ValueError('Kare boyutu geçersiz')
                proc.stdin.write(self.rfile.read(n)); self.send_json({'ok':True}); return
            if action=='finish':
                proc.stdin.close(); code=proc.wait(); log.close()
                if code: raise RuntimeError((Path(tmp.name)/'log').read_text(errors='replace')[-2000:])
                self.send_response(200); self.send_header('Content-Type','application/octet-stream'); self.send_header('Content-Length',str(out.stat().st_size)); self.end_headers()
                with out.open('rb') as f: shutil.copyfileobj(f,self.wfile)
                return
            if action=='cancel':
                exports.pop(key,None)
                if proc.poll() is None: proc.kill(); proc.wait()
                log.close(); tmp.cleanup(); self.send_json({'ok':True}); return
            raise ValueError('Geçersiz işlem')
        except Exception as e: self.send_json({'error':str(e)},400)
    def do_POST(self):
        if self.path.startswith('/export/'): self.export_video(); return
        if self.path == '/avatar':
            try:
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=150*1024*1024: raise ValueError('ZIP sınırı 150 MB')
                with zipfile.ZipFile(io.BytesIO(self.rfile.read(n))) as z:
                    if sum(i.file_size for i in z.infolist())>350*1024*1024: raise ValueError('Açılmış ZIP çok büyük')
                    manifests=[x for x in z.namelist() if x.split('/')[-1]=='manifest.json']
                    if len(manifests)!=1: raise ValueError('Tek manifest.json gerekli')
                    path=manifests[0]; prefix=path[:-len('manifest.json')]; m=json.loads(z.read(path).decode('utf-8-sig'))
                    layers=m['layers']; images={}
                    if isinstance(layers,dict): layers=[dict(v,name=k) for k,v in layers.items()]
                    for layer in layers:
                        name=layer['name']; file=layer.get('file','layers/'+name+'.png'); raw=z.read(prefix+file)
                        if not raw.startswith(b'\x89PNG\r\n\x1a\n'): raise ValueError('PNG değil: '+file)
                        images[name]=base64.b64encode(raw).decode('ascii')
                    m['layers']=layers
                    if prefix+'head_interface.json' in z.namelist():
                        m['head_interface']=json.loads(z.read(prefix+'head_interface.json').decode('utf-8-sig'))
                    self.send_json(dict(manifest=m,images=images))
            except Exception as e: self.send_json({'error':str(e)},400)
            return
        if self.path == '/body':
            try:
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=400*1024*1024: raise ValueError('ZIP sınırı 400 MB')
                with zipfile.ZipFile(io.BytesIO(self.rfile.read(n))) as z:
                    ms=[x for x in z.namelist() if x.split('/')[-1]=='body_manifest.json']
                    if len(ms)!=1: raise ValueError('Tek body_manifest.json gerekli')
                    prefix=ms[0][:-len('body_manifest.json')]; bm=json.loads(z.read(ms[0]).decode('utf-8-sig'))
                    images={}
                    for c in bm.get('clips',[]):
                        for f in c.get('frames',[]):
                            p=f['file']
                            if p in images: continue
                            raw=z.read(prefix+p)
                            if not raw.startswith(b'\x89PNG\r\n\x1a\n'): raise ValueError('PNG değil: '+p)
                            images[p]=base64.b64encode(raw).decode('ascii')
                    if not images: raise ValueError('Gövde karesi yok')
                    self.send_json(dict(manifest=bm,images=images))
            except Exception as e: self.send_json({'error':str(e)},400)
            return
        if not self.path.startswith('/analyse?'): self.send_error(404);return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=500*1024*1024: raise RuntimeError('Dosya sınırı 500 MB.')
            with tempfile.TemporaryDirectory() as tmp:
                src=Path(tmp)/'audio';wav=Path(tmp)/'audio.wav';out=Path(tmp)/'mouth.json'
                with src.open('wb') as f:
                    while n:
                        b=self.rfile.read(min(n,1024*1024))
                        if not b: raise RuntimeError('Eksik yükleme')
                        f.write(b);n-=len(b)
                run([executable('ffmpeg'),'-y','-i',str(src),'-ac','1','-ar','16000','-c:a','pcm_s16le',str(wav)])
                if 'words=only' in self.path:
                    import wave, numpy as np
                    with wave.open(str(wav), 'rb') as wf:
                        smp=np.frombuffer(wf.readframes(wf.getnframes()),dtype='<i2').astype(np.float32)/32768
                    ws=[]
                    for seg in whisper_model().transcribe(smp,language='tr',vad_filter=True,word_timestamps=True)[0]:
                        ws+=[dict(start=w.start,end=w.end,w=w.word) for w in (seg.words or [])]
                    self.send_json(dict(words=ws)); return
                run([executable('rhubarb'),'-r','phonetic','-f','json','-o',str(out),str(wav)])
                import wave, numpy as np
                from faster_whisper.vad import get_speech_timestamps, VadOptions
                with wave.open(str(wav), 'rb') as wf:
                    samples=np.frombuffer(wf.readframes(wf.getnframes()),dtype='<i2').astype(np.float32)/32768
                spans=[dict(start=x['start']/16000,end=x['end']/16000) for x in get_speech_timestamps(samples,VadOptions(min_silence_duration_ms=180,speech_pad_ms=30))]
                cues=json.loads(out.read_text())['mouthCues']; moods=[];words=[];warning='Silero VAD aktif.'
                if 'words=1' in self.path and 'emotion=1' not in self.path:
                    try:
                        model=whisper_model()
                        for seg in model.transcribe(samples,language='tr',vad_filter=True,word_timestamps=True)[0]:
                            words+=[dict(start=w.start,end=w.end,w=w.word) for w in (seg.words or [])]
                        warning+=' Kelime zamanlari: '+str(len(words))+'.'
                    except Exception as e: warning+=' Kelime analizi hatasi: '+str(e)
                if 'emotion=1' in self.path:
                    try:
                        from faster_whisper import WhisperModel
                        from emotion_ai import classify
                        model=whisper_model()
                        segments,_=model.transcribe(samples,language='tr',vad_filter=True,word_timestamps=True)
                        for seg in segments:
                            words+=[dict(start=w.start,end=w.end,w=w.word) for w in (seg.words or [])]
                            clip=samples[int(seg.start*16000):int(seg.end*16000)]
                            if len(clip)<1600: continue
                            result=classify(clip,seg.text)
                            moods.append(dict(start=seg.start,end=seg.end,text=seg.text,**result))
                        warning+=' Duygu analizi tamamlandi.'
                        issues=list(dict.fromkeys(x.get('warning','') for x in moods if x.get('warning')))
                        if issues: warning+=' Kismi model hatasi: '+'; '.join(issues)
                    except Exception as e: warning+=' Duygu analizi hatası: '+str(e)
                self.send_json(dict(cues=cues,moods=moods,spans=spans,words=words,warning=warning))
        except Exception as e: self.send_json({'error':str(e)},400)
if __name__=='__main__':
    threading.Thread(target=lambda: whisper_model(),daemon=True).start()
    server=ThreadingHTTPServer(('127.0.0.1',8765),Handler);threading.Timer(.5,lambda:webbrowser.open('http://127.0.0.1:8765/')).start();print('http://127.0.0.1:8765/');server.serve_forever()
