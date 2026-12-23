"""Aile skeci v2. Kullanım: python3 aile.py <senaryolar.json> <cikti_klasoru> [ad ...] [--kare]"""
import sys,json,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import motor as m; from motor import *
from PIL import ImageFilter
from scipy import ndimage
KAR=os.environ.get('KARAKTERLER','/home/claude/instagram-yayin/karakterler'); NP=os.environ.get('NEPISIRELIM','/home/claude/ne-pisirelim')
FD=os.environ.get('NUNITO','/home/claude/vid/font/package')
m.FNT.update(x=FD+'/Nunito_900Black.ttf',b=FD+'/Nunito_800ExtraBold.ttf',m=FD+'/Nunito_700Bold.ttf')
KOYU=(43,33,27)
_c={}
def poz(ad):
    if ad in _c: return _c[ad]
    im=Image.open(f'{KAR}/{ad}.png')
    if not(im.mode=='RGBA' and im.getextrema()[3][0]==0):
        q=np.asarray(im.convert('RGB')).astype(int); y=np.abs(q-np.array([243,233,220])).sum(2)<28
        l,_=ndimage.label(y); k=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0}
        # kapalı kalan zemin adaları (kol arası): büyük ve düz renkse onları da sil
        sil=set(k)
        if ad.startswith('isil'):
            q2=np.abs(q-np.array([243,233,220])).sum(2)<14; l2,n2=ndimage.label(q2); al=np.bincount(l2.ravel())
            ada=np.isin(l2,[i for i in range(1,n2+1) if al[i]>350]); ada=ndimage.binary_dilation(ada,iterations=2)&(np.abs(q-np.array([243,233,220])).sum(2)<60); l=np.where(ada,-1,l); sil.add(-1)
        a=(~np.isin(l,list(sil))).astype(np.uint8)*255
        a=Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1)); im=im.convert('RGB'); im.putalpha(a)
    im=im.crop(im.getchannel('A').getbbox())
    # hafif gölge
    g=Image.new('RGBA',(im.width+60,im.height+60)); s=Image.new('RGBA',im.size,(60,35,20,0)); s.putalpha(im.getchannel('A').point(lambda v:int(v*.35)))
    g.paste(s,(38,34),s); g=g.filter(ImageFilter.GaussianBlur(12)); g.alpha_composite(im,(30,20)); _c[ad]=rgba(g); return _c[ad]
ARKA={'mutfak':((243,233,220),.45),'gerilim':((190,70,50),.38),'soguk':((120,150,170),.45),'sevinc':((250,205,110),.42)}
def arka(ad):
    k='a'+ad
    if k not in _c:
        s=Image.open(f'{KAR}/sahne-mutfak-ikili.png').convert('RGB').resize((270,480)).filter(ImageFilter.GaussianBlur(7)).resize((W,H),Image.BICUBIC)
        r,o=ARKA[ad]; s=Image.blend(s,Image.new('RGB',(W,H),r),o); _c[k]=np.asarray(s)[...,::-1].copy()
        if ad=='gerilim':  # çizgi roman ışınları
            v=_c[k].copy()
            for i in range(0,360,15):
                a1,a2=math.radians(i),math.radians(i+7); cv2.fillPoly(v,[np.array([[540,1150],[540+2200*math.cos(a1),1150+2200*math.sin(a1)],[540+2200*math.cos(a2),1150+2200*math.sin(a2)]],int)],(150,190,245),cv2.LINE_AA)
            _c[k]=cv2.addWeighted(_c[k],.8,v,.2,0)
    return _c[k]
