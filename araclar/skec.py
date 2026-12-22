"""Aile skeci Reels üretici. Kullanım: python3 skec.py <senaryo.json> <cikti_klasor>
senaryo: {"sahneler":[{"sure":2.2,"kim":[["rifat-telefon",x_orani,boy_orani,"sol|sag"]],"yazi":"...","ust":"...","telefon":true|false}],
          "menu":[id,id,id]}"""
import json, sys, os, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

W, H, FPS = 1080, 1920, 30
KAR = "/home/claude/instagram-yayin/karakterler"
NP = "/home/claude/ne-pisirelim"
FD = "/tmp/claude-0/f/e/package/"  # Nunito TTF: npm pack @expo-google-fonts/nunito@0.2.3
F = lambda w, s: ImageFont.truetype(FD + {"x": "Nunito_900Black.ttf", "b": "Nunito_800ExtraBold.ttf", "m": "Nunito_700Bold.ttf"}[w], s)
CACHE = "/home/claude/reels/kesik"
os.makedirs(CACHE, exist_ok=True)

def kesik(ad):
    p = f"{CACHE}/{ad}.png"
    if os.path.exists(p):
        return Image.open(p)
    ham = Image.open(f"{KAR}/{ad}.png")
    if ham.mode == "RGBA" and ham.getextrema()[3][0] == 0:  # hazir seffaf poz: yeniden kesme
        out = ham.crop(ham.getchannel("A").getbbox())
        out.save(p)
        return out
    im = np.asarray(Image.open(f"{KAR}/{ad}.png").convert("RGB")).astype(int)
    d = np.abs(im - np.array([243, 233, 220])).sum(2)
    yakin = d < 28
    lab, _ = ndimage.label(yakin)
    kenar = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    zemin = np.isin(lab, list(kenar))
    a = (~zemin).astype(np.uint8) * 255
    a = np.asarray(Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)))
    rgba = np.dstack([im.astype(np.uint8), a])
    out = Image.fromarray(rgba, "RGBA")
    out = out.crop(out.getbbox())
    out.save(p)
    return out

_arka = None
def arka():
    global _arka
    if _arka is None:
        s = Image.open(f"{KAR}/sahne-mutfak-ikili.png").convert("RGB").resize((W, H))
        s = s.filter(ImageFilter.GaussianBlur(28))
        s = Image.blend(s, Image.new("RGB", (W, H), (243, 233, 220)), 0.45)
        _arka = s
    return _arka.copy()

def sar(metin, font, gen):
    satirlar = []
    for par in metin.split("\n"):
        kel, cur = par.split(" "), ""
        for k in kel:
            t = (cur + " " + k).strip()
            if font.getlength(t) <= gen:
                cur = t
            else:
                satirlar.append(cur); cur = k
        satirlar.append(cur)
    return satirlar

def kutu(img, metin, y, boy=88, renk=(43, 33, 27), zemin=(255, 255, 255), gen=900, kuyruk=None, olcek=1.0):
    if not metin:
        return
    f = F("x", int(boy * olcek))
    sat = sar(metin, f, gen)
    lh = int(boy * olcek * 1.18)
    tw = max(f.getlength(s) for s in sat)
    bw, bh = tw + 80, lh * len(sat) + 50
    x0 = (W - bw) / 2
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0 + 8, y + 10, x0 + bw + 8, y + bh + 10], 40, fill=(0, 0, 0, 60) if img.mode == "RGBA" else (200, 185, 170))
    d.rounded_rectangle([x0, y, x0 + bw, y + bh], 40, fill=zemin, outline=(43, 33, 27), width=6)
    if kuyruk is not None:
        kx = kuyruk
        d.polygon([(kx - 30, y + bh - 3), (kx + 30, y + bh - 3), (kx + 5, y + bh + 55)], fill=zemin, outline=(43, 33, 27))
        d.line([(kx - 27, y + bh - 3), (kx + 27, y + bh - 3)], fill=zemin, width=8)
    for i, s in enumerate(sat):
        d.text((W / 2, y + 25 + i * lh + lh / 2), s, font=f, fill=renk, anchor="mm")
    return y + bh

def ust_serit(img, metin):
    if not metin:
        return
    d = ImageDraw.Draw(img)
    f = F("x", 64)
    sat = sar(metin, f, 960)
    h = 70 * len(sat) + 50
    d.rectangle([0, 150, W, 150 + h], fill=(179, 38, 30))
    for i, s in enumerate(sat):
        d.text((W / 2, 150 + 25 + 35 + i * 70), s, font=f, fill="white", anchor="mm")

def yemek_resmi(i, boy):
    im = Image.open(f"{NP}/resim/{i}.webp").convert("RGB").resize((boy, boy))
    m = Image.new("L", (boy, boy), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, boy, boy], 28, fill=255)
    return im, m

