# Nur Yolu: çalışma notları

Kullanıcıyla **Türkçe** konuş. Sade anlat, "yayımladım" yerine "güncelledim" de.

## Kesin kurallar
- **Higgsfield'da kullanıcı açıkça söyleyene kadar hiçbir şekilde kredi harcama.** Üretim, deneme ya da düşük kredili test de yok; teklif de etme. Ücretsiz yöntemler kullan.
- Peygamberler, aileleri ve melekler asla gösterilmez ve seslendirilmez. Yerlerine altın ışık kullanılır; olaylar dışarıdan bir yardımcının gözünden anlatılır.
- Peygamber ve siyer filmlerinde tek kişiye yakın çekim yapma; görülen kişiler hayali halktandır.
- Kıyafet anlatılan döneme uygun ve her zaman tesettüre uygun olur. Namaz saflarında kadın ve erkek ayrıdır.
- Her bilgi güvenilir kaynaktan araştırılır; ekranda Kur'an, rivayet ve tarih bilgisi ayrı etiketlenir.

## Kullanıcının istediği
- Küçük ve büyük çocuklar için heyecanlı oyun; konular sıfırdan, adım adım, kelime kelime anlatılır.
- Uzun, film gibi hikâyeler. Sahne asla boş kalmaz: figüranlar anlatılan cümleyi canlandırır.
- Her hikâyenin kendi filmi, kendi arka planı ve oyunlaştırılmış soruları olur.
- GTA 6 ya da Forza'ya yakın görüntü, profesyonel ana sayfa, kasmayan ve kesilmeyen geçişler, doğal seslendirme.
- Oyun bilgisayar, telefon ve tablette rahat açılmalı.
- Ahlak ve terbiye dersleri. En büyük kısım İslam'ın doğuşu ve Peygamberimizin hayatı (dedesi ve ataları dahil), ardından Osmanlı ve Türk tarihi.

## Yapı
Derleme adımı yok; `game/` saf ES modülleri, three.js r160.
- Ana sayfa iki hâllidir (`#home.gate`): beş kemer kapı (`gates()`, `hero/kapi.jpg`), sonra durakları olan ışıklı yol (`cards()`, `road()`). Filmlerde toplanan yıldızlar `story.js` içinde
- Kapılar oymalı kanatlardır (`hero/kanat.jpg`, `conv/kanat.py`; kapı resimlerinin kırpımı `conv/kapi.json`), basınca açılıp içine girilir. `js/kandil.js` fareyi ya da parmağı izleyen kandil, resmi derinliğe göre aydınlatır (`cine.js` `isik`), gizli yıldızları gösterir
- Görüntü: arazi dokuları `<ad>_h.jpg` (normal + yükseklik), duvar eskimesi `wallM()`, kumaş kıvrımı `folds()`; pahalı kısımlar `FOLD.value` ile yalnız yüksek kalitede açılır
- `js/main.js` ana sayfa ve akış, `js/game.js` motor, girdi, kalite kademeleri (`g.q` 0/1/2; `g.ig` tümleşik ekran kartı)
- `js/chapters*.js` oynanabilir bölümler: adem idris nuh hud salih ibrahim lut ismail ishak yakub yusuf suayb musa; siyer: fil (Zemzem kuyusu ve Fil Olayı, `chapters6.js`, `text6.js`), dogum (doğum ve çocukluk) ve hira (Hacerülesved, ilk vahiy), ikisi `chapters7.js`, metinleri `text6.js`; hicret (`chapters8.js`, `text7.js`: emanet, fenerlerden saklanma, sürüyle iz silme, deve yolu, mescit yapımı). Yeni siyer bölümü `main.js` içindeki `[['s4','fil'],...]` listesine eklenir
- **Oynanış** (kullanıcı oyunu sıkıcı buldu; bu düzen korunur): çocuk en çok ~7 sn izler, sonra serbest kalır ve anlatım o oynarken sürer (`game.js` `say_`, `dinle`; baştan sona izlenen sahneler `SINEMA` listesinde). `js/oyun.js`: hayvan dost (yol gösterir, gömü koklar, yıldızla yenileri açılır), altı ara oyun (yakala, kovala, kos, hafiza, sek, bul) ve hangi görevden sonra hangisinin geldiği (`YER`). Yeni bölüme en az iki **farklı** oyun yazılır; `{free:true}` anlatımlara bağlanmaz. Oyunlar kaybettirmez, süreyle biter. İkinci soru kapısı zıplamalı fenerdir
- `js/kim.js` altın ışığın üstündeki ad, simge ve iş etiketi. Kullanıcı istedi: ışık çocuğa kim olduğunu ve ne yaptığını anlatmalı. Film cümlesindeki kişi `WHO` listesinde; listede olmayan cümlede ışık çıkmaz. Işığın içinde ya da yerinde insan duramaz. Altın ışık kişi, mavi ışık gidilecek yer. İlk karşılaşmada açıklama kartı (`isikNe`)
- Modeller `conv/model.mjs` ile sıkıştırılmıştır (`world.js` `glb()` açar). Seslerde yalnız gereken cümle indirilir (`sound.js` `kirp`; paketler 40 kbps sabit hızlı olmalı, `mkvoice.py` denetler). `hero/<ad>.jpg` içinde ilk kare önce gelir (`hero2.py`), böylece resim hemen görünür
- `js/arapca.js` kelimelerin harekeli Arapçası ve okunuşu; kart önce Arapçasını iki kez okur (`audio/arapca.mp3`, `conv/arapca.py` üretir), sonra anlamını söyler
- Hız (kullanıcı yavaşlıktan şikâyet etti): film ilk sahne hazır olunca başlar, ötekiler arkada hazırlanır (`film.js` `warm`, `HZ`); `pack()` duran parçaları birleştirir; yeni `js` dosyası `index.html` içindeki `modulepreload` listesine eklenir; küçük kütüphaneler `game/lib/ek.js` içinde birleşik (kaynağı `conv/lib/`). Artifact en çok 512 dosya ve 256 MB alır, sınıra yakınız; `hero/<ad>.jpg` içinde renk + derinlik birleşiktir (`cine.js` `cift`)
- `js/films1-3.js` film metinleri, `js/film.js` oynatıcı, `js/play.js` canlandırmalar (CAST tablosu her cümleyi bir gösteriye bağlar), `js/sets1-2.js` dekorlar, `js/doku.js` taş, tuğla ve çini dokuları
- `js/people.js`, `actors.js` insanlar; `optics.js`, `fx.js` ışık, sis, su, yansıma (`mirror()` parlak zemin ve küçük su, `wet()` kostik, `thin()` ışık geçiren kumaş, `VolFog` sisteki kandil ışığı); `cine.js` ana sayfa görüntüleri (`hero/`)
- `js/cihaz.js` tam ekran, yatay kilit, ekranın açık kalması, geri tuşu, kurma; `manifest.webmanifest`, `sw.js` (internetsiz kullanım), `simge/` simgeler (`conv/simge.py`). Telefon ve tablet düzeni `index.html` sonundaki stil bölümünde
- `js/sound.js` ses. Tarayıcıda "Natural" ses varsa (örneğin Edge) `say/*.json` metnini onunla okur, yoksa `audio/*.mp3`
- `js/text*.js`, `stories.js`, `lessons.js`, `library.js` üç dilli metinler: dizilerde sıra tr, en, ru
- `js/voices.js` üretilmiş dosyadır, elle değiştirme

