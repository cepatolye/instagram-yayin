"""Uygulamadaki falcı SVG'lerini aynen PNG'ye çevirir (ağız kapalı/açık)."""
import re,json
from playwright.sync_api import sync_playwright
s=open('/home/claude/neyse-halin/index.html').read()
a=s.index('const _y = t =>'); b=s.index('function sahneSvg'); js=s[a:b]
O='/home/claude/vid/spr/'
S={}
sek={'kus':'<path d="M-14 0 Q-7 -8 0 0 Q7 -8 14 0 Q7 -4 0 3 Q-7 -4 -14 0Z"/>','balik':'<path d="M-14 0 Q-4 -9 8 0 Q-4 9 -14 0Z M8 0 L16 -6 L16 6Z"/><circle cx="-6" cy="-1.5" r="1.3" fill="#efe0c8"/>','yol':'<path d="M-16 6 Q-8 -6 0 2 Q8 10 16 -4" fill="none" stroke="#3a2010" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 5"/>','kalp':'<path d="M0 9 C-14 -1 -9 -12 0 -5 C9 -12 14 -1 0 9Z"/>','dag':'<path d="M-16 8 L-5 -8 L2 2 L7 -4 L16 8Z"/>',
 'tabak':'<ellipse cx="0" cy="9" rx="15" ry="3.4"/><ellipse cx="1" cy="4" rx="13" ry="3.2"/><ellipse cx="-1" cy="-1" rx="12" ry="3"/><ellipse cx="1" cy="-6" rx="10" ry="2.8"/>'}
for k,v in sek.items(): S['s_'+k]=(f'<svg viewBox="-20 -16 40 32" width="600" height="480"><g fill="#2a1408" stroke="#efe0c8" stroke-width=".6" paint-order="stroke">{v}</g></svg>',600,480)
S['fincan']=('''<svg viewBox="0 0 300 220" width="900" height="660"><ellipse cx="140" cy="196" rx="130" ry="18" fill="#e8dcc6"/><ellipse cx="140" cy="191" rx="118" ry="14" fill="#fffaf3"/><path d="M212 92 q58 -6 52 34 q-6 34 -66 34" fill="none" stroke="#fffaf3" stroke-width="15"/><path d="M56 70 Q58 188 140 190 Q222 188 224 70Z" fill="#fffaf3"/><path d="M61 104 Q140 128 219 104 L216 126 Q140 150 64 126Z" fill="#2b5d7a"/><g fill="#d9a066"><circle cx="84" cy="122" r="4"/><circle cx="112" cy="128" r="4"/><circle cx="140" cy="130" r="4"/><circle cx="168" cy="128" r="4"/><circle cx="196" cy="122" r="4"/></g><ellipse cx="140" cy="70" rx="84" ry="19" fill="#f6ebdc"/><ellipse cx="140" cy="71" rx="75" ry="14.5" fill="#3a2010"/><ellipse cx="128" cy="68" rx="40" ry="6" fill="#6b4128" opacity=".7"/></svg>''',900,660)
S['kart_arka']=('<svg viewBox="-23 -37 46 74" width="460" height="740"><rect x="-22" y="-36" width="44" height="72" rx="5" fill="#4a2a14" stroke="#d9a066" stroke-width="1.6"/><path d="M0 -24 L12 0 L0 24 L-12 0Z M0 -12 L6 0 L0 12 L-6 0Z" fill="none" stroke="#d9a066" stroke-width="1"/></svg>',460,740)
gl={'YILDIZ':'<path d="M0 -15 L4.4 -4.4 L15 -4.4 L6.3 2.5 L9.4 13.7 L0 7 L-9.4 13.7 L-6.3 2.5 L-15 -4.4 L-4.4 -4.4Z" fill="#d9a066"/>','AY':'<path d="M4 -14 A14 14 0 1 0 4 14 A16.5 16.5 0 0 1 4 -14Z" fill="#2b5d7a"/>',
'GÜNEŞ':'<circle r="8.5" fill="#d9a066"/>'+''.join(f'<path d="M0 -11.5 L0 -16" stroke="#d9a066" stroke-width="2.4" stroke-linecap="round" transform="rotate({i*45})"/>' for i in range(8)),
'GÜÇ':'<path d="M0 13 C-20 -2 -13 -17 0 -7 C13 -17 20 -2 0 13Z" fill="#b0465a"/><path d="M-9 0 h5 l3 -6 l4 11 l3 -5 h4" fill="none" stroke="#fffaf3" stroke-width="1.8"/>',
'DENGE':'<path d="M0 -14 V12 M-7 12 H7 M-13 -9 H13" stroke="#6b4e3a" stroke-width="2.2" fill="none"/><path d="M-19 2 Q-13 9 -7 2Z M7 2 Q13 9 19 2Z" fill="#d9a066"/><path d="M-13 -9 L-18 2 M-13 -9 L-8 2 M13 -9 L8 2 M13 -9 L18 2" stroke="#6b4e3a" stroke-width="1"/>',
'ERMİŞ':'<path d="M-5 -13 h10 l3 6 v14 l-3 5 h-10 l-3 -5 v-14Z" fill="#4b2e6b"/><circle cy="0" r="5" fill="#f3d68a"/><path d="M0 -17 v4" stroke="#4b2e6b" stroke-width="2"/>'}
for k,v in gl.items():
    S['k_'+k]=(f'<svg viewBox="-23 -37 46 74" width="460" height="740"><rect x="-22" y="-36" width="44" height="72" rx="5" fill="#f6ebdc" stroke="#b87333" stroke-width="1.6"/><rect x="-18.5" y="-32.5" width="37" height="65" rx="3" fill="none" stroke="#b87333" stroke-width=".7"/><g transform="translate(0 -5)">{v}</g><text y="26" text-anchor="middle" font-size="6.6" font-family="NB" fill="#8c4f1c">{k}</text></svg>',460,740)
