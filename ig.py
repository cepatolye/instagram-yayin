"""Instagram Graph API yardımcıları (sistem kullanıcısı anahtarı, graph.facebook.com)."""
import json, os, time, urllib.request, urllib.parse, urllib.error

SURUM = "v24.0"
TOKEN = os.environ["IG_TOKEN"].strip()
IG_ID = os.environ.get("IG_ID", "17841480877639396")
API = f"https://graph.facebook.com/{SURUM}"


def istek(yol, veri=None, yontem=None, taban=API, basliklar=None, govde=None):
    url = yol if yol.startswith("http") else f"{taban}/{yol.lstrip('/')}"
    h = {"Authorization": f"Bearer {TOKEN}"}
    h.update(basliklar or {})
    if govde is None and veri is not None:
        govde = urllib.parse.urlencode(veri).encode()
        yontem = yontem or "POST"
    r = urllib.request.Request(url, data=govde, headers=h, method=yontem or ("POST" if govde else "GET"))
    try:
        with urllib.request.urlopen(r, timeout=300) as y:
            return json.loads(y.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        metin = e.read().decode()[:800]
        raise RuntimeError(f"HTTP {e.code} {url.split('?')[0]}: {metin}") from None


def al(yol, **p):
    return istek(yol + ("?" + urllib.parse.urlencode(p) if p else ""))


def reels_yukle(video, aciklama, kapak_ms=None, ai=False, akisa=True, url=None):
    """Reels'i sunucuya doğrudan yükler (herkese açık bağlantı gerekmez), yayınlar ve gönderi kimliğini döner.
    Doğrudan yükleme (rupload) hata verirse ve url verildiyse herkese açık bağlantıdan (video_url) dener."""
    p = {"media_type": "REELS", "caption": aciklama, "share_to_feed": "true" if akisa else "false"}
    if kapak_ms is not None:
        p["thumb_offset"] = str(int(kapak_ms))
    if ai:
        p["is_ai_generated"] = "true"
    try:
        cid = istek(f"{IG_ID}/media", dict(p, upload_type="resumable"))["id"]
        veri = open(video, "rb").read()
        istek(f"https://rupload.facebook.com/ig-api-upload/{SURUM}/{cid}", govde=veri, yontem="POST",
              basliklar={"Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(len(veri))})
    except RuntimeError as e:
        if not url:
            raise
        print("rupload başarısız, video_url ile deneniyor:", e)
        cid = istek(f"{IG_ID}/media", dict(p, video_url=url))["id"]
    for _ in range(60):  # en çok ~10 dk işleme bekle
        d = al(cid, fields="status_code,status")
        if d.get("status_code") == "FINISHED":
            break
        if d.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Video işlenemedi: {d}")
        time.sleep(10)
    else:
        raise RuntimeError("Video işleme zaman aşımı")
    return istek(f"{IG_ID}/media_publish", {"creation_id": cid})["id"]


def bekle(cid):
    for _ in range(60):
        d = al(cid, fields="status_code,status")
        if d.get("status_code") == "FINISHED":
            return
        if d.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Kap işlenemedi: {d}")
        time.sleep(5)
    raise RuntimeError("Kap işleme zaman aşımı")


def kaydirmali(gorsel_url, aciklama, ai=False):
    """Herkese açık JPEG bağlantılarından (2-20 görsel) kaydırmalı gönderi paylaşır."""
    cocuk = []
    for u in gorsel_url:
        p = {"image_url": u, "is_carousel_item": "true"}  # yapay zekâ etiketi sadece kapsayıcıya konur
        cocuk.append(istek(f"{IG_ID}/media", p)["id"])
    for c in cocuk:
        bekle(c)
    p = {"media_type": "CAROUSEL", "children": ",".join(cocuk), "caption": aciklama}
    if ai:
        p["is_ai_generated"] = "true"
    cid = istek(f"{IG_ID}/media", p)["id"]
    bekle(cid)
    return istek(f"{IG_ID}/media_publish", {"creation_id": cid})["id"]
