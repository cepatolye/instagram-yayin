"""Hızlı Reels motoru (OpenCV + ffmpeg boru hattı). 1080x1920, 30 kare.
Güvenli alan: yazılar y 200-1480 arasında; altta Instagram açıklaması, sağda düğmeler var."""
import cv2, numpy as np, math, subprocess, os, wave
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,SR=1080,1920,30,48000
cv2.setNumThreads(2)
FNT={}
def font(ad,s):
    return ImageFont.truetype(FNT[ad],int(s))
def rgba(im):
    """PIL -> önçarpılmış BGR + alfa"""
    a=np.asarray(im.convert('RGBA')); al=a[...,3:4].astype(np.uint16)
    bgr=((a[...,2::-1].astype(np.uint16)*al+127)//255).astype(np.uint8)
    return bgr,a[...,3].copy()
def bas(k,sp,cx,cy,sc=1.0,alfa=1.0,aci=0.0,sx=1.0):
    """sprite'ı merkezi (cx,cy) olacak şekilde yapıştır"""
    if alfa<=0.01 or sc<=0.01 or abs(sx)<0.01: return
    b,a=sp; h,w=a.shape
    if abs(aci)<0.01:
        nw,nh=max(1,int(round(w*sc*abs(sx)))),max(1,int(round(h*sc)))
        if (nw,nh)!=(w,h):
            it=cv2.INTER_AREA if sc<0.8 else cv2.INTER_LINEAR
            b=cv2.resize(b,(nw,nh),interpolation=it); a=cv2.resize(a,(nw,nh),interpolation=it)
        x0,y0=int(round(cx-nw/2)),int(round(cy-nh/2))
    else:
        d=int(math.hypot(w*abs(sx),h)*sc)+4
        M=cv2.getRotationMatrix2D((w/2,h/2),aci,sc); M[:,0]*=1
        M[0,2]+=d/2-w/2; M[1,2]+=d/2-h/2
        b=cv2.warpAffine(b,M,(d,d)); a=cv2.warpAffine(a,M,(d,d)); nw=nh=d
        x0,y0=int(round(cx-d/2)),int(round(cy-d/2))
    X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+nw),min(H,y0+nh)
    if X1<=X0 or Y1<=Y0: return
    b=b[Y0-y0:Y1-y0,X0-x0:X1-x0]; a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if alfa<0.995:
        b=cv2.convertScaleAbs(b,alpha=alfa); a=cv2.convertScaleAbs(a,alpha=alfa)
    r=k[Y0:Y1,X0:X1]
    ia=cv2.merge([255-a]*3)
    r[:]=cv2.add(cv2.multiply(r,ia,scale=1/255.0),b)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def yay(t):
    """hafif taşmalı giriş"""
    t=max(0,min(1,t)); return 1+2.2*(t-1)**3+1.2*(t-1)**2
def sar(m,f,g):
    o=[]
    for p in m.split('\n'):
        c=''
        for k in p.split(' '):
            t=(c+' '+k).strip()
            if f.getlength(t)<=g: c=t
            else: o.append(c); c=k
        o.append(c)
    return o
class Ses:
    def __init__(s,sure): s.n=int(sure*SR); s.b=np.zeros((s.n+SR*2,),np.float32)
    def ekle(s,x,t,v=1.0):
        i=max(0,int(t*SR)); x=x[:len(s.b)-i]; s.b[i:i+len(x)]+=x*v
    def yaz(s,yol,sure):
        x=s.b[:int(sure*SR)]; x=np.tanh(x*0.9); f=int(.35*SR); x[-f:]*=np.linspace(1,0,f)
        x=(x/max(1e-6,np.abs(x).max())*0.86*32767).astype('<i2')
        w=wave.open(yol,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
_r=np.random.default_rng(7)
def T(d): return np.arange(int(d*SR),dtype=np.float32)/SR
def kick(): t=T(.3); return .8*np.sin(2*np.pi*(50*t+3.2*(1-np.exp(-t*30))))*np.exp(-t*11)
def hat(): t=T(.05); n=_r.standard_normal(len(t)).astype(np.float32); return .16*np.diff(n,prepend=0)*np.exp(-t*90)
def clap(): t=T(.14); n=_r.standard_normal(len(t)).astype(np.float32); return .22*np.diff(n,prepend=0)*np.exp(-t*30)
def tel(f,d=.7,par=.5,son=.994):
    """Karplus-Strong: tıngırtılı tel"""
    n=int(SR/f); b=_r.uniform(-1,1,n).astype(np.float32); b=par*b+(1-par)*np.roll(b,1); N=int(d*SR); o=np.empty(N,np.float32)
    for i in range(0,N,n):
        m=min(n,N-i); o[i:i+m]=b[:m]; b=son*.5*(b+np.roll(b,1))
    return o*.55*np.minimum(1,np.arange(N)[::-1]/800)
def zil(f=1568,d=.8,v=.22): t=T(d); return v*(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t)+.25*np.sin(2*np.pi*f*3.02*t))*np.exp(-t*6)
def vuv(d=.28,ters=False):
    t=T(d); n=_r.standard_normal(len(t)).astype(np.float32); n=np.convolve(n,np.ones(6)/6,'same'); e=np.sin(np.pi*t/d)**2; f=np.sin(2*np.pi*(300+1500*(t/d if not ters else 1-t/d))*t)
    return .5*n*e+.05*f*e
def boing(): t=T(.45); return .3*np.sin(2*np.pi*(180*t+26*np.sin(2*np.pi*9*t)*np.exp(-t*5)))*np.exp(-t*6)
def gum(): t=T(.6); return .9*np.sin(2*np.pi*(42*t+5*(1-np.exp(-t*18))))*np.exp(-t*6)+.12*_r.standard_normal(len(t))*np.exp(-t*25)
def miril(f,d):
    """konuşma mırıltısı: çizgi film usulü, kelime söylemez"""
    o=np.zeros(int(d*SR)+SR//4,np.float32); t0=0.; i=0
    while t0<d-.05:
        L=_r.uniform(.065,.105); t=T(L); ff=f*_r.uniform(.86,1.22)
        x=sum(np.sin(2*np.pi*ff*k*t)*g for k,g in ((1,1),(2,.55),(3,.4),(4,.18),(5,.1)))
        e=np.sin(np.pi*np.minimum(1,t/L))**.7; j=int(t0*SR); o[j:j+len(t)]+=.13*x*e
        t0+=L+(_r.uniform(.01,.03) if i%4!=3 else .07); i+=1
    return o
def yazdir(yol,kareler,wav):
    g=yol+'.gecici.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
      '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-g','60','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-shortest','-movflags','+faststart',g],stdin=subprocess.PIPE)
    for k in kareler: p.stdin.write(k.tobytes())
    p.stdin.close()
    if p.wait()!=0: raise SystemExit('ffmpeg hatası')
    os.replace(g,yol)