def tamsahne(ad):
    k='t'+ad
    if k not in _c: _c[k]=np.asarray(Image.open(f'{KAR}/{ad}.png').convert('RGB').resize((W,H),Image.LANCZOS))[...,::-1].copy(); _c[k]=cv2.warpAffine(_c[k],np.float32([[1,0,0],[0,1,170]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return _c[k]
def balon(metin,boy=88,gen=880,zemin=(255,255,255),renk=KOYU,kuyruk=None):
    while max(font('x',boy).getlength(x) for x in metin.split('\n'))>gen-90: boy-=2
    f=font('x',boy); s=metin.split('\n'); lh=int(boy*1.16); tw=max(f.getlength(x) for x in s); bw,bh=int(tw+84),lh*len(s)+52
    im=Image.new('RGBA',(bw+30,bh+90)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([14,18,bw+14,bh+18],42,fill=(40,25,15,110))
    d.rounded_rectangle([5,5,bw+5,bh+5],42,fill=zemin,outline=KOYU,width=7)
    if kuyruk is not None:
        kx=int(5+bw*kuyruk); d.polygon([(kx-32,bh),(kx+32,bh),(kx+(-26 if kuyruk<.5 else 26),bh+66)],fill=zemin); d.line([(kx-32,bh+2),(kx+(-26 if kuyruk<.5 else 26),bh+66),(kx+32,bh+2)],fill=KOYU,width=7,joint='curve')
    for i,x in enumerate(s): d.text((5+bw/2,30+i*lh+lh/2),x,font=f,fill=renk,anchor='mm')
    return rgba(im),bh
def serit(metin):
    b=60
    while font('x',b).getlength(metin)>960: b-=1
    f=font('x',b); s=[metin]; h=66*len(s)+44; im=Image.new('RGBA',(W+80,h+14)); d=ImageDraw.Draw(im); d.rectangle([0,8,W+80,h+14],fill=(60,10,5,110)); d.rectangle([0,0,W+80,h],fill=(179,38,30))
    for i,x in enumerate(s): d.text(((W+80)/2,22+33+i*66),x,font=f,fill='white',anchor='mm')
    return rgba(im),h
def telefon(menu,et):
    pw,ph=700,1130; im=Image.new('RGBA',(pw+40,ph+40)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([18,22,pw+18,ph+22],84,fill=(50,35,25,120)); d.rounded_rectangle([0,0,pw,ph],84,fill=(30,30,34)); d.rounded_rectangle([24,24,pw-24,ph-24],62,fill=(251,246,239)); d.rounded_rectangle([pw/2-70,40,pw/2+70,70],15,fill=(30,30,34))
    d.text((pw/2,122),'Ne Pişirelim?',font=font('x',62),fill=(31,106,64),anchor='mm'); d.text((pw/2,180),'Bu akşamın menüsü',font=font('m',38),fill=(122,107,95),anchor='mm')
    satir=[]
    for n,(i,ad) in enumerate(menu):
        c=Image.new('RGBA',(pw-84,270)); e=ImageDraw.Draw(c); e.rounded_rectangle([2,2,pw-87,266],32,fill='white',outline=(234,223,210),width=3)
        r=Image.open(f'{NP}/resim/{i}.webp').convert('RGB').resize((234,234),Image.LANCZOS); mm=Image.new('L',(234,234),0); ImageDraw.Draw(mm).rounded_rectangle([0,0,233,233],28,fill=255); c.paste(r,(18,17),mm)
        e.text((276,62),et[n],font=font('m',34),fill=(46,139,87),anchor='lm'); f=font('b',44)
        for k,x in enumerate(sar(ad,f,pw-84-296)[:3]): e.text((276,116+k*50),x,font=f,fill=KOYU,anchor='lm')
        satir.append(rgba(c))
    return rgba(im),satir
FREK={'rifat':118,'isil':245,'efe':380}
def hazirla(S):
    n=len(S['sahneler']); t0=0
    for i,s in enumerate(S['sahneler']):
        s['t0']=t0; t0+=s['sure']; s['son']=i==n-1
        yb=s.get('yazi_y',330 if s.get('ust') else 250)
        s['_yb']=yb
        if s.get('ust'): s['_ust']=serit(s['ust'])
        if s.get('yazi'): s['_yazi']=balon(s['yazi'],s.get('boy',92),kuyruk=s.get('kuyruk'),zemin=tuple(s.get('zemin',(255,255,255))))
        s['_alt']=[balon(a,b,940,z,r) for a,b,z,r in s.get('_altlar',[])]
        if s.get('telefon'): s['_tel']=telefon(S['menu'],S.get('etiket',['Çorba','Ana yemek','Tatlı']))
        if s['son']:
            s['_alt']=[balon('Ne Pişirelim? Bağlantı profilde',52,960,(31,106,64),(255,255,255)),balon(S.get('gonder','Bunu kocana at!'),64,960,(255,222,110),KOYU)]
    return t0
def ciz(s,t):
    tl=s['sure']
    k=(tamsahne(s['tam']) if s.get('tam') else arka(s.get('arka','mutfak'))).copy()
    ilk=s['t0']==0
    for j,(ad,xo,bo,*r) in enumerate(s.get('kim',[])):
        sp=poz(ad); h0=sp[1].shape[0]; g=1 if ilk else (t-.08*j)/.28; e=yay(g); sc=H*bo/h0
        x=W*xo+(0 if ilk else (1-ease(g))*(-420 if xo<.5 or (xo==.5 and s['i']%2) else 420)); hr=s.get('hareket','konus')
        # konuşan karakter zıplar gibi esner
        kon=j==s.get('konusan',0) and t<s.get('_kon',tl*.75)
        zy=abs(math.sin(t*13))*16 if kon else 0; aci=math.sin(t*6.5)*1.3 if kon else math.sin(t*2.2+j)*.5
        if s.get('salla') and j==s.get('konusan',0): x+=9*math.sin(t*55)
        ust=r[0] if r else 0
        sc*=1+.008*math.sin(t*5+j); tepe=H+60+ust-h0*sc
        if s.get('yazi') and not s['son'] or (s['son'] and bo>.6): tepe=max(tepe,s['_yb']+s['_yazi'][1]+(45 if s.get('kuyruk') is not None else 25))
        cy=tepe+h0*sc/2-zy
        bas(k,sp,x,cy,sc*(.9+.1*min(1.06,e)),1 if ilk else min(1,g*2),aci)
    if s.get('telefon'):
        (g,sat)=s['_tel']; e=yay(t/.32); oy=int((1-e)*900); cx,cy=560,905
        bas(k,g,cx,cy+oy)
        for n,c in enumerate(sat):
            u=(t-.28-.16*n)/.24
            if u>0: bas(k,c,cx-20,cy+oy-565+20+205+n*285+135,.7+.3*yay(u),min(1,u*2))
    if s.get('zum'):   # sert yakınlaşma
        z=1+s['zum']*ease(t/.18); M=cv2.getRotationMatrix2D((540,s.get('zum_y',1000)),0,z); k=cv2.warpAffine(k,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    if s.get('salla') and t<.35:
        a=(1-t/.35)*16; k=cv2.warpAffine(k,np.float32([[1,0,a*math.sin(t*90)],[0,1,a*math.cos(t*75)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    if s.get('ust'): sp,h=s['_ust']; bas(k,sp,540,205+h/2)
    if s.get('yazi'):
        sp,h=s['_yazi']; e=1 if ilk and t<.01 else yay((t+(.25 if ilk else 0))/.22); bas(k,sp,540,s['_yb']+sp[1].shape[0]/2,max(.3,.75+.25*e),1 if ilk else min(1,t/.08))
    if s['son']:
        y=s.get('alt_y',1300)
        for n,(sp,h) in enumerate(s['_alt']):
            u=(t-.25-.2*n)/.22
            if u>0: bas(k,sp,540,y+n*125+sp[1].shape[0]/2,(.7+.3*yay(u))*(1+(.02*math.sin(t*9) if n==1 else 0)),min(1,u*2))
    return k
def sesle(S,sure,yol):
    a=Ses(sure); bpm=S.get('bpm',118); v=60/bpm; K,HH,C=kick(),hat(),clap()
    bas_=S.get('bas',[130.8,0,196,0,174.6,0,196,164.8]); mel=[523,0,659,587,0,494,523,0]
    i=0
    while i*v/2<sure:
        t=i*v/2
        if i%4==0: a.ekle(K,t,.75)
        if i%4==2: a.ekle(C,t,.5)
        a.ekle(HH,t,.6 if i%2 else .35)
        f=bas_[i%8]
        if f: a.ekle(tel(f,.35,.4,.985),t,.55)
        g=mel[(i*3)%8]
        if g and i%2==0: a.ekle(tel(g,.3,.7,.98),t,.22)
        i+=1
    for s in S['sahneler']:
        t0=s['t0']
        if t0>0: a.ekle(vuv(),t0-.12,.9)
        if s.get('salla'): a.ekle(gum(),t0,.9)
        if s.get('efekt')=='boing': a.ekle(boing(),t0+.1,1.1)
        if s.get('telefon'):
            for n in range(3): a.ekle(zil([1046,1318,1568][n],.7),t0+.3+.16*n,1.1)
        elif s['son']:
            for n,f in enumerate((784,1046,1318,1568)): a.ekle(zil(f,.9),t0+.05+.08*n,.9)
        if s.get('kim') and s.get('yazi'):
            ad=s['kim'][s.get('konusan',0)][0].split('-')[0]; a.ekle(miril(FREK[ad],s['_kon']),t0+.12,1.0)
        if s.get('tam'): a.ekle(miril(FREK[s.get('ses','isil')],s['_kon']),t0+.1,1.0)
    a.yaz(yol,sure)
def yap(ad,S,cik,kare=False):
    for i,s in enumerate(S['sahneler']): s['i']=i; s['_kon']=min(s['sure']*.8,.25+.055*len(s.get('yazi','')))
    sure=hazirla(S)
    if kare:
        o=np.full((640,len(S['sahneler'])*364,3),255,np.uint8)
        for i,s in enumerate(S['sahneler']): o[:,i*364:i*364+360]=cv2.resize(ciz(s,s['sure']*.85 if i else 0),(360,640),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{cik}/{ad}.jpg',o); print(ad,round(sure,1)); return
    os.makedirs(f'{cik}/{ad}',exist_ok=True); w=f'{cik}/{ad}.wav'; sesle(S,sure,w)
    def kar():
        for s in S['sahneler']:
            for f in range(round(s['sure']*FPS)): yield ciz(s,f/FPS)
    yazdir(f'{cik}/{ad}/video.mp4',kar(),w); os.remove(w); print('tamam',ad,round(sure,1),flush=True)
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if x!='--kare']; D=json.load(open(A[0])); os.makedirs(A[1],exist_ok=True)
    for ad in (A[2:] or D): yap(ad,D[ad],A[1],'--kare' in sys.argv)
