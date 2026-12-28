# Notlar (yönetici defteri)

## KURAL (Kemal, 22 Ara): Her şey Türkçe. Oturumun kapanış yazısı dahil, hiçbir yere İngilizce yazma.
## KURAL (Kemal, 22 Ara): Kemal'e "abi" deme, adıyla hitap et: "Kemal".

## 21 Aralık 2026 — başlangıç
- Gönderiler: "Kocanı kurtar" (Işıl–Rıfat çizgi skeç, Reels, 27 sn): 1.275 izlenme, 5 beğeni, 0 paylaşım/kayıt, 2 takip. "Fark etmez" ve tanıtım Reels'i: ~120. İlk tek kare gönderi: 4 izlenme.
- İzleyicilerin yarısı ilk 3 sn'de geçiyor; kalan ~%30 sonuna kadar izliyor. Erişimin %67'si Reels sekmesi, %33'ü Keşfet (takipçi değil).
- KARAR (Kemal): SADECE REELS. "Kaydırmalı için epey takipçi lazım": kaydırmalı/tek kare takipçi akışına gider, Reels takipçi olmayanlara ulaşır. Takipçi 1.000 olana kadar kaydırmalı yok.
- 21 Aralık 19:19: "7 akşam 7 menü" kaydırmalı paylaşıldı (https://www.instagram.com/p/DhN5HLwDYZz/). Kaydetme oranını ölçmek için tek kaydırmalı deneme. Reels'le kıyasla.
- Sorun: yayin.yml saatlik zamanlayıcısı ilk gün hiç çalışmadı; elle tetiklendi. Takip et.
- Instagram kuralı: kaydırmalıda is_ai_generated yalnız kapsayıcıda (öğelerde hata 2207100).
- BEKLEYEN FİKİR (Kemal "şimdilik dursun, sonra hatırlat", 21 Ara): "Yorumlara MENÜ yaz, haftalık menüyü DM'den atayım" — yorum→otomatik DM (Meta mesajlaşma izni gerekir, ücretsiz). Takipçi ~200'ü geçince ya da 5 Ocak 2027'den sonra Kemal'e TEK SATIR hatırlat, bir kez.
- KARAKTERLER: Işıl/Rıfat/Efe pozları karakterler/ klasöründe. Reels'lerde bu aile kullanılacak (Kemal: "jön ve aktristimizi kullan"). Pozlar 2x2 sayfa halinde gelebilir; hücrelere bölüp krem zemini (#F3E9DC) ayıklayarak kullan.

## 22 Aralık 2026 — Kemal kararları
- Paylaşım saati 12:00 TR (akşam yemeği kararı öğlen verilir; 19:00 geç kalıyor). Görev her sabah 10:41de hazırlar.
- Sayfa tamamen Claudeda; Kemal sadece izler/eleştirir, onay için bir şey gönderilmez.
- Rekor: Kocanı kurtar 1.284 izlenme (aile skeci). Yazılı kart Reels 66-123, kaydırmalı 7. Ana format aile skeçleri; pozlar karakterler/ klasöründe.

## 22 Aralık 2026 sabah (10:41 çalışması)
- Rapor (04:49): takipçi 4. Kocanı kurtar (gazete/telefon skeci) 1.285 izlenme / 1.195 erişim, 7 beğeni, 0 kayıt/paylaşım. Fark etmez 5 cevap (yazılı kart) 91 izlenme. 7 akşam kaydırmalı 7 izlenme, 0 kayıt → kaydırmalı denemesi kapandı, sonuç: Reels'in ~1/180'i. Toplantı skeci 120, tanıtım 123.
- Çıkarım: aile skeci yazılı karttan ~10x. Paylaşım ve kayıt hâlâ 0 → sıradaki dert paylaşım. İzlenme başına takip ~2/1.285. İlk 3 sn kalma verisi raporda yok (API vermiyor); kontrol.py'ye ig_reels_avg_watch_time / ig_reels_video_view_total_time eklenebilir mi bak.
- Kuyruğa kondu (hepsi 11,7 sn, 5 sahne, ses ffmpeg ritim+zil, ai:true, kapak 0. kare): 22 Ara "Efe aç" (Tarhana+Kapuska+Kabak tatlısı), 23 Ara "Telefona gizli bakış" (Düğün çorbası+Hamsi tava+Ayva tatlısı), 24 Ara "Yemekler benden" (Patates çorbası+Karnabahar graten+Fırında tarçınlı elma).
- Üretim: araclar/skec.py + senaryo json'ları. Pozlar #F3E9DC zeminden kenar-dolgu ile kesiliyor, arka plan bulanık mutfak sahnesi. Yeni skeç = yeni json.
- Kullanılan yemekler (2 hafta tekrar yok): yukarıdakiler + 21 Ara listeleri.
- Zamanlayıcı: son 24 saatte yayin.yml schedule ile yalnız 2 kez koştu (00:59, 06:15 TR). Cron'u 7,22,37,52'ye çektim (15 dk). 12:15'te kendime kontrol görevi kurdum.
- SONRAKİ DENEME: paylaşım için son karede "etiketle/gönder" daha büyük; 25 Ara'dan itibaren 8-9 sn'lik daha kısa sürüm (4 sahne) dene, Efe aç ile kıyasla. "Market faciası" için abur cubur pozu yok; Canva ile 1 poz denenebilir.

## 22 Aralık 12:15 kontrolü
- 12:00 Reels (Efe aç) zamanında çıkmadı: 15 dk'lık cron (7,22,37,52) 03:15 UTC'den beri HİÇ schedule olayıyla koşmadı. GitHub zamanlayıcısı bu depoda güvenilmez → her sabah çalışmasında 12:15 elle tetikleme görevi kurmaya devam et.
- Elle tetiklemede rupload (doğrudan yükleme) "ProcessingFailedError" verdi (yeniden kodlama düzeltmedi). ig.py'ye yedek eklendi: rupload hata verirse raw.githubusercontent video_url ile yükler. Bu yolla 12:20'de paylaşıldı (18096590597240674).
- Kuyruktaki 23-24 Ara videoları 48 kHz, sabit 11,5 sn olarak yeniden kodlandı.

## 22 Aralık öğleden sonra: yeni pozlar (Google Flow, ücretsiz)
- Eklendi: isil-liste, isil-eyvah, isil-poset, isil-goz-kirpma (şeffaf zeminli PNG; skec.py artık hazır şeffaf pozu yeniden kesmiyor), sahne-market (Işıl solda), sahne-market-2 (Rıfat solda).
- "Market faciası" için abur cubur sahnesi artık var. sahne-market tercih edilsin; 2'de raftaki paketler gerçek markayı andırıyor, kullanılacaksa raflar bulanıklaştırılsın.
- Eski Rıfat pozlarında (dusunuyor, korkmus, yalvaran, yiyor, telefon) kesimde delinen sağ gömlek kolu ONARILDI; artık şeffaf PNG. /home/claude/reels/kesik önbelleği varsa sil.
- Yeni Rıfat pozu istenirken referans-rifat.jpg yüklenir, yeşil zemin + dikey 9:16. 22 Ara'da yatay gelen ilk yeşil sayfalar benzemediği ve küçük olduğu için kullanılmadı.
- Eklendi: rifat-sus (parmak ucunda kaçıyor, "sus"). Yeşil zeminli yeni pozlar araclar/yesil.py ile kesilir: python3 araclar/yesil.py girdi.jpg cikti-adi
- Flow püf noktası: referans projeye değil istem kutusuna + ile eklenmeli (küçük resim kutuda görünmeli), 9:16, tek poz.
- Eklendi: rifat-araba (yandan), rifat-araba-on (önden), rifat-cips (yana bakıyor), rifat-cips-2 (bize bakıyor). Kaynakları küçük (756 px yükseklik); tam boy yakın çekim yerine orta boyda kullan.
- KALAN: rifat-tava (yanık tava, bej önlük). Flow günlük hakkı 22 Ara 15:37'de doldu. Sonra "Market faciası" skeci hazırlanacak: sahne-market + rifat-araba + rifat-cips + isil-liste/isil-eyvah.

## 22 Aralık 18:43: Meta API ENGELİ
- Kontrol iş akışı: HTTP 400 "API access blocked" (code 200, subcode 5258005). 12:20'deki paylaşım çalışmıştı; engel 12:20-18:43 arasında başladı. Sebep bilinmiyor.
- Kaynaklara göre bu, uygulamanın tüm çağrılarını kesen bir engel (izin eksiği değil); geliştirici hesabı onayı isteyebilir. Kemal developers.facebook.com'dan bakacak.
- Engel kalkana kadar API'yi tekrar tekrar deneme, elle tetikleme. 23 Ara çalışmasında ÖNCE bunu kontrol et (tek deneme); sürüyorsa Kemal'e bildir.

## 22 Aralık 19:10: Doğrulama telefondan yapılamadı
- Facebook kimlik doğrulaması istiyor ("bu cihazda desteklenmiyor"); engelin sebebi büyük ihtimalle bu (kanıtlanmadı). Kemal resmi Facebook uygulamasından ya da bilgisayardan yapacak.
- Kemal "oldu" demeden API'yi deneme. 23 Ara 12:00'ye kadar çözülmezse gönderiyi Kemal elle yükleyebilir; yüklerse 2026-12-23-1200-telefona-gizli-bakis'i yayinlandi.json'a "elle" diye yaz (çift paylaşım olmasın).

## 22 Aralık 20:10: "Efe aç" sonuçları (Instagram uygulamasından, yayından ~8 saat sonra)
- 1.379 görüntüleme (yeni rekor; Kocanı kurtar 1.285), 1.152 kişi, ort. izlenme 5 sn, geçme oranı %41,6 (tipikten iyi), 4 beğeni, 1 paylaşım, 1 kayıt, 0 takip, 0 yorum.
- Tutunma: ~4. saniyede yarısı kalıyor, sona ~%13. Kaynak: Reels %73,6, Keşfet %26,1.
- İzlenme ilk ~3 saatte geldi, sonra düz çizgi.
- SONRAKİ DENEME (23 Ara sabahı, 12:00'den önce): "Telefona gizli bakış"ı 11,5 sn'den ~8-9 sn'ye indir (araclar/telefon.json: sahneleri kısalt, menü ekranı daha erken gelsin). Takip için son karede "Her gün yeni menü: takip et" yazısı dene.

## 23 Aralık 08:30: 10 günlük stok (Kemal: "her iki sayfa için de videolar üretip stoğa al")
- Kuyruğa 25 Aralık - 3 Ocak arası her gün 12:00 için 10 aile skeci kondu (9-9,4 sn, 5 sahne). Bu günler için yeni video üretme; sonuçlara göre 4 Ocak sonrasını hazırla.
- Yeni üretim aracı: araclar/aile.py + araclar/motor.py (10 video birkaç dakikada). Senaryo örneği: araclar/senaryolar-2026-12-25.json. Önizleme: python3 aile.py senaryo.json cikti --kare. Fontlar: npm pack @expo-google-fonts/nunito@0.2.3 ve @expo-google-fonts/lora (yolu NUNITO ortam değişkeni). Çıkan sesi +4,5 dB aç (alimiter ile), hedef -14 LUFS.
- DEĞİŞENLER: "Kocana at" yazısı yukarı alındı (y 1300-1540). Eskilerde y 1640'taydı; orada Instagram açıklaması üstüne biniyor olabilir, 0 paylaşımın bir sebebi bu olabilir (kanıtlanmadı). Karakterler konuşurken hareket ediyor ve mırıldanıyor, sahne geçişlerinde efekt sesi var. Her skecin gönderme çağrısı farklı.
- ÖLÇ: "Efe aç" (11,5 sn) ile yenilerin ort. izlenme süresi, sona kalma ve paylaşım sayısı.
- yayin.py: günde en çok 1 gönderi, hata olursa o turda durur, 36 saati geçen gönderi atlanır. Engel uzarsa kaçanların "zaman" alanını ileri al (yılbaşı ve 1 Ocak skeçleri güne özel, onları kaydırma).
- Kullanılan yemekler listesine senaryolar-2026-12-25.json içindeki 30 yemek eklendi (2 hafta tekrar yok).
- NEYSE HALİN: 7 falcı videosu üretildi, bu depoya KONMADI ve paylaşılmadı (fal Reels'leri avukat görüşü beklediği için duruyor). Araç: araclar/fal.py + araclar/sprite.py.

## 23 Aralık 12:40 çalışması
- Meta API engeli KALKMIŞ. 23:56'daki gece kontrolü hâlâ "API access blocked" vermişti; 12:40'ta tek deneme olarak Yayın elle tetiklendi → "Telefona gizli bakış" 12:41'de paylaşıldı (18212730454334220, https://www.instagram.com/reel/DhSVFvhT0jq/). Kontrol de elle koştu, rapor/2026-12-23.json yazıldı.
- Zamanlayıcı yine güvenilmez: yayin.yml son 24 saatte schedule ile 3 kez koştu (23:54, 04:14, 10:20 TR); 12:00 civarında hiç koşmadı. Sabah çalışması 12:00'den sonra denk gelirse doğrudan elle tetikle.
- Sayılar (rapor 12:42): takipçi 4 (değişmedi). Efe aç 1.382 izlenme / 1.181 erişim, 4 beğeni, 1 kayıt, 1 paylaşım (ilk paylaşım ve kayıt). Kocanı kurtar 1.286. Fark etmez 106. Kaydırmalı 11.
- Kıyas: iki aile skeci ~1.300 tavanında; erişim ilk 3 saatte bitiyor, takip 0-2. İzlenme başına takip ≈ 0. Sorun artık izlenme değil, profile geçiş/takip. 
- SONRAKİ DENEME: 24 Ara (11,5 sn) ile 25 Ara (9,3 sn, "Kocana at" yukarıda) kıyasla: ort. izlenme süresi, paylaşım. Takip için son karede "Her gün yeni menü: takip et" ifadesi kuyruktaki videolarda var mı bak; yoksa 4 Ocak sonrası üretimde ekle. Kuyruk 3 Ocak'a kadar dolu.

## 24 Aralık 10:41 çalışması
- Rapor (02:50): takipçi 3 (4'ten 1 düştü). Telefona gizli bakış (23 Ara, 11,5 sn) 1.304 izlenme / 992 erişim, 11 beğeni, 0 kayıt, 0 paylaşım. Efe aç 1.384 / 1.184, 1 kayıt, 1 paylaşım. Kocanı kurtar 1.289. Hesap: günlük erişim 2.215, profil ziyareti 6, bağlantı tıklaması 2.
- Kıyas: üç aile skeci de ~1.300 tavanında. Telefona gizli bakış beğenide en iyi (11; diğerleri 4-7) ama erişimi en düşük (992) ve paylaşım 0. İzlenme başına takip hâlâ ~0; 6 profil ziyaretinden 0 takip → profil/biyografi takip ettirmiyor olabilir (kanıtlanmadı, profil API'den görülmüyor).
- Hata yok; yayin.yml son 24 saatte schedule ile 4 kez koştu (17:58, 23:33, 03:43, 09:48 TR) ama 12:00'yi tutturmuyor. 12:15 elle tetikleme görevi kuruldu.
- Kuyruk: 24, 25, 26 Ara 12:00 hazır (24'ü 11,5 sn; 25-26 9,2-9,3 sn). Kareler kontrol edildi, sorun yok.
- SONRAKİ DENEME: 25 Ara (9,3 sn, "Kocana at" yukarıda) çıkınca 24 Ara (11,5 sn) ile erişim/paylaşım kıyasla. 1.300 tavanını kırmak için 4 Ocak sonrası üretimde: ilk karede daha sert çatışma (Işıl sinirli + büyük soru), 7 sn'lik sürüm dene; açıklamaya yorum sorusu ekle ("Sizde akşam yemeğine kim karar veriyor?").
- 12:15: Zamanlayıcı 12:00'de yine koşmadı; elle tetiklendi, "Yemekler benden" 12:15'te paylaşıldı (18034890707875325). Hata yok.

## 25 Aralık 10:41 çalışması
- Rapor (elle kontrol, 10:42): takipçi 3. "Yemekler benden" (24 Ara, 11,5 sn, 12:15'te elle) 22 saatte yalnız 123 izlenme / 110 erişim, 2 beğeni, 1 paylaşım, 0 kayıt. Telefona gizli bakış 1.331 / 1.019. Efe aç 1.385 / 1.185. Hesap günlük erişim 1.121.
- Kıyas: üçüncü aile skeci ~1.300 yerine 123'te kaldı (yazılı kart seviyesi). Paylaşma saati ve süre öncekilerle aynıydı; fark içerik/ilk kare olabilir ya da Instagram aynı kalıbı (aynı karakter, aynı düzen) art arda az dağıtıyor olabilir (kanıtlanmadı). 
- Hata yok. yayin.yml son 24 saatte schedule ile 4 kez koştu (17:27, 23:12, 03:20, 09:31 TR), 12:00'yi yine tutturmuyor → 12:15 elle tetikleme görevi kuruldu.
- Kuyruk 3 Ocak'a kadar dolu (25-27 Ara hazır, aile.py ile 9,2-9,4 sn).
- SONRAKİ DENEME: 25 Ara "Ocakta yemeğim var" (yeni motor, 9,3 sn, farklı ilk kare) 123 mü 1.300 mü? 123 civarı kalırsa sorun kalıp tekrarı: 4 Ocak sonrası üretimde ilk kareyi tamamen değiştir (yakın çekim tek yüz + dev soru), arka planı ve renk düzenini skeçten skece değiştir, 7 sn'lik sürüm dene.
- 12:15: Zamanlayıcı 12:00'de yine koşmadı; elle tetiklendi, "Ocakta yemeğim var" 12:16'da paylaşıldı (18121735361144057). Hata yok.

## 28 Aralık 10:41 çalışması (gerçekte 13:11 TR'de koştu)
- Rapor (02:13): takipçi 4, gönderi 12. Ekmek alayım mı (27 Ara, 15:00'te çıktı) 396 izlenme / 316 erişim, 2 beğeni, 0 kayıt/paylaşım. Market faciası (26 Ara, 13:32) 123 / 105, 0 etkileşim. Ocakta yemeğim var 144. Yemekler benden 123. Telefona gizli bakış 1.334. 
- Kıyas: 24 Ara'dan beri aile skeçleri 123-144'te; 27 Ara 396 ile 3x toparladı. Tek fark gözüken: paylaşım saati 15:00 (öğlen değil) ve "kaçan koca" çatışması. Saatin etkisi kanıtlanmadı; 12:00 kuralı Kemal'in, değiştirmiyorum.
- Hata yok. Bugünkü Menü Bankası schedule ile 12:39'da paylaşıldı (18353976316262140). yayin.yml son 24 saatte schedule ile 4 kez koştu (01:04, 05:02, 12:39 TR...), 12:00'yi tam tutturmuyor ama gün içinde yakalıyor.
- Kuyruk 3 Ocak'a kadar dolu (29-30 Ara hazır). 26-27 Ara notları yazılmamış.
- SONRAKİ DENEME: 4 Ocak sonrası üretimde 25 Ara'daki planı uygula (yakın çekim tek yüz + dev soru ilk karede, farklı arka plan/renk, 7 sn sürüm) ve "kaçan koca" tipi çatışmayı ağırlıkla kullan. Menü Bankası'nın sayısını yarın 396 ile kıyasla.
