"""Kuyruktaki zamanı gelmiş gönderileri paylaşır.
Her gönderi kuyruk/<ad>/ klasörüdür: meta.json + video.mp4
meta.json: {"zaman": "2026-12-23T11:00+03:00", "aciklama": "...", "kapak_ms": 0, "ai": true}
Paylaşılanlar yayinlandi.json'a yazılır; aynı gönderi iki kez gitmez."""
import json, os, glob, datetime
from ig import reels_yukle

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
    video = os.path.join(os.path.dirname(meta), m.get("video", "video.mp4"))
    try:
        gid = reels_yukle(video, m["aciklama"], m.get("kapak_ms"), m.get("ai", False))
        kayit[ad] = {"gonderi": gid, "zaman": simdi.isoformat(timespec="minutes")}
        print("PAYLAŞILDI", ad, gid)
    except Exception as e:
        hata = True
        print("HATA", ad, e)
    json.dump(kayit, open("yayinlandi.json", "w"), ensure_ascii=False, indent=1)
if hata:
    raise SystemExit(1)