el='<path d="M60 102 Q56 150 70 200 L138 200 Q150 152 146 102 Z"/>'+''.join(f'<rect x="{x}" y="{y}" width="18" height="{108-y}" rx="9"/>' for x,y in [(64,40),(85,28),(106,31),(127,44)])+'<path d="M64 156 Q42 146 34 118 Q31 104 41 102 Q50 102 54 116 Q58 128 64 130Z"/>'
S['el']=(f'<svg viewBox="26 22 130 180" width="780" height="1080"><g fill="#f2c9a0" stroke="#d9a066" stroke-width="1.2">{el}</g><g fill="none" stroke="#a0603a" stroke-width="1.6" stroke-linecap="round" opacity=".6"><path d="M80 118 L79 178"/><path d="M80 118 L103 158"/><path d="M103 158 L128 118"/><path d="M128 118 L130 176"/></g><rect x="62" y="187" width="84" height="15" rx="4" fill="#3d5a4c" stroke="#d9a066" stroke-width="1"/></svg>',780,1080)
for i,(k,c) in enumerate({'kalp1':'#e8577a','kalp2':'#f3a3b8'}.items()): S[k]=(f'<svg viewBox="-24 -20 48 42" width="720" height="630"><path d="M0 17 C-30 -2 -15 -25 0 -8.5 C15 -25 30 -2 0 17Z" fill="{c}" stroke="#ffe6ec" stroke-width="1"/></svg>',720,630)
S['ay']=('<svg viewBox="0 0 100 100" width="400" height="400"><path d="M62 10 A42 42 0 1 0 90 66 A34 34 0 0 1 62 10Z" fill="#f3d68a"/></svg>',400,400)
S['damla']=('<svg viewBox="-12 -14 24 26" width="240" height="260"><path d="M0 -12 Q10 2 0 10 Q-10 2 0 -12Z" fill="#9fd0ea"/></svg>',240,260)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':1200})
    def cek(ad,svg,w,h):
        g.set_content(f"<style>@font-face{{font-family:NB;src:url(data:font/ttf;base64,{F})}}body{{margin:0;background:transparent}}svg{{display:block}}</style><div id=x style='width:{w}px;height:{h}px'>{svg}</div>"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(60)
        g.locator('#x').screenshot(path=O+ad+'.png',omit_background=True)
    import base64; F=base64.b64encode(open('/home/claude/vid/font/package/Nunito_900Black.ttf','rb').read()).decode()
    g.set_content('<div></div>'); g.add_script_tag(content=js+";window.PR=PORTRE;window.pf=portre;window.AG=AGIZ")
    P=g.evaluate("Object.fromEntries(Object.keys(PR).map(k=>[k,[pf(k,false),pf(k,true),AG[k]]]))")
    for k,(x,y,z) in P.items():
        cek('p_'+k+'0',x.replace('<svg ','<svg width="900" height="900" '),900,900); cek('p_'+k+'2',y.replace('<svg ','<svg width="900" height="900" '),900,900); cek('p_'+k+'1',y.replace('rx="3.8" ry="3"','rx="3" ry="1.5"').replace('<svg ','<svg width="900" height="900" '),900,900)
    for k,(v,w,h) in S.items(): cek(k,v,w,h)
    b.close()
