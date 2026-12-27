# ScanVision – Smart Document Scanner & Image Enhancer

**Kişisel proje · Türkçe arayüz · Yerel kullanım**

ScanVision, fotoğrafı okunaklı bir taramaya dönüştüren ve her görüntü işleme adımını kullanıcıya açıklayan yerel bir web uygulamasıdır. Kaynak dosyaları, işlev adları ve Conventional Commit mesajları İngilizce; arayüz ve teknik açıklamalar Türkçe tutulur.

## Kullanım senaryosu

Masadaki üç sayfalı notun ilk iki sayfasını bilgisayar kamerasıyla tara. Üçüncü sayfayı telefon galerisinden aynı belgeye ekle. Sayfaları sırala, gölgeli sayfada eşikleme yöntemlerini karşılaştır, renkli çizimi renkli bırak, belgeyi “Ders notları” adıyla arşivle. Üç sayfayı tek PDF olarak ve seçili sayfayı JPEG veya PNG olarak dışa aktar. Uygulamayı yeniden açınca belgeyi ve düzenleme ayarlarını geri getir.

**Kapsam dışı:** OCR, bulut eşitleme, model eğitimi ve telefon kamerasından bilgisayara canlı video akışı.

## Arayüz ilkeleri

- İlk dil Türkçe. Arayüz modern, minimalist, profesyonel ve responsive tasarlanır.
- İlk tema lacivert, mavi, beyaz ve açık gri tonlarını kullanır. Renkler CSS değişkenlerinde anlamsal adlarla tutulur; açık ve koyu tema sonradan aynı bileşenlere uygulanabilir.
- Her ekranda yalnızca o aşamada kullanılabilir eylemler gösterilir. İleri seviye ayarlar “Gelişmiş” alanında tutulur.
- “İşlem adımları” görünümü orijinal, kenarlar/köşeler, düzeltilmiş sayfa ve seçili sonuç gibi gerçek ara çıktıları kısa açıklamalarla gösterir.
- Dosya seçimi ve yükleme ilerleme/hata durumları klavye, fare ve dokunmatik kullanımda anlaşılır olmalıdır.

## Önerilen mimari

```text
scanvision/
├── app/
│   ├── main.py
│   ├── static/
│   │   ├── index.html
│   │   ├── styles.css
│   │   └── app.js
│   └── imaging/
│       ├── io.py
│       ├── detection.py
│       ├── geometry.py
│       └── enhancement.py
├── tests/
├── data/                 # Yerel ve özel içerik; Git'e eklenmez
├── .venv/
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── PROJECT_PLAN.md
```

Dosyalar ihtiyaç doğdukça eklenir; boş paketler ve katmanlar önceden oluşturulmaz. Başlangıçta FastAPI uygulaması ve statik arayüz yeterlidir. Görüntü algoritmaları ayrı modüllere, belge deposu ise arşiv aşamasında eklenir.

## Teknoloji ve bağımlılık planı

| Teknoloji | Kullanım gerekçesi |
|---|---|
| Python + FastAPI + Uvicorn | Yerel HTTP uygulaması ve görüntü işleme API uçları |
| HTML, CSS, sade JavaScript | Türkçe responsive arayüz; ilk sürümde ayrı frontend derleme sistemi gerektirmez |
| Pillow | JPEG/PNG doğrulama, EXIF yönünü uygulama ve açılmış piksel sınırını kontrol etme |
| OpenCV + NumPy | Köşe algılama, perspektif dönüşümü ve iyileştirme algoritmaları; kullanılmaya başlandığı aşamada eklenir |
| SQLite | Belge ve sayfa metadatası; yalnız arşiv aşamasında eklenir |
| Pytest + HTTPX2 | Otomatik Python ve FastAPI testleri; Starlette TestClient için güncel test bağımlılığı olarak geliştirme ortamında tutulur |

`requirements.txt` yalnızca mevcut çalışma zamanının paketlerini, `requirements-dev.txt` test paketlerini içerir. Kullanılmayan paketler eklenmez. Her geliştirici kendi `.venv` ortamını kullanır.

## Ekran ve davranış taslağı