## Araçlar (hepsi depo kökünden çalışır)
- Kurulum: `bash conv/kur.sh` (test), `bash conv/kur.sh ses` (seslendirme modelleri de)
- Sunucu: `python3 -m http.server 8123`
- `python3 conv/auto.py <bölüm 0-12> tr girl 380 0` bölümü baştan sona kendisi oynar
- `conv/ft.py` film akışı, `conv/ex.py` soru ve gezinti, `conv/home.py` ana sayfa, `conv/beat.py` film kareleri, `conv/hero.py` ana sayfa kareleri (sonra `conv/hero2.py` birleştirir), `conv/ana.py <cihaz> <klasör> [dil]` ana sayfayı boyut boyut dener, `conv/doku.py` fotoğraf dokularını hazırlar
- `python3 conv/cihaz.py <cihaz|hepsi>` ve `conv/cihaz2.py <cihaz|ozellik>` her ekran boyutunu çeker, taşan ve üst üste binenleri yazar
- Ses: metin değişince `node conv/lfilm.mjs`, sonra `python3 conv/tts3.py <dil> <paket>`, sonra `python3 conv/mkvoice.py`. Rakamların okunuşu `conv/sayi.py`. Yalnız yeni soru ve kelimeler `qx`/`wx` paketiyle okunur, `mkvoice.py` ana pakete ekler. Bir paketi yeniden okutmak için önce `conv/v4/<paket>_<dil>.json` silinir. Ham kayıtlar depoda yok; olmayanlarda oyundaki ses aynen kalır.
- `people.py`, `trees.py`, `tex.py`, `sfx.py`, `music2.py` dış kaynak klasörleri ister (`dl/`, `src/`); çıktıları zaten `game/` içindedir.

## Sıradaki işler
1. **Ses:** Kullanıcı farklı anlatıcılar istedi. Dört anlatıcı var: rehber, abla, dede, agabey (`conv/ref/`, yapay seslerden üretildi). `conv/ses_is.json` değişip gönderilince `ses.yml` listedeki paketleri okur ve `conv/ses/<ayar>/` altına koyar; `rapor_*.json` bakılır, `python3 conv/yama.py <dil> <ayar>/<paket>` kısa cevapları, rakamları ve hatalı parçaları düzeltip `conv/v4/` içine koyar, `mkvoice.py` çalıştırılır, `conv/ses` silinir. Yeni metinlerden sonra `node conv/lines2.mjs` ve `node conv/say.mjs`.
2. **Daha kaliteli filmler:** GitHub Actions makinelerinde yüksek kalitede kare kare işlenip video olarak eklenmesi. GitHub Pages sitesi en çok 1 GB olabilir.
3. Siyer oynanabilir bölümleri, sonra Osmanlı ve Türk tarihi bölümleri. (Hz. Musa ile Zemzem ve Fil Olayı bölümleri yapıldı; Doğum ve çocukluk, Hira ve Hicret de yapıldı; sırada Habeşistan, Miraç, kardeşlik ve Medine yılları.)

## Bilinen sınırlar
- Depo **herkese açık** (kullanıcının seçimi). Oyun https://muhammedlky.github.io/nur-yolu/ adresinde; `main` dalına `game/` değişikliği gidince `site.yml` günceller. Depoya gizli bilgi koyma.
- Oyunun kullanıcının açtığı sürümü Claude artifact'i: https://claude.ai/artifact/3etjEdozULn7PtC9sQngXf (toplam sınır 256 MB). `game/` değişince orası da güncellenmeli.
- Kullanıcının bilgisayarı Intel UHD ekran kartlı; gerçek zamanlı GTA 6 görüntüsü orada mümkün değil, kendisine söylendi.
- Oyun gerçek bir telefon ya da tablette henüz denenmedi.