def telefon(img, menu, Y, t):
    """t: 0..1 giriş ilerlemesi"""
    pw, ph = 640, 1180
    x0 = (W - pw) // 2
    y0 = int(Y + (1 - ease(t)) * 900)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0 + 14, y0 + 18, x0 + pw + 14, y0 + ph + 18], 80, fill=(120, 100, 85))
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 80, fill=(30, 30, 34))
    sx, sy, sw, sh = x0 + 26, y0 + 26, pw - 52, ph - 52
    d.rounded_rectangle([sx, sy, sx + sw, sy + sh], 58, fill=(251, 246, 239))
    d.rounded_rectangle([x0 + pw / 2 - 70, y0 + 40, x0 + pw / 2 + 70, y0 + 72], 16, fill=(30, 30, 34))
    d.text((x0 + pw / 2, sy + 110), "Ne Pişirelim?", font=F("x", 58), fill=(31, 106, 64), anchor="mm")
    d.text((x0 + pw / 2, sy + 168), "Bu akşamın menüsü", font=F("m", 36), fill=(122, 107, 95), anchor="mm")
    etiket = ["Çorba", "Ana yemek", "Tatlı"]
    for n, (iid, ad) in enumerate(menu):
        cy = sy + 220 + n * 290
        d.rounded_rectangle([sx + 24, cy, sx + sw - 24, cy + 265], 30, fill="white", outline=(234, 223, 210), width=3)
        r, m = yemek_resmi(iid, 225)
        img.paste(r, (int(sx + 44), int(cy + 20)), m)
        tx = sx + 290
        d.text((tx, cy + 70), etiket[n], font=F("m", 30), fill=(46, 139, 87), anchor="lm")
        f = F("b", 38)
        sat = sar(ad, f, sw - 350)
        for k, s in enumerate(sat[:3]):
            d.text((tx, cy + 120 + k * 46), s, font=f, fill=(43, 33, 27), anchor="lm")

def ease(t):
    t = max(0, min(1, t))
    return 1 - (1 - t) ** 3

def kare(sahne, menu, t, tl):
    """t: sahne içi saniye, tl: sahne süresi"""
    img = arka().convert("RGBA")
    kims = sahne.get("kim", [])
    for j, (ad, xo, bo, *_) in enumerate(kims):
        c = kesik(ad)
        hedef_h = int(H * bo)
        giris = ease((t - 0.12 * j) / 0.35) if sahne.get("pop", True) else 1
        s = hedef_h / c.height * (0.85 + 0.15 * giris)
        nefes = 1 + 0.012 * math.sin(t * 5 + j)
        cw, chh = int(c.width * s), int(c.height * s * nefes)
        ci = c.resize((cw, chh), Image.LANCZOS)
        if giris < 1:
            a = ci.getchannel("A").point(lambda v: int(v * giris))
            ci.putalpha(a)
        x = int(W * xo - cw / 2)
        if sahne.get("sallan") and j == sahne.get("sallan_kim", 0):
            x += int(10 * math.sin(t * 40))
        img.alpha_composite(ci, (x, H - chh - 40 + sahne.get("y", 0)))
    if sahne.get("telefon"):
        telefon(img, menu, 330, t / 0.5)
    ust_serit(img, sahne.get("ust"))
    yo = sahne.get("yazi_y", 340 if sahne.get("ust") else 230)
    pop = 0.9 + 0.1 * ease(t / 0.2)
    son = kutu(img, sahne.get("yazi"), yo, boy=sahne.get("boy", 84), kuyruk=sahne.get("kuyruk"), olcek=pop)
    if sahne.get("alt"):
        kutu(img, sahne["alt"], sahne.get("alt_y", 1540), boy=sahne.get("alt_boy", 58), zemin=(31, 106, 64), renk=(255, 255, 255))
    if sahne.get("alt2"):
        kutu(img, sahne["alt2"], sahne.get("alt2_y", 1740), boy=46, zemin=(255, 236, 160), gen=980)
    return img.convert("RGB")

def ses(sahneler, yol, sure):
    # basit ritim: davul (kick), tıkırtı (hi-hat), sahne geçişlerinde zil
    bpm = 112; vur = 60 / bpm
    parca = []
    n = int(sure / vur) + 1
    kick = "aevalsrc='0.9*sin(2*PI*(55+90*exp(-t*28))*t)*exp(-t*9)':d=0.35"
    hat = "anoisesrc=d=0.06:c=white:a=0.25,highpass=f=7000"
    zil = "aevalsrc='0.35*(sin(2*PI*1568*t)+0.6*sin(2*PI*2093*t))*exp(-t*5)':d=0.9"
    girdi, fil, eti = [], [], []
    k = 0
    def ekle(src, ms):
        nonlocal k
        girdi.extend(["-f", "lavfi", "-i", src])
        fil.append(f"[{k}]adelay={int(ms)}|{int(ms)},aformat=channel_layouts=stereo[a{k}]")
        eti.append(f"[a{k}]"); k += 1
    for i in range(n):
        if i % 2 == 0: ekle(kick, i * vur * 1000)
        ekle(hat, (i + 0.5) * vur * 1000)
    t = 0
    for s in sahneler[:-1]:
        t += s["sure"]; ekle(zil, t * 1000 - 50)
    ekle(zil.replace("1568", "2093").replace("2093*t", "2637*t"), (sure - 1.4) * 1000)
    fil.append("".join(eti) + f"amix=inputs={k}:normalize=0,volume=0.8,atrim=0:{sure},afade=t=out:st={sure-0.4}:d=0.4[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *girdi, "-filter_complex", ";".join(fil), "-map", "[o]", "-ar", "44100", "-c:a", "aac", "-b:a", "128k", yol], check=True)

def uret(senaryo, cikti):
    S = json.load(open(senaryo))
    menu = S["menu"]
    sah = S["sahneler"]
    sure = sum(s["sure"] for s in sah)
    os.makedirs(cikti, exist_ok=True)
    kd = cikti + "/kareler"; os.makedirs(kd, exist_ok=True)
    i = 0
    for s in sah:
        for f in range(int(round(s["sure"] * FPS))):
            kare(s, menu, f / FPS, s["sure"]).save(f"{kd}/{i:04d}.jpg", quality=92); i += 1
    ses(sah, cikti + "/ses.m4a", i / FPS)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{kd}/%04d.jpg", "-i", cikti + "/ses.m4a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "copy", "-shortest", "-movflags", "+faststart", cikti + "/video.mp4"], check=True)
    print("tamam", cikti, i / FPS, "sn")

if __name__ == "__main__":
    uret(sys.argv[1], sys.argv[2])