| Ekran | Kullanıcı işlemi | Uygulama tepkisi |
|---|---|---|
| Başlangıç | Görsel yükler veya daha sonra kamera/geçmiş seçer | Yalnızca tamamlanmış aşamaların eylemlerini gösterir |
| Yükleme ve önizleme | JPEG/PNG seçer ya da sürükleyip bırakır | Dosya doğrulanır; EXIF yönü uygulanmış görünüm ve format, piksel ölçüsü, dosya boyutu gösterilir |
| Kırpma | Dört köşeyi taşır, döndürür veya tüm fotoğrafı seçer | Köşe seçimini ve perspektif düzeltilmiş önizlemeyi gösterir |
| İyileştirme | Renkli/gri/negatif, ışık, gürültü, keskinlik ve eşikleme ayarı yapar | Aynı kaynak üzerinden güncellenen sonucu ve yöntem karşılaştırmalarını gösterir |
| İşlem adımları | Ara çıktıları inceler | Gerçek ara görüntüleri ve her işlemin kısa açıklamasını gösterir |
| Sayfalar ve arşiv | Sayfa ekler/sıralar, belgeyi adlandırır ve dışa aktarır | Belge sırasını, ayarları ve çıktıları korur |

## 1. aşama · Tek fotoğrafı okunaklı sayfaya dönüştürme

Bu aşama küçük ve test edilebilir değişikliklere ayrılır. İlk kodlama adımı yalnızca sanal ortam, FastAPI başlangıç uygulaması ve görsel yükleme/önizleme deneyimidir; belge algılama, perspektif, filtre, kamera ve veritabanı bu ilk adıma dahil değildir.

### 1.1 İlk adım · Uygulama ve yükleme deneyimi

- `.venv` oluştur, mevcut çalışma için gereken paketleri kur ve başlatma komutlarını README'ye ekle.
- FastAPI uygulaması ve lacivert/mavi/beyaz/açık gri tasarımlı Türkçe responsive başlangıç arayüzü oluştur.
- JPEG ve PNG seçimini, sürükle-bırak yüklemeyi ve orijinal önizlemeyi ekle.
- Yükleme başarılı olunca görüntü genişlik/yükseklik pikselini, dosya boyutunu ve gerçek görüntü formatını göster.
- Boş, bozuk, desteklenmeyen, uzantı-içerik uyuşmazlığı olan ve limitleri aşan dosyalarda açık hata ver.
- EXIF yönünü gösterim yönüne uygula; kaynak dosya baytlarını değiştirme.
- İlk adımda dosyalar kalıcı olarak arşivlenmez ve görüntü işleme yapılmaz.

Başlangıç sınırları: en fazla 20 MiB dosya ve 40 megapiksel açılmış görüntü. Bu değerler merkezi sabitlerde tutulur; bellek testleri ve gerçek kullanım geri bildirimiyle değiştirilebilir.

### 1.2 Belge algılama ve köşe seçimi

- Algılama için uzun kenarı en fazla 1.200 piksel olan bir kopya kullan. Gri tonlamaya çevir, 5×5 Gauss filtresi uygula, Canny başlangıç eşiklerini 50/150 kullan.
- Morfolojik kapamayla kopuk kenarları birleştir. Kontur ve çokgen yaklaşımından dışbükey dörtgen adayları çıkar.
- Alan, kenarların görüntü çizgileriyle örtüşmesi ve görüntü sınırına yapışma sinyallerini birlikte puanla. En büyük dörtgeni tek başına belge kabul etme.
- Güven düşükse otomatik kırpma yapma; kullanıcıdan dört köşeyi seçmesini iste.
- Elle seçilen noktaları ekran ölçeğinden kaynak koordinatlarına dönüştür. Sınır dışı, çakışık, çapraz, içbükey veya çok küçük seçimleri reddet.

**Algoritma:** Girdi küçültülmüş BGR görüntüdür. Gri/blur/Canny/kapama/contour adımları aday sınırları çıkarır. Çıktı yüksek güvenli dört köşe veya “elle seç” sonucudur. Düşük kontrastlı beyaz sayfa, örtülmüş köşe, yoğun desen ya da masa kenarı yanlış aday oluşturabilir; güven puanı ve elle seçim bu durumu yönetir.

