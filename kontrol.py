"""Anahtarı ve hesabı doğrular; son gönderilerin istatistiklerini rapor/ klasörüne yazar."""
import json, datetime, os
from ig import al, IG_ID

cikti = {"zaman": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).isoformat(timespec="minutes")}
try:
    cikti["ben"] = al("me", fields="id,name")
except Exception as e:
    cikti["ben"] = str(e)
cikti["hesap"] = al(IG_ID, fields="id,username,followers_count,follows_count,media_count")
try:
    cikti["yayin_siniri"] = al(f"{IG_ID}/content_publishing_limit", fields="config,quota_usage")
except Exception as e:
    cikti["yayin_siniri"] = str(e)
medya = al(f"{IG_ID}/media", fields="id,caption,media_type,media_product_type,timestamp,like_count,comments_count,permalink", limit=25).get("data", [])
for m in medya:
    try:
        ins = al(f"{m['id']}/insights", metric="views,reach,saved,shares,likes,comments,total_interactions")
        m["istatistik"] = {x["name"]: x["values"][0]["value"] for x in ins.get("data", [])}
    except Exception as e:
        m["istatistik"] = str(e)[:300]
    m["caption"] = (m.get("caption") or "")[:120]
cikti["gonderiler"] = medya
try:
    cikti["hesap_istatistik"] = al(f"{IG_ID}/insights", metric="reach,profile_views,website_clicks,accounts_engaged", period="day", metric_type="total_value")
except Exception as e:
    cikti["hesap_istatistik"] = str(e)[:300]
gun = cikti["zaman"][:10]
os.makedirs("rapor", exist_ok=True)
print(json.dumps(cikti, ensure_ascii=False, indent=1)[:6000])
json.dump(cikti, open(f"rapor/{gun}.json", "w"), ensure_ascii=False, indent=1)
