"""Kuyruktaki zamanı gelmiş gönderileri paylaşır.
Her gönderi kuyruk/<ad>/ klasörüdür: meta.json + video.mp4
meta.json: {"zaman": "2026-12-23T11:00+03:00", "aciklama": "...", "kapak_ms": 0, "ai": true}
Kaydırmalı gönderi: {"tur": "CAROUSEL", ...} ve klasörde 01.jpg, 02.jpg ... (alfabetik sırayla)
Paylaşılanlar yayinlandi.json'a yazılır; aynı gönderi iki kez gitmez."""
import json, os, glob, datetime
from ig import reels_yukle, kaydirmali
HAM = "https://raw.githubusercontent.com/cepatolye/instagram-yayin/main/"

TR = datetime.timezone(datetime.timedelta(hours=3))
simdi = datetime.datetime.now(TR)
kayit = json.load(open("yayinlandi.json")) if os.path.exists("yayinlandi.json") else {}
hata = False
for meta in sorted(glob.glob("kuyruk/*/meta.json")):
    ad = os.path.basename(os.path.dirname(meta))
    if ad in kayit:
        continue
    m = json.load(open(meta))
    if datetime.datetime.fromisoformat(m["zaman"]) > simdi:
        continue
    # Birikme koruması: engel kalkınca eskiler peş peşe gitmesin. Günde 1 gönderi; 36 saati geçen atlanır (tarihi yenilenirse çıkar).
    if simdi - datetime.datetime.fromisoformat(m["zaman"]) > datetime.timedelta(hours=36):
        print("ATLANDI (tarihi geçti, meta.json zaman alanını yenile)", ad)
        continue
    if any(str(k.get("zaman", ""))[:10] == simdi.date().isoformat() for k in kayit.values()):
        print("BEKLİYOR (bugün zaten paylaşıldı)", ad)
        break
    klasor = os.path.dirname(meta)
    try:
        if m.get("tur") == "CAROUSEL":
            gorseller = m.get("gorseller") or sorted(os.path.basename(x) for x in glob.glob(f"{klasor}/*.jpg"))
            gid = kaydirmali([HAM + f"{klasor}/{g}" for g in gorseller], m["aciklama"], m.get("ai", False))
        else:
            vid = m.get("video", "video.mp4")
            gid = reels_yukle(os.path.join(klasor, vid), m["aciklama"], m.get("kapak_ms"), m.get("ai", False), url=HAM + f"{klasor}/{vid}")
        kayit[ad] = {"gonderi": gid, "zaman": simdi.isoformat(timespec="minutes")}
        print("PAYLAŞILDI", ad, gid)
    except Exception as e:
        hata = True
        print("HATA", ad, e)
        break
    json.dump(kayit, open("yayinlandi.json", "w"), ensure_ascii=False, indent=1)
if hata:
    raise SystemExit(1)