### 1.3 Perspektif düzeltme

Köşeleri sol üstten başlayıp saat yönünde sırala. Karşılıklı kenar uzunluklarından çıktı genişliği/yüksekliğini çıkar; `getPerspectiveTransform` ve `warpPerspective` ile kaynak görüntüden üstten görünüş üret. Görüntüyü zorla A4 oranına çekme.

**Algoritma:** Girdi tam çözünürlüklü kaynak ve dört geçerli noktadır. Homografi perspektif etkisini giderir; çıktı düzeltilmiş sayfadır. Yanlış köşe sayfa içeriğini keser; eğri kâğıt düzlemsel dönüşümle tamamen düzeltilemez.

### 1.4 Temel ton ayarları ve filtreler

- **Negatif:** Gri piksel `I` için `255 − I` uygula. Çıktı ters tonlu gri görüntüdür; renkli ve gri kaynaklar için etkisi görünür biçimde açıklanır. Gölge ve gürültü de tersine döneceği için okunabilirliği garanti etmez.
- **Parlaklık/kontrast:** Piksel başına `alpha × I + beta` uygula ve sonucu 0–255 aralığına kırp. Çok yüksek ayar koyu/açık detayları kırpar; bu nedenle ayarlar başlangıçta nötr ve geri alınabilir olmalıdır.
- **Gürültü giderme:** İsteğe bağlı 3×3 median filtre tuz-biber gürültüsünde denenir; Gaussian bulanıklaştırma ek seçenek olabilir. Median filtre izole uç değerleri azaltır ama pencere çok büyürse ince yazıyı silebilir; Gaussian ince ayrıntıyı yumuşatır.
- **Keskinleştirme:** Hafif unsharp mask (görüntü eksi bulanık kopya bileşimi) kullan; varsayılan kapalıdır. Gürültü ve kenar halelerini artırabilir.
- **Morfoloji:** İkili görüntü üzerinde 3×3 çekirdekle erozyon, genişletme, açma ve kapama seçenekleri sağla. Erozyon ince yazıyı silebilir, genişletme bitişik harfleri birleştirebilir; varsayılan kapalıdır.
- İşlemler her seferinde kaynak görüntüden yeniden üretilir; ardışık ayarlamalar önceki kayıplı önizleme üzerine uygulanmaz.

### 1.5 Eşikleme ve görsel açıklama

Aynı perspektif düzeltilmiş gri kaynakta üç yöntem karşılaştırılır:

- **Global:** Bütün görüntü için tek sabit eşik (başlangıç 127). Hızlı ve anlaşılırdır; eşit olmayan aydınlatmada sayfanın bölümlerini yanlış sınıflandırabilir.
- **Otsu:** Gri histogramından tek global eşik seçer. İki belirgin ton grubu yoksa veya gölge dağılımı karmaşıksa kötü eşik seçebilir.
- **Adaptif Gaussian:** Her pikseli komşu pencerenin ağırlıklı ortalamasına göre sınıflandırır (başlangıç penceresi 21×21, C=10). Gölgeye uyum sağlayabilir; dokuyu ve gürültüyü yazı gibi gösterebilir veya ince çizgileri değiştirebilir.

Girdi, düzeltilmiş gri sayfadır; her yöntem ayrı ikili çıktı üretir. Üç sonuç aynı yakınlaştırmada yan yana gösterilir. Eşikleme seçeneği renkli sayfanın rengini koruyan temel çıktı modlarından ayrı tutulur.

### 1.6 İşlem adımları, histogram ve dışa aktarma

- Orijinal, kenar haritası/köşe adayı, düzeltilmiş sayfa ve nihai sonucu gerçek ara görüntüler olarak görselleştir. Her adımda giriş, yapılan işlem, çıktı ve bir başarısızlık örneğini kısa metinle göster.
- Gri seviye histogramını orijinal ve seçili sonuç için karşılaştır. Histogram piksel dağılımını gösterir; piksellerin nerede bulunduğunu veya yazının okunabilirliğini tek başına ölçmez.
- Aynı kaynak ve piksel boyutundan JPEG ile PNG üret. JPEG kalite değeri, gerçek dosya boyutları ve isteğe bağlı piksel farkı metriğini yan yana göster. Küçük dosyayı otomatik olarak daha iyi ilan etme.
- Seçili çıktıyı PNG olarak indir; dışa aktarma küçültülmüş önizlemeden değil, tam çözünürlüklü kaynaktan yeniden çalıştırılan pipeline'dan üretilir.

