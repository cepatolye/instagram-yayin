"""Neyse Halin Reels. Kullanım: python3 fal.py <cikti> [ad ...] [--kare]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import motor as m; from motor import *
from PIL import ImageFilter
SPR='/home/claude/vid/spr/'; FD='/home/claude/vid/font/package/'
m.FNT.update(L='/home/claude/vid/lora/package/700Bold/Lora_700Bold.ttf',x=FD+'Nunito_900Black.ttf',b=FD+'Nunito_800ExtraBold.ttf')
KREM=(246,235,220); ALTIN=(243,214,138); BAKIR=(217,160,102)
_c={}
def sp(ad,boy=None):
    if (ad,boy) not in _c:
        im=Image.open(SPR+ad+'.png').convert('RGBA')
        if boy: im=im.resize((round(im.width*boy/im.height),boy),Image.LANCZOS)
        _c[ad,boy]=rgba(im)
    return _c[ad,boy]
def zemin(ic,dis):
    y,x=np.mgrid[0:240,0:135]; d=np.clip(np.hypot((x-67)/110,(y-95)/150),0,1)[...,None]
    a=np.array(ic[::-1])*(1-d)+np.array(dis[::-1])*d; a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    a+=np.random.default_rng(1).uniform(-1.2,1.2,(H,W,1)).astype(np.float32); a=np.clip(a,0,255).astype(np.uint8)
    im=Image.fromarray(a[...,::-1]).convert('RGBA'); o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o)   # köşe süsleri
    for yy in (0,H-26):
        d.rectangle([0,yy,W,yy+26],fill=(255,250,243,235))
        for i in range(0,W,56): d.polygon([(i+14,yy+3),(i+24,yy+13),(i+14,yy+23),(i+4,yy+13)],fill=(43,93,122,255)); d.ellipse([i+38,yy+9,i+46,yy+17],fill=(184,115,51,255))
    im.alpha_composite(o); return np.asarray(im.convert('RGB'))[...,::-1].copy()
def yumusak(r,renk,al):
    k=('y',r,renk,al)
    if k not in _c:
        y,x=np.mgrid[-r:r,-r:r]; a=(np.clip(1-np.hypot(x,y)/r,0,1)**2*al).astype(np.uint8); b=np.stack([(a.astype(int)*c//255).astype(np.uint8) for c in renk[::-1]],-1); _c[k]=(b,a)
    return _c[k]
def toz(k,t,n=26,renk=ALTIN):
    for i in range(n):
        x=(i*397)%W+30*math.sin(t*.7+i); y=(H-((i*211)%H+t*(22+i%5*9)))%H; a=.35+.35*math.sin(t*2.3+i*1.7); bas(k,yumusak(7+i%4*4,renk,230),x,y,1,max(0,a))
def buhar(k,t,x,y,n=9):
    for i in range(n):
        u=((t*.42+i/n)%1); bas(k,yumusak(80,(255,246,232),70),x+34*math.sin(u*6+i*2.1)+(i%3-1)*36,y-u*330,.45+u*1.0,math.sin(math.pi*u))
def parla(k,x,y,r,renk,al=120,sc=1): bas(k,yumusak(200,renk,al),x,y,r/200*sc)
def etiket(ad):
    k='e'+ad
    if k not in _c:
        f=font('b',42); w=int(f.getlength(ad))+64; im=Image.new('RGBA',(w,70)); d=ImageDraw.Draw(im); d.rounded_rectangle([0,0,w-1,69],35,fill=(184,115,51)); d.text((w/2,34),ad,font=f,fill=(255,250,243),anchor='mm'); _c[k]=rgba(im)
    return _c[k]
def yazi(k,t,metin,y,boy=88,renk=KREM,f='L',hiz=.11,bas_t=0.05,gen=840):
    """kelime kelime beliren yazı"""
    key=('w',metin,boy,renk,f)
    if key not in _c:
        b=boy
        while max(font(f,b).getlength(x) for x in metin.split('\n'))>gen: b-=2
        F=font(f,b); L=[]; lh=int(b*1.24)
        for i,s in enumerate(metin.split('\n')):
            x=W/2-F.getlength(s)/2
            for w in s.split(' '):
                wl=F.getlength(w); im=Image.new('RGBA',(int(wl)+50,lh+40)); d=ImageDraw.Draw(im); g=Image.new('RGBA',im.size); ImageDraw.Draw(g).text((25,24+lh/2),w,font=F,fill=(20,8,2,230),anchor='lm'); g=g.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(g); d=ImageDraw.Draw(im); d.text((25,20+lh/2),w,font=F,fill=renk,anchor='lm')
                L.append((rgba(im),x+wl/2,i*lh+lh/2)); x+=wl+F.getlength(' ')
        _c[key]=L
    for i,(s,x,yy) in enumerate(_c[key]):
        u=(t-bas_t-i*hiz)/.2
        if u>0: bas(k,s,x,y+yy+(1-ease(u))*26,.8+.2*yay(u),min(1,u*1.6))
def kelsay(s): return len(s.replace('\n',' ').split())
def yuz(k,t,falci,x,y,r,konus,isim=None):
    d=0
    if t<konus: d=[0,2,1,2,0,1][int(t*13)%6]
    s=sp(f'p_{falci}{d}',2*r); g=.86+.14*yay(t/.3); parla(k,x,y,r*1.55,BAKIR,150)
    bas(k,s,x,y+6*math.sin(t*3),g,1,(1.6*math.sin(t*5.2) if t<konus else .5*math.sin(t*2)))
    if isim: bas(k,etiket(isim),x,y+r+26,yay((t-.1)/.25) if t>.1 else 0)
def disk(k,x,y,r,t=0):
    key=('d',r)
    if key not in _c:
        S=2*r+40; im=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(im); c=S/2
        d.ellipse([c-r+8,c-r+16,c+r+8,c+r+16],fill=(15,6,2,120)); im=im.filter(ImageFilter.GaussianBlur(10)); d=ImageDraw.Draw(im)
        d.ellipse([c-r,c-r,c+r,c+r],fill=(255,250,243)); d.ellipse([c-r*.95,c-r*.95,c+r*.95,c+r*.95],fill=(43,93,122)); 
        for i in range(48): a=i*math.pi/24; d.ellipse([c+r*.92*math.cos(a)-5,c+r*.92*math.sin(a)-5,c+r*.92*math.cos(a)+5,c+r*.92*math.sin(a)+5],fill=(246,235,220))
        q=r*.885; d.ellipse([c-q,c-q,c+q,c+q],fill=(239,224,200))
        tl=Image.new('RGBA',(S,S)); e=ImageDraw.Draw(tl); R=np.random.default_rng(5)
        for i in range(90):
            a=R.uniform(0,6.28); u=q*(1-.35*R.random()**2); w,h=R.uniform(.05,.17)*r,R.uniform(.04,.1)*r; X,Y=c+u*math.cos(a),c+u*math.sin(a); e.ellipse([X-w,Y-h,X+w,Y+h],fill=(74,40,22,int(R.uniform(60,150))))
        tl=tl.filter(ImageFilter.GaussianBlur(5)); mk=Image.new('L',(S,S)); ImageDraw.Draw(mk).ellipse([c-q,c-q,c+q,c+q],fill=255); bos=Image.new('RGBA',(S,S)); im.alpha_composite(Image.composite(tl,bos,mk)); _c[key]=rgba(im)
    parla(k,x,y,r*1.5,BAKIR,110); bas(k,_c[key],x,y,.8+.2*yay(t/.35),1,math.sin(t*.9)*3)
def hap(metin,boy,zemin_,renk):
    k=('h',metin)
    if k not in _c:
        f=font('x',boy); w=int(f.getlength(metin))+76; h=boy+46; im=Image.new('RGBA',(w+10,h+12)); d=ImageDraw.Draw(im); d.rounded_rectangle([6,10,w+6,h+10],h//2,fill=(10,4,0,110)); d.rounded_rectangle([0,0,w,h],h//2,fill=zemin_); d.text((w/2,h/2),metin,font=f,fill=renk,anchor='mm'); _c[k]=rgba(im)
    return _c[k]
KISI={'fatos':('Falcı Fatoş',235),'telve':('Telve Teyze',205),'haticegul':('Falcı Hatice',255),'elaldi':('Hoca Elaldı',112),'kadir':('Kâhin Kadir',98),'mualla':('Medyum Mualla',215),'sevda':('Bacım Sevda',300)}
def kapanis(f,gonder):
    def c(k,t):
        toz(k,t); yuz(k,t,f,540,520,215,0); yazi(k,t,'Neyse halin,\nçıksın falın',800,104,ALTIN,hiz=.08)
        for n,(h,y) in enumerate(((hap('Sen de baktır · bağlantı profilde',46,(184,115,51),(255,250,243)),1130),(hap(gonder,54,(246,235,220),(58,32,16)),1260))):
            u=(t-.45-.2*n)/.25
            if u>0: bas(k,h,540,y,(.7+.3*yay(u))*(1+.018*math.sin(t*9)*n))
        yazi(k,t,'@neysehalinapp  ·  Eğlence içindir',1350,36,(217,190,160),'b',.02,.9)
    return dict(sure=2.6,ciz=c,son=True)
def konus(f,metin,sure,boy=100,r=330,isim=True,y=1130,**e):
    kon=.12*kelsay(metin)+.55
    def c(k,t): toz(k,t); yuz(k,t,f,540,690,r,kon,KISI[f][0] if isim else None); yazi(k,t,metin,y,boy)
    return dict(sure=sure,ciz=c,ses=(f,kon),**e)
def sembol(k,t,ad,x,y,t0,boy=300):
    u=(t-t0)/.35
    if u>0: bas(k,yumusak(200,ALTIN,170),x,y,1.1*max(0,1-(t-t0)/1.1)); bas(k,sp(ad,boy),x,y,.4+.6*yay(u),min(1,u*1.5),(1-ease(u))*-20)
def V_fatos():
    def fincan(k,t): toz(k,t); buhar(k,t,520,860); bas(k,sp('fincan',560),565,1030,yay(t/.3),1,2.2*math.sin(t*4)); yazi(k,t,'Soğumadan açılan\nfincan küser,\nkonuşmaz.',330,88)
    def ic(k,t):
        toz(k,t); yazi(k,t,'Seninkinde ne çıktı?',300,80,ALTIN); disk(k,540,860,410,t)
        for i,(s,a) in enumerate((('s_kus','Kuş: haber sayılır'),('s_balik','Balık: kısmet sayılır'),('s_yol','Yol: yolculuk sayılır'))):
            if i*1.25+.2<t<(i+1)*1.25+.2 or (i==2 and t>=2.7): sembol(k,t,s,540,860,i*1.25+.2,430); yazi(k,t-(i*1.25+.25),a,1330,70,KREM,'x',.05)
    return dict(zemin=((92,52,28),(30,15,8)),sah=[konus('fatos','O fincanı\nsakın hemen açma!',2.1),dict(sure=2.5,ciz=fincan,ses=('fatos',1.4)),dict(sure=4.0,ciz=ic,can=[.2,1.45,2.7]),konus('fatos','Hiçbir şey çıkmadıysa\ntelveyi yemişsin!',2.3,92,boing=1),kapanis('fatos','Kahve arkadaşına at!')])
def V_telve():
    def su(k,t):
        toz(k,t,renk=(159,208,234))
        for r_ in range(4):
            u=(t*.5+r_/4)%1; cv2.ellipse(k,(540,1120),(int(60+u*440),int(20+u*130)),0,0,360,tuple(int(c*(1-u)+60*u) for c in (234,208,159)),5,cv2.LINE_AA)
        u=(t*1.0)%1; bas(k,sp('damla',150),540,760+u*340,1,1-max(0,u-.85)/.15); yazi(k,t,'Eskiler kötü rüyayı\nönce akan suya\nanlatırmış.',310,86)
    def ay(k,t): toz(k,t,40); parla(k,540,1010,420,ALTIN,90); bas(k,sp('ay',400),540,1010,yay(t/.35),1,4*math.sin(t*1.5)); yazi(k,t,'Su alır götürür,\nsana yük kalmaz.',360,92)
    return dict(zemin=((52,62,112),(14,17,38)),sah=[konus('telve','Dün gece\nkötü rüya mı gördün?',2.2,92),dict(sure=2.9,ciz=su,ses=('telve',1.5)),dict(sure=2.4,ciz=ay,ses=('telve',1.2)),konus('telve','Güzel rüyayı ise\ngrup sohbetine yazma!',2.5,88,boing=1),kapanis('telve','Rüyasını anlatana at!')])
def V_hatice():
    def kalp(k,t):
        toz(k,t,renk=(255,190,205)); u=ease(t/1.5); d=250-130*u; n=1+.05*math.sin(t*12)
        parla(k,540,840,500*u+50,(232,87,122),150); bas(k,sp('kalp1',330),540-d,850,n,1,8); bas(k,sp('kalp2',330),540+d,850,n,1,-8)
        yazi(k,t,'Sen',700+95,70,(255,250,243),'x',bas_t=9); yazi(k,t,'Uyumunuz ölçülüyor...',330,76,ALTIN)
        p='%?? ' if t>2.1 else f'%{(int(t*24)*37)%45+55}'; yazi(k,9,p.strip(),1120,190,KREM,'x')
    return dict(zemin=((120,42,72),(38,12,26)),sah=[konus('haticegul','İki isim söyle,\nuyumlarına bakayım.',2.2,94),dict(sure=2.9,ciz=kalp,ses=('haticegul',.9),tik=2.1),konus('haticegul','Yüksek çıkarsa\nisimlerin hikmeti.',2.1,94,isim=False),konus('haticegul','Düşük çıkarsa\nyanlış yazmışsındır!',2.4,88,isim=False,boing=1),kapanis('haticegul','O isme gönder, görsün!')])
def V_elaldi():
    P=np.array([[76,132],[80,178]]),np.array([[80,118],[103,158],[128,118]]),np.array([[128,118],[130,176]])
    M_=np.array([[79,178],[80,118],[103,158],[128,118],[130,176]],float)
    def avuc(k,t):
        toz(k,t); s=1000/180; x0,y0=540-65*s,920-90*s; e=yay(t/.35); bas(k,sp('el',1000),540,920+(1-e)*500)
        q=(M_-[26,22])*s+[x0,y0]; seg=np.hypot(*np.diff(q,axis=0).T); top=seg.sum()*ease((t-.8)/1.5) if t>.8 else 0
        if top>0:
            pts=[q[0]]
            for i,l in enumerate(seg):
                if top>=l: pts.append(q[i+1]); top-=l
                else: pts.append(q[i]+(q[i+1]-q[i])*top/l); break
            pl=np.array(pts,int).reshape(-1,1,2); g=np.zeros((480,270),np.uint8); cv2.polylines(g,[pl//4],False,255,9,cv2.LINE_AA); g=cv2.resize(cv2.GaussianBlur(g,(0,0),6),(W,H)); k[:]=cv2.add(k,cv2.merge([cv2.convertScaleAbs(g,alpha=a) for a in (.15,.45,.6)])); cv2.polylines(k,[pl],False,(110,205,255),13,cv2.LINE_AA); cv2.polylines(k,[pl],False,(225,250,255),5,cv2.LINE_AA)
        yazi(k,t,'Çizgilerin M harfi\nyapıyor mu?',235,84)
    return dict(zemin=((44,78,64),(12,26,22)),sah=[konus('elaldi','Avucunu aç,\nhemen bak!',2.0,108),dict(sure=3.4,ciz=avuc,ses=('elaldi',1.2),can=[2.2]),konus('elaldi','Kimileri buna\n“talihli el” der.',2.2,94,isim=False),konus('elaldi','Çıkmadıysa öbür ele bak.\nO da el sonuçta.',2.6,84,isim=False,boing=1),kapanis('elaldi','Eline bakacak olana at!')])
def V_kadir():
    K=['k_GÜNEŞ','k_AY','k_YILDIZ','k_GÜÇ','k_DENGE','k_ERMİŞ']; A=['neşe','sezgi','umut','sabır','ölçü','durup düşünme']
    def kar(k,t):
        toz(k,t,40); parla(k,540,870,560,(140,90,200),150); i=int(t*FPS)//3
        for d in (2,1): bas(k,sp('kart_arka',760),540+d*26,870+d*14,1,1,-d*3)
        bas(k,sp(K[(i*5+i//6)%6],780),540,870,1,1,math.sin(i*2.1)*2.5); yazi(k,t,'Ekranı durdur!',270,110,ALTIN); 
        if t>.3: yazi(k,t-.3,'Çıkan kart senin.',1310,76)
    def liste(k,t):
        toz(k,t); yazi(k,t,'Kartın ne diyor?',250,84,ALTIN)
        for i in range(6):
            u=(t-.15-.12*i)/.25
            if u>0: x,y=235+(i%3)*305,590+(i//3)*500; bas(k,sp(K[i],380),x,y,yay(u)); yazi(k,t-.2-.12*i,'',0) if 0 else None; ys(k,A[i],x,y+232,min(1,u))
    def ys(k,s,x,y,a):
        q=('ys',s)
        if q not in _c:
            b=44
            while font('x',b).getlength(s)>280: b-=2
            im=Image.new('RGBA',(300,70)); ImageDraw.Draw(im).text((150,35),s,font=font('x',b),fill=KREM,anchor='mm'); _c[q]=rgba(im)
        bas(k,_c[q],x,y,1,a)
    return dict(zemin=((66,46,104),(16,10,32)),sah=[konus('kadir','Kartını ben değil,\nparmağın seçecek.',2.2,94),dict(sure=3.6,ciz=kar,cirp=1),dict(sure=3.2,ciz=liste,can=[.2,.44,.68]),konus('kadir','Hangisi çıktı?\nYorumlara yaz.',2.1,100,isim=False),kapanis('kadir','Kartını merak edene at!')])
def V_mualla():
    def film(k,t):
        g=cv2.cvtColor(k,cv2.COLOR_BGR2GRAY); g=cv2.convertScaleAbs(g,alpha=1.12); k[:]=cv2.merge([cv2.convertScaleAbs(g,alpha=.82),cv2.convertScaleAbs(g,alpha=.95),g]); R=np.random.default_rng(int(t*12))
        for _ in range(3): x=int(R.integers(0,W)); cv2.line(k,(x,0),(x+int(R.integers(-6,6)),H),(190,205,215),1)
        for _ in range(9): cv2.circle(k,(int(R.integers(0,W)),int(R.integers(0,H))),int(R.integers(2,6)),(30,35,40),-1)
        k[:]=cv2.convertScaleAbs(k,alpha=1+.05*math.sin(t*31)); cv2.rectangle(k,(0,0),(W,150),(8,8,8),-1); cv2.rectangle(k,(0,H-150),(W,H),(8,8,8),-1)
    a=konus('mualla','Susun!\nFincan konuşuyor...',2.2,96); c0=a['ciz']; a['ciz']=lambda k,t:(c0(k,t),film(k,t))
    def g(s,metin,bx):
        def c(k,t): toz(k,t); disk(k,540,970,400,t+.3); sembol(k,t,s,540,970,.25,bx); yazi(k,t,metin,240,92); film(k,t)
        return c
    def son(k,t): toz(k,t); disk(k,540,970,400,1); sembol(k,t,'s_tabak',540,970,0,440); yazi(k,t,'O dağ değil,\nbulaşık yığını!',225,104,ALTIN)
    return dict(zemin=((112,48,84),(34,12,26)),sah=[a,dict(sure=1.9,ciz=g('s_yol','Uzun bir yol\ngörüyorum...',440),ses=('mualla',.9)),dict(sure=1.9,ciz=g('s_dag','Önünde koca bir\ndağ görüyorum...',440),ses=('mualla',1.0)),dict(sure=2.4,ciz=son,ses=('mualla',1.0),gum=1),kapanis('mualla','Bulaşığı bekletene at!')])
def V_sevda():
    def yuk(k,t):
        toz(k,t,renk=(255,190,210)); disk(k,540,800,340,t); sembol(k,t,'s_balik',540,800,.15,360); yazi(k,t,'Balık çıkmış:\nkısmet yükleniyor',250,84)
        p=min(99,int(99*ease(t/1.9))); x0,x1=170,910; cv2.rectangle(k,(x0,1230),(x1,1290),(235,225,245),-1); cv2.rectangle(k,(x0+8,1238),(x0+8+int((x1-x0-16)*p/100),1282),(95,122,224),-1); yazi(k,9,f'%{p}',1300,100,ALTIN,'x')
    return dict(zemin=((190,92,110),(64,24,52)),sah=[konus('sevda','Kanka fincanın\nresmen olay!',2.0,104),dict(sure=2.8,ciz=yuk,ses=('sevda',1.0),tik=1.7),konus('sevda','%99’da kaldı...\nModemi kapat aç!',2.3,96,isim=False,boing=1),konus('sevda','Kısmet bu, bağlantı\nkopunca geri gelir.',2.4,88,isim=False),kapanis('sevda','Kankana at, o da baksın!')])
V={'1-fatos-soguyan-fincan':V_fatos,'2-telve-kotu-ruya':V_telve,'3-hatice-isim-uyumu':V_hatice,'4-elaldi-m-harfi':V_elaldi,'5-kadir-ekrani-durdur':V_kadir,'6-mualla-bulasik-dagi':V_mualla,'7-sevda-kismet-yukleniyor':V_sevda}
def dum(): t=T(.3); return .8*np.sin(2*np.pi*(78*t+2.2*(1-np.exp(-t*40))))*np.exp(-t*12)
def tek(): t=T(.09); return .3*np.sin(2*np.pi*620*t)*np.exp(-t*60)+.18*np.diff(m._r.standard_normal(len(t)).astype(np.float32),prepend=0)*np.exp(-t*70)
def sesle(ad,D,sure,yol):
    f=ad.split('-')[1]; a=Ses(sure); R=np.random.default_rng(len(ad)*7)
    kok={'fatos':146.8,'telve':130.8,'hatice':164.8,'elaldi':123.5,'kadir':110,'mualla':146.8,'sevda':174.6}[f]; diz=[0,1,4,5,7,8,10,12] if f not in('sevda','hatice','telve') else [0,2,3,5,7,8,10,12]
    bpm={'telve':84,'kadir':96,'sevda':124,'mualla':92}.get(f,104); v=60/bpm/2; DU,TE,K,C,HH=dum(),tek(),kick(),clap(),hat(); i=0; p=4
    while i*v<sure:
        t=i*v; r=i%8
        if f=='sevda':
            if r in(0,3,6): a.ekle(K,t,.8)
            if r==4: a.ekle(C,t,.6)
            a.ekle(HH,t,.6)
        elif f!='telve':   # düm-tek-tek-düm-tek (düyek)
            if r in(0,4): a.ekle(DU,t,.8)
            if r in(1,3,6): a.ekle(TE,t,.8)
        if r in(0,2,3,5,6) or R.random()<.3:
            p=int(np.clip(p+R.integers(-2,3),0,7)); a.ekle(tel(kok*2*2**(diz[p]/12),.8,.65,.995),t,.42); 
        if r in(0,4): a.ekle(tel(kok/1*2**((0 if r==0 else 7)/12),1.1,.3,.996),t,.6)
        i+=1
    tt=T(sure); a.ekle((.05*np.sin(2*np.pi*kok/2*tt)+.03*np.sin(2*np.pi*kok*1.5*tt*1.002))*(.7+.3*np.sin(tt*2)),0,1)
    t0=0
    for s in D['sah']:
        if t0>0: a.ekle(vuv(.3),t0-.13,.7)
        if 'ses' in s: a.ekle(miril(KISI[s['ses'][0]][1],s['ses'][1]),t0+.08,1.15)
        for c in s.get('can',[]): a.ekle(zil(1318,1.0),t0+c,1.0)
        if s.get('boing'): a.ekle(boing(),t0+.1,.9)
        if s.get('gum'): a.ekle(gum(),t0,1.2); a.ekle(boing(),t0+.25,.9)
        if s.get('cirp'):
            for i in range(int(s['sure']*10)): a.ekle(TE,t0+i*.1,.45)
        if s.get('tik'):
            for i in range(int(s['tik']*12)): a.ekle(zil(900+i*22,.08),t0+i/12,.45)
            a.ekle(gum(),t0+s['tik'],.7)
        if s.get('son'):
            for n,q in enumerate((0,4,7,12)): a.ekle(zil(kok*8*2**(q/12) if kok<150 else kok*4*2**(q/12),1.1),t0+.05+.09*n,.8)
        t0+=s['sure']
    a.yaz(yol,sure)
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if x!='--kare']; os.makedirs(A[0],exist_ok=True)
    for ad in A[1:] or V:
        D=V[ad](); Z=zemin(*D['zemin']); sure=sum(s['sure'] for s in D['sah'])
        if '--kare' in sys.argv:
            o=np.full((640,5*364,3),255,np.uint8)
            for i,s in enumerate(D['sah']): k=Z.copy(); s['ciz'](k,s['sure']*.93); o[:,i*364:i*364+360]=cv2.resize(k,(360,640),interpolation=cv2.INTER_AREA)
            cv2.imwrite(f'{A[0]}/{ad}.jpg',o); print(ad,round(sure,1)); continue
        w=f'{A[0]}/{ad}.wav'; sesle(ad,D,sure,w)
        def kar():
            for s in D['sah']:
                for f in range(round(s['sure']*FPS)):
                    k=Z.copy(); s['ciz'](k,f/FPS+(.8 if s is D['sah'][0] else 0)); yield k
        yazdir(f'{A[0]}/{ad}.mp4',kar(),w); os.remove(w); print('tamam',ad,round(sure,1),flush=True)