### 1. aşama doğrulaması

Otomatik testler yükleme sınırlarını, EXIF yönünü, bozuk/uyuşmayan dosyaları, geometrik seçim doğrulamasını ve görüntü dönüşümlerini kapsar. Sentetik testler beklenen davranışı kontrol eder, gerçek dünya doğruluğu iddiası taşımaz. Elle kontroller düz/eğik/loş sayfayı, elle köşe düzeltmesini, üç eşikleme yöntemini aynı ölçekle karşılaştırmayı, histogramı, JPEG/PNG boyutlarını ve PNG'yi yeniden açmayı kapsar.

## 2. aşama · Bilgisayar kamerası

- Kamera yalnızca kullanıcı “Kamerayı aç” dediğinde başlar. İzin reddinde dosya yükleme kullanılabilir kalır.
- Küçültülmüş karelerde algılama yap; çekimde kameranın sunduğu yüksek çözünürlüklü kaynak kareyi kullan ve köşeleri kaynak çözünürlükte yeniden doğrula.
- İsteğe bağlı otomatik çekim, yaklaşık bir saniye kararlı ve net sayfa ister. Kayıp köşe, hareket veya bulanıklık süreyi sıfırlar. Elle çekim her zaman kullanılabilir.
- Aynı sayfanın tekrar çekimini önle; kamera kapatılırken tüm izleri durdur ve eski önizlemeyi temizle.

**Zamansal kararlılık algoritması:** Girdi ardışık karelerdeki dört köşe ve netlik ölçümüdür. Köşe yer değiştirmesi görüntü köşegenine göre hesaplanır ve yaklaşık bir saniye eşik altında kalırsa çekim önerilir. Hızlı hareket, bulanıklık veya arka arkaya farklı sayfalar yanlış kararlılık oluşturabilir; bu durumda süre sıfırlanır ve manuel çekim sunulur.

**Kontrol:** Kamera izni reddi, boş masa, hareketli/sabit sayfa, tekrar çekim ve kamera kapatma senaryoları; kayıt çözünürlüğü ve gerçek cihaz gözlemleri.

## 3. aşama · Gerçek fotoğraflarla performans değerlendirmesi

Gerçek fotoğraf değerlendirmesi, temel algoritmalar ve kamera akışı çalıştıktan sonra ayrı raporlanır. Kişisel belgeler sürüm kontrolüne girmez; yalnızca açıkça onaylanmış, kişisel bilgi içermeyen örnekler paylaşılabilir. Varsayılan yerel konum `data/evaluation/` olur.

- Aynı beş sayfayı düz, eğik, gölgeli ve düşük ışıkta çekerek 20 fotoğraf oluştur. Ayrıca boş masa, ekran, kitap kapağı, boş çerçeve ve desenli yüzey gibi en az beş belgesiz görüntü ekle.
- Köşeleri elle etiketle. Köşe hatası ve dörtgen IoU ölç; ilk hedef olarak IoU ≥ 0,90 oranını raporla. Belge bulunamayan görüntüler paydada kalır.
- Belgesiz görüntülerde yanlış algılamayı, gerçek sayfalarda elle düzeltme sayısını ve kırpılmış metin satırlarını ayrıca raporla.
- Global, Otsu ve adaptif çıktıları aynı yakınlaştırmada incele; histogram ve JPEG/PNG boyut sonuçlarını gerçek örneklerle kaydet. Okunabilirlik için tek bir sayı kullanma.
- Sentetik ve gerçek sonuçları ayrı raporla. Parametre ayarlama görsellerini son değerlendirme kümesinden ayır.

**Kontrol:** Her algoritmanın örnek sayısı, başarısız görüntüler, ortalamalar/dağılımlar ve değerlendirilmemiş cihaz/koşullar raporda görünür. Sonuçlar yalnız test edilen gerçek fotoğraflar için geçerlidir.

## 4. aşama · Çok sayfalı belge, geçmiş ve arşiv

FastAPI iş mantığını, SQLite belge metadatasını, HTML/CSS/JavaScript düzenleme arayüzünü sağlar. Özel görseller web üzerinden doğrudan yayımlanmayan `data/` altında saklanır.

| Kayıt | Bilgiler |
|---|---|
| Belge | Kimlik, başlık, taslak/arşiv durumu, oluşturma ve güncelleme zamanı |
| Sayfa | Kimlik, belge kimliği, sıra, orijinal dosya, küçük önizleme, EXIF yönü, köşeler ve işleme ayarları |

- Geçmiş en son güncellenen belgelerin görünümüdür; arşive kaydetmek aynı dosyanın ikinci kopyasını oluşturmaz.
- Her sayfanın kaynağı ve ayarları ayrıdır. Düzenleme kaynaktan yeniden üretilir; yeniden açılışta sıra ve ayarlar geri gelir. Başarısız yazma önceki geçerli kaydı korur.
- Sayfa sürükleyip sıralanır; seçili sayfa JPEG/PNG olarak indirilir.
- Çok sayfalı PDF ekrandaki sırayı korur. Her sayfanın yönü ve oranı saklanır; PDF yeniden açılarak test edilir.

**Kontrol:** A/B/C sayfalarını C/A/B yap, yalnız A'ya negatif uygula, uygulamayı yeniden başlat; sıra, ayar, PDF, tek sayfa çıktıları ve silme izolasyonunu doğrula.

## 5. aşama · Telefon galerisinden sayfa ekleme

Bilgisayarda “Telefondan ekle” seçilince etkin belgeye özel geçici yükleme sayfası açılır. Telefon aynı yerel ağdayken QR/bağlantıyla yalnız o belgeye fotoğraf gönderir; önizleme bilgisayarda onaylanınca sayfaya eklenir.

- Yönetim ekranı localhost'ta kalır; telefon uç noktası ayrı ve sınırlı olur.
- Güvenilir HTTPS, kısa ömürlü ve tek kullanımlık yetki, dosya doğrulama ve bağlantı iptali kullanılır. Telefon geçmişe veya arşive erişemez.
- İlk sürüm JPEG/PNG destekler. HEIC desteklenmiyorsa dönüşüm yönergesi gösterilir. Harici servise yükleme yapılmaz.

**Kontrol:** Gerçek telefonda dikey/yatay fotoğraf, iptal, ağ kesintisi, süresi geçmiş bağlantı ve yinelenen gönderim; başka belgeye erişimin engellendiğini doğrula.

## Ön deney · Loş sayfada hangi yöntem neyi değiştiriyor?

Eski ZIP içindeki on sentetik görüntüde etiketlenmiş köşelerle yapılan deneyde sayfanın iç bölgesindeki siyah piksel oranları:

| Örnek | Global | Adaptif |
|---|---:|---:|
| Normal aydınlatma | %4,9 | %8,4 |
| Yoğun gölge | %7,0 | %8,2 |
| Düşük ışık | %97,5 | %7,7 |
| Tuz-biber gürültüsü | %5,9 | %10,2 |

Loş sentetik örnekte tek global eşik sayfanın neredeyse tamamını siyaha çevirdi; adaptif yöntemde sorun azaldı. Gürültülü sentetik örnekte fazladan siyah noktalar görülebilir. Siyah piksel oranı okunabilirliği veya metin doğruluğunu ölçmez. Eski rapordaki 10/10 algılama sonucu yeni uygulamanın başarısı olarak kullanılmayacaktır.

## Öğrenme sırası ve kilometre taşı teslimi

Görüntü edinimi/filtreleme; ardından kenar, kontur, morfoloji ve eşikleme; sonra negatif/kayıt ve canlı akış konuları işlenir. Her aşama sonunda çalıştırma komutu, değişen dosyalar, test sonuçları, gözlenen başarısızlıklar ve doğrulanmamış noktalar raporlanır. İngilizce Conventional Commit önerilir. Her kilometre taşı inceleme için durur; commit ve push için kullanıcının açık onayı gerekir.
