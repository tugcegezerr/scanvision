[Türkçe](#türkçe) · [English](#english)

# ScanVision – Smart Document Scanner & Image Enhancer

## Türkçe

**Kişisel proje · Yerel kullanım · Arayüz dili Türkçe**

### Proje kapsamı

ScanVision, belge fotoğraflarını okunaklı taramalara dönüştüren ve görüntü işleme adımlarını kullanıcıya açıklayan bir web uygulamasıdır. Dosya adları, kod tanımlayıcıları, kod yorumları ve commit mesajları İngilizce tutulur. Kullanıcı iletişimi ve teknik anlatımlar Türkçedir. OCR, bulut eşitleme, model eğitimi ve telefondan canlı video akışı kapsam dışıdır.

### Kullanım senaryosu

Masadaki üç sayfalı notun ilk iki sayfasını bilgisayar kamerasıyla tara. Üçüncü sayfayı telefon galerisinden aynı belgeye ekle. Sayfaları sürükleyerek sırala, gölgeli sayfada eşikleme yöntemlerini karşılaştır, renkli çizimi renkli bırak, belgeyi “Ders notları” adıyla arşivle. Üç sayfayı tek PDF olarak, seçili sayfayı JPEG veya PNG olarak dışa aktar. Uygulamayı yeniden açınca belgeyi ve ayarları geri getir.

### Arayüz ilkeleri

- Arayüz modern, minimalist, profesyonel ve responsive olur. Başlangıç paleti lacivert, mavi, beyaz ve açık gridir.
- Renkler CSS değişkenlerinde anlamsal adlarla tutulur. Açık/koyu tema sonradan aynı bileşenlere uygulanabilir.
- İlk dil Türkçedir. Bileşen metinleri ileride Türkçe ve İngilizce yerelleştirmeye uygun tutulur.
- Ekranda yalnızca mevcut aşamada çalışan eylemler gösterilir. İleri ayarlar “Gelişmiş” bölümünde bulunur.
- Dosya seçimi, sürükleyip bırakma ve yükleme ilerleme/hata durumları klavye, fare ve dokunmatik kullanımda anlaşılır ve erişilebilir olmalıdır.
- “İşlem adımları” ekranında gerçek ara görüntüler gösterilir. Her algoritmanın girdisi, yaptığı işlem, çıktısı ve somut başarısızlık örneği kısa açıklanır.

### Mimari ve teknolojiler

| Teknoloji | Kullanım |
|---|---|
| Python, FastAPI, Uvicorn | Yerel uygulama ve HTTP API |
| HTML, CSS, sade JavaScript | Türkçe responsive tarayıcı arayüzü |
| Pillow | JPEG/PNG doğrulama ve EXIF yönü |
| OpenCV, NumPy | Görüntü algılama, geometri ve iyileştirme aşamalarında eklenecek |
| SQLite | Belge ve sayfa metadatası için arşiv aşamasında eklenecek |
| Pytest, HTTPX2 | Python ve FastAPI testleri |

İlk uygulama adımı JPEG/PNG yükleme, önizleme, metadata ve hata doğrulamasını içerir. Bu aşamada görüntü algoritması, kamera ve veritabanı yoktur. Bağımlılıklar kullanıma başladıkları aşamada eklenir. Runtime paketleri `requirements.txt`, test paketleri `requirements-dev.txt` içindedir.

### Klasör yapısı

```text
scanvision/
├── app/
│   ├── main.py
│   ├── static/
│   │   ├── index.html
│   │   ├── styles.css
│   │   └── app.js
│   └── imaging/            # Algoritmalar eklendikçe oluşturulur
├── tests/
├── data/                   # Yerel özel içerik, Git dışında
├── requirements.txt
├── requirements-dev.txt
├── AGENTS.md
├── PROJECT_PLAN.md
└── README.md
```

### Ekran akışları

| Ekran | İşlem | Uygulama tepkisi |
|---|---|---|
| Başlangıç | Yeni görsel yükle, ileride kamerayı veya geçmişi aç | Yalnızca çalışan eylemleri göster |
| Yükleme ve önizleme | JPEG/PNG seç veya sürükleyip bırak | Dosyayı doğrula, EXIF yönünü uygula, format/boyut/çözünürlüğü göster |
| Kırpma | Köşeleri taşı veya tüm fotoğrafı kullan | Köşe seçimini ve düzeltilmiş sayfayı göster |
| İyileştirme | Renkli/gri/negatif, ton, gürültü, keskinlik, eşikleme ayarla | Aynı kaynaktan güncellenen sonucu ve yöntem karşılaştırmalarını göster |
| İşlem adımları | Ara sonuçları incele | Gerçek görüntü ara çıktılarını açıklamayla göster |
| Sayfalar ve arşiv | Sayfa ekle/sırala, belgeyi adlandır, dışa aktar | Sıralama ve ayarları koru |

## 1. aşama · Tek fotoğraftan okunaklı sayfaya

Bu aşama küçük ve test edilebilir değişikliklerle ilerler. **İlk adım tamamlandı.** İlk adım FastAPI başlangıç uygulaması, responsive Türkçe arayüz, JPEG/PNG yükleme, sürükle-bırak, önizleme, metadata ve hata doğrulamasını kapsar. Belge algılama, perspektif, filtreler, kamera ve veritabanı bu ilk adımın dışında kalır.

### 1.1 Yükleme ve doğrulama · Tamamlandı

- `.venv` oluştur ve kullanılan paketleri kur. Uygulama ve test komutlarını README'de tut.
- JPEG/PNG biçimini, dosya boyutunu ve açılmış piksel sayısını doğrula. Başlangıç sınırları 20 MiB ve 40 megapikseldir.
- EXIF yönünü görüntüleme yönüne uygula. Kaynak dosyanın baytlarını değiştirme.
- Boş, bozuk, desteklenmeyen veya uzantı/MIME/içerik uyuşmazlığı olan dosyada anlaşılır hata göster.
- Dosya baytlarını sınırlı istek akışında bellekte işle. Dosyayı diske kaydetme.
- Formatı, dosya boyutunu ve yön uygulanmış piksel çözünürlüğünü göster.

Girdi olarak JPEG/PNG baytları, dosya adı ve MIME türü alınır. İstek boyutu sınırlandırılır, içerik Pillow ile çözülür, gerçek format ve piksel sınırı doğrulanır, `ImageOps.exif_transpose` yön bilgisini geçici bellek görüntüsüne uygular. Çıktı doğrulanmış metadata ile tarayıcıdaki orijinal dosya önizlemesidir. Bozuk veya kesik veri çözülemez, uzantı içerikle uyuşmaz ya da dosya/piksel sınırı aşılırsa API Türkçe hata döndürür.

### 1.2 Belge algılama ve köşe seçimi · Planlandı

- Algılama kopyasının uzun kenarı en fazla 1.200 piksel olur. Görüntüyü griye çevir, 5×5 Gauss filtresi uygula ve Canny eşiklerini başlangıçta 50/150 kullan.
- Morfolojik kapamayla kopuk kenarları birleştir. Konturları çıkar ve `approxPolyDP` ile dışbükey dörtgen adayları üret.
- Alanı, dört kenarın kenar haritasıyla örtüşmesini ve görüntü sınırına yapışmayı birlikte değerlendir. En büyük konturu doğrudan sayfa kabul etme.
- Güven düşük olduğunda otomatik kırpma yapma. Dört köşeyi elle seçme yönergesi göster.
- Elle seçilen noktaları gösterim ölçeği ve görüntüyü sığdırırken oluşan kenar boşluklarını hesaba katarak kaynak koordinatlarına taşı. Sınır dışı, çakışık, çapraz, içbükey veya çok küçük dörtgeni reddet.

Girdi küçültülmüş BGR görüntüdür. İşlem gri tonlama, Gauss bulanıklaştırma, Canny, morfolojik kapama ve kontur/çokgen adaylarını puanlamayı içerir. Kullanılacak OpenCV fonksiyonları `cv2.cvtColor`, `cv2.GaussianBlur`, `cv2.Canny`, `cv2.morphologyEx`, `cv2.findContours`, `cv2.approxPolyDP` ve `cv2.isContourConvex` olur. Çıktı yüksek güvenli, sıralı dört köşe veya elle seçim isteğidir. Düşük kontrastlı beyaz sayfa, kapanmış köşe, desenli zemin ya da masa kenarı yanlış aday verebilir. Düşük güven otomatik kırpmayı durdurur.

5×5 Gauss çekirdeği küçük gürültüyü azaltırken sayfa sınırlarını korumak için başlangıç değeridir. Canny 50/150 eşikleri deney başlangıcıdır ve gerçek görüntülerle ayarlanır. Bu değerler başarı garantisi değildir.

### 1.3 Perspektif düzeltme · Planlandı

Köşeleri sol üstten başlayarak saat yönünde sırala. Karşılıklı kenar uzunluklarından çıktı ölçülerini çıkar. `cv2.getPerspectiveTransform` ve `cv2.warpPerspective` ile tam çözünürlüklü kaynağı düzelt. Sayfayı zorla A4 oranına çekme.

Girdi tam çözünürlüklü kaynak ve doğrulanmış dört köşedir. Dört nokta arasında homografi hesaplanır ve perspektif dönüşümü uygulanır. Çıktı üstten görünüşlü sayfadır. Yanlış köşe sayfa içeriğini keser. Kıvrımlı kâğıt düzlemsel dönüşümle tam düzelmez.

### 1.4 Ton ayarı ve filtreler · Planlandı

Renkli ve gri çıktı seçeneklerini koru. Renkli çizim içeren sayfayı eşikleme seçeneğinden bağımsız olarak renkli bırak.

| Yöntem | Girdi ve işlem | Çıktı | Somut sınırlama |
|---|---|---|---|
| Negatif | Gri yoğunluk $I$ alınır ve $I' = 255 - I$ uygulanır. NumPy dizisel çıkarma kullanılır. | Ters tonlu gri görüntü | Gölge ve gürültü de tersine döner, okunabilirlik artmayabilir |
| Parlaklık/kontrast | Yoğunluk $I$ alınır ve $I' = \operatorname{clip}(\alpha I + \beta, 0, 255)$ uygulanır. `np.clip` aralığı sınırlar. | Ayarlanmış gri veya renkli görüntü | Büyük $\alpha$ veya $\beta$ değerleri gölge veya parlak alan ayrıntısını kırpar |
| Median gürültü giderme | Görüntü ve 3×3 komşuluk verilir. `cv2.medianBlur` komşu değerlerin medyanını alır. | Azaltılmış tuz-biber gürültüsü | Büyük pencere ince yazıyı silebilir |
| Gaussian gürültü giderme | Görüntü ve küçük Gauss çekirdeği verilir. `cv2.GaussianBlur` yerel ağırlıklı ortalama alır. | Yumuşatılmış görüntü | İnce yazı ve kenarlar bulanıklaşabilir |
| Keskinleştirme | Görüntü ve bulanık kopya kullanılır. `cv2.GaussianBlur` ve `cv2.addWeighted` ile $I_{sharp} = I + \lambda (I - G_{\sigma} * I)$ uygulanır. | Belirginleştirilmiş kenarlar | Gürültü ve kenar haleleri büyüyebilir |
| Morfoloji | İkili görüntü ve 3×3 çekirdek kullanılır. `cv2.erode`, `cv2.dilate` ve `cv2.morphologyEx` erozyon, genişletme, açma veya kapama uygular. | Değiştirilmiş ön plan şekilleri | Beyaz ön plan erozyonda incelir, genişletmede kalınlaşır. Siyah yazı-beyaz zeminde görsel etki tersine döner |

İkili görüntülerde OpenCV, sıfır olmayan (genellikle beyaz, 255) pikselleri ön plan kabul eder. Siyah yazı beyaz zemin üzerindeyse morfolojik işlem beyaz zemine uygulanır: erozyon beyaz zemini daraltıp siyah yazıyı görsel olarak kalınlaştırır, genişletme beyaz zemini büyütüp siyah yazıyı inceltir. Beyaz yazı siyah zemindeyse beyaz yazı ön plandır: erozyon yazıyı inceltir, genişletme kalınlaştırır. Ön planın tersi üzerinde işlem yapmak için ikili görüntüyü tersine çevir.

Parlaklık/kontrast nötr başlar. Keskinleştirme ve morfoloji varsayılan olarak kapalıdır. Her yeni ayar kaynak görüntüden yeniden hesaplanır. 3×3 komşuluk küçük lekeleri azaltmak için başlangıçtır. OpenCV fonksiyonları ilgili algoritma uygulanırken testlerle birlikte seçilir.

### 1.5 Global, Otsu ve adaptif eşikleme · Planlandı

Aynı düzeltilmiş gri kaynak üç yöntemle aynı yakınlaştırmada karşılaştırılır.

| Yöntem | Çalışma mantığı ve başlangıç parametresi | Somut sınırlama |
|---|---|---|
| Global | Başlangıç eşiği 127'dir. `cv2.threshold` ile $I(x,y) > T$ sınıflandırması yapılır. | Eşit olmayan aydınlatma veya gölge sayfanın bir kısmını yanlış sınıflandırabilir |
| Otsu | `cv2.threshold(..., cv2.THRESH_OTSU)` histogramdan global $T$ seçer. Otsu, sınıf içi varyansı $\sigma_w^2(T) = \omega_0(T)\sigma_0^2(T) + \omega_1(T)\sigma_1^2(T)$ küçültür. | İki belirgin ton kümesi yoksa veya gölge dağılımı karmaşıksa eşik uygun olmayabilir |
| Adaptif Gaussian | `cv2.adaptiveThreshold` 21×21 komşuluk ve `C=10` kullanır. Yerel eşik $T(x,y) = (G_W * I)(x,y) - C$ olur. | Gürültü ve zemin dokusu yazı gibi görünebilir. İnce çizgiler değişebilir |

Girdi perspektifi düzeltilmiş gri sayfadır. Global yöntem tek eşik, Otsu histogramdan seçilmiş tek eşik, adaptif yöntem yerel eşik uygular. Çıktı üç ikili görüntüdür. Renkli görüntü modu ayrı tutulur. 21×21 pencere ve `C=10` başlangıç deney değerleridir. Eşikleme tek başına okunabilirliği garanti etmez.

### 1.6 Ara adımlar, histogram ve dışa aktarma · Planlandı

- Orijinal, kenarlar/köşe adayı, perspektif düzeltilmiş görüntü ve son çıktıyı gerçek ara görüntüler olarak göster.
- Orijinal gri görüntü ve seçili sonuç histogramlarını `cv2.calcHist` ile karşılaştır. $H(k)$ yoğunluk $k$ değerindeki piksel sayısıdır. Histogram uzamsal yerleşimi veya okunabilirliği tek başına ölçmez.
- Aynı piksel boyutlu sonuçtan JPEG ve PNG üret. Seçilen JPEG kalite değerini ve gerçek dosya boyutlarını göster. Küçük dosya boyutu tek başına daha iyi kalite demek değildir.
- PNG'yi küçültülmüş önizlemeden değil, tam çözünürlüklü kaynaktan yeniden çalıştırılan işlemlerle üret.

### 1. aşama test planı

Otomatik testler yükleme sınırlarını, gerçek formatı, EXIF yönünü, bozuk ve uyuşmayan dosyaları, köşe doğrulamasını, geometriyi ve görüntü dönüşümlerini kapsar. Sentetik testler algoritma davranışını denetler ve gerçek dünya doğruluğu iddiası taşımaz. Manuel kontroller düz/eğik/loş fotoğrafı, elle köşe düzeltmesini ve geri almayı, üç eşikleme çıktısını aynı yakınlaştırmada, histogramı, JPEG/PNG boyutlarını ve yeniden açılan PNG'yi kapsar.

## 2. aşama · Bilgisayar kamerası

- Kamera yalnızca “Kamerayı aç” eyleminde başlar. İzin reddedilince dosya yükleme çalışmaya devam eder.
- Algılama küçültülmüş karelerde yapılır. Yakalamada kameranın sunduğu yüksek çözünürlüklü kare kullanılır ve köşeler kaynak çözünürlükte doğrulanır.
- İstenen kamera yakalama çözünürlüğünü gerçek akış ayarları ve yakalanan kare boyutlarıyla karşılaştır. Kamera daha düşük çözünürlük sağlarsa gerçek değeri göster ve istenen çözünürlük uygulanmış gibi bildirme.
- İsteğe bağlı otomatik çekim, sayfanın yaklaşık bir saniye kararlı ve net olmasını ister. Hareket, bulanıklık veya kayıp köşe süreyi sıfırlar. Manuel çekim her zaman kullanılabilir.
- Aynı sayfanın yinelenen çekimini önle. Kamera kapanırken bütün akış izlerini durdur ve eski önizlemeyi temizle.

**Zamansal kararlılık algoritması.** Girdi ardışık karelerdeki dört köşe ve netlik ölçümüdür. Köşe hareketi görüntü köşegenine göre hesaplanır. Hareket yaklaşık bir saniye eşik altında ve sayfa net kalırsa çekim önerilir. Hızlı hareket, bulanıklık veya sayfa değişimi yanlış kararlılık oluşturabilir. Sayaç sıfırlanır.

Kamera izni reddi, boş masa, hareketli/sabit sayfa, farklı cihazların sunduğu kayıt çözünürlükleri, istenen ve gerçek kare boyutlarının eşleşmesi, tekrar çekim ve kamerayı kapatma test edilir. Gerçek cihazda denenmeyen adım raporda belirtilir.

## 3. aşama · Gerçek fotoğraflarla performans değerlendirmesi

Gerçek fotoğraf sonuçları sentetik sonuçlardan ayrı raporlanır. Özel fotoğraflar `data/evaluation/` altında tutulur ve Git'e eklenmez. Yalnızca açıkça onaylanmış, kişisel bilgi içermeyen fixture dosyaları sürüm kontrolüne alınabilir.

- Aynı beş sayfayı düz, eğik, gölgeli ve loş koşullarda çekerek 20 görüntü oluştur. Boş masa, ekran, kitap kapağı, boş çerçeve ve desenli yüzey gibi en az beş belgesiz görüntü ekle.
- Dört köşeyi elle etiketle. Köşe hatasını ve IoU değerini ölç. İlk hedef IoU ≥ 0,90 örnek oranıdır. Belge bulunamayan görüntüler paydaya dahil edilir.
- Başarısız örnekleri ve hata türlerini ayrıca raporla. Köşe hatası ve IoU için ortalamaları ve dağılımları ver. Yalnızca toplu başarı oranını raporlama.
- Belgesiz görüntülerde yanlış algılamaları, gerçek sayfalardaki elle düzeltme sayısını ve kırpılan metin satırlarını ayrıca raporla.
- Global, Otsu ve adaptif çıktıları aynı yakınlaştırmada karşılaştır. Histogram ve JPEG/PNG boyutlarını kaydet. Tek bir metrikten okunabilirlik sonucu çıkarma.
- Parametre ayarı görüntülerini değerlendirme görüntülerinden ayır. Örnek sayısı, yöntem, parametre, ortam ve doğrulanmamış koşulları raporla.

## 4. aşama · Çok sayfalı belge, geçmiş ve arşiv

FastAPI işlemleri yürütür, HTML/CSS/JavaScript düzenleme arayüzü sağlar ve SQLite belge metadatasını saklar. Özel görseller web üzerinden doğrudan yayımlanmayan `data/` altında tutulur.

| Kayıt | Bilgiler |
|---|---|
| Belge | Kimlik, başlık, taslak/arşiv durumu, oluşturma ve güncelleme zamanı |
| Sayfa | Kimlik, belge kimliği, sıra, orijinal, küçük önizleme, EXIF yönü, köşeler ve ayarlar |

- Geçmiş son güncellenen belgelerin görünümüdür. Arşive kaydetmek aynı dosyanın ikinci kopyasını oluşturmaz.
- Her sayfanın kaynağı ve ayarları ayrıdır. Düzenleme kaynak üzerinden yeniden üretilir. Yeniden açılışta sıra ve ayarlar geri gelir. Başarısız yazma önceki geçerli kaydı korur.
- Sayfaları sürükleyerek sırala. Seçili sayfayı JPEG veya PNG indir.
- Çok sayfalı PDF ekrandaki sırayı, sayfa yönünü ve oranını korur. PDF yeniden açılarak test edilir.

Test için A/B/C sayfalarını C/A/B sıralamasına getir, yalnız A'ya negatif uygula, kaydet ve uygulamayı yeniden başlat. Sırayı, ayarı, PDF'yi, tek sayfa çıktısını ve silme izolasyonunu doğrula.

## 5. aşama · Telefon galerisinden sayfa ekleme

Bilgisayarda “Telefondan ekle” seçilince etkin belgeye özel geçici yükleme sayfası açılır. Telefon aynı yerel ağdayken QR veya bağlantıyla yalnız o belgeye fotoğraf gönderir. Bilgisayardaki önizleme onaylanınca sayfaya eklenir.

- Yönetim ekranı localhost'ta kalır. Telefon için ayrı ve sınırlı yükleme uç noktası kullanılır.
- Güvenilir HTTPS, kısa ömürlü ve tek kullanımlık yetki, dosya doğrulama ve bağlantı iptali kullanılır. Telefon geçmişe veya arşive erişmez.
- İlk sürüm JPEG/PNG destekler. HEIC desteklenmiyorsa dönüştürme yönergesi gösterilir. Görseller harici servise gönderilmez.

Gerçek telefonda dikey/yatay fotoğraf, iptal, ağ kesintisi, süresi dolmuş bağlantı ve yinelenen gönderim senaryolarını test et. Başka belgeye erişim olmadığını doğrula.

### Ön deney ve öğrenme sırası

Eski ZIP'teki 10 sentetik görüntü test edilmiştir. Aşağıdaki tabloda, etiketlenmiş köşelerle belirlenen sayfa iç alanında ölçülen siyah piksel oranlarından dört seçilmiş görüntü örneği yer alır:

| Örnek | Global | Adaptif |
|---|---:|---:|
| Normal aydınlatma | %4,9 | %8,4 |
| Yoğun gölge | %7,0 | %8,2 |
| Düşük ışık | %97,5 | %7,7 |
| Tuz-biber gürültüsü | %5,9 | %10,2 |

Deney OpenCV 5.1.0 ve NumPy 2.3.1 ile yapılmıştır. Bilinen köşeler 620×820 çıktıya taşınmış, kenarlardan 15 piksel çıkarılmış ve siyah piksel oranı hesaplanmıştır. Bu sentetik ön deneydir. Oranlar okunabilirliği, metin doğruluğunu veya gerçek fotoğraf başarısını ölçmez. Önceki projenin 10/10 sonucu ScanVision için başarı oranı olarak kullanılmaz.

Öğrenme sırası görüntü edinimi ve filtreleme, kenar/kontur, eşikleme/morfoloji, negatif/kayıt ve canlı akışı kapsar. Laboratuvar bağlantıları Lab 2, 9, 10, 14, 16, 12, 13, 3, 5 ve 15'tir.

### Aşama sonu teslimi

Her aşama sonunda çalıştırma komutlarını, değişen dosyaları, test sonuçlarını, gözlenen başarısızlıkları ve doğrulanmayan noktaları raporla. Her anlamlı değişiklik için İngilizce Conventional Commit öner. Her aşama inceleme için durur. Commit ve push için kullanıcının açık onayı gerekir.

## English

**Personal project · Local use · Turkish interface**

### Project Scope

ScanVision is a web application that turns document photos into readable scans and explains its image-processing steps. Source filenames, code identifiers, code comments, and commit messages are in English. User communication and technical explanations are in Turkish. OCR, cloud synchronization, model training, and live phone-to-computer video are out of scope.

### User Scenario

Scan the first two pages of a three-page note on a desk with the computer camera. Add the third page from the phone gallery to the same document. Reorder pages by dragging, compare thresholding methods on a shadowed page, keep a color drawing in color, and archive the document as “Ders notları”. Export all three pages as one PDF and the selected page as JPEG or PNG. Restore the document and its settings after restarting the application.

### Interface Principles

- The interface is modern, minimal, professional, and responsive. Its initial palette uses navy, blue, white, and light gray.
- Store colors as semantic CSS variables. Apply light and dark themes to the same components in a later step.
- Turkish is the initial language. Keep component text ready for future Turkish and English localization.
- Show only actions that work in the current stage. Place advanced settings in an “Advanced” area.
- Make file selection, drag and drop, and upload progress/error states understandable and accessible with a keyboard, mouse, and touch input.
- The “Processing Steps” view shows actual intermediate images. Briefly explain each algorithm's input, operation, output, and a concrete failure case.

### Architecture and Technologies

| Technology | Use |
|---|---|
| Python, FastAPI, Uvicorn | Local application and HTTP API |
| HTML, CSS, vanilla JavaScript | Turkish responsive browser interface |
| Pillow | JPEG/PNG validation and EXIF orientation |
| OpenCV, NumPy | To be added for detection, geometry, and enhancement stages |
| SQLite | To be added for document and page metadata in the archive stage |
| Pytest, HTTPX2 | Python and FastAPI tests |

The first implementation step provides JPEG/PNG upload, preview, metadata, and error validation. It does not include image-processing algorithms, a camera, or a database. Add dependencies when their features begin. Runtime packages go in `requirements.txt` and test packages in `requirements-dev.txt`.

### Project Structure

```text
scanvision/
├── app/
│   ├── main.py
│   ├── static/
│   │   ├── index.html
│   │   ├── styles.css
│   │   └── app.js
│   └── imaging/            # Created as algorithms are implemented
├── tests/
├── data/                   # Local private content, excluded from Git
├── requirements.txt
├── requirements-dev.txt
├── AGENTS.md
├── PROJECT_PLAN.md
└── README.md
```

### Screen Flows

| Screen | User action | Application response |
|---|---|---|
| Home | Upload an image or later open the camera/history | Show only working actions |
| Upload and preview | Select or drag and drop JPEG/PNG | Validate it, apply EXIF orientation, and show format/size/resolution |
| Crop | Move corners or use the full photo | Show the selected corners and corrected page |
| Enhancement | Set color/grayscale/negative, tone, noise, sharpness, and threshold options | Show a result regenerated from the same source and method comparisons |
| Processing steps | Inspect intermediate results | Show actual intermediate images with explanations |
| Pages and archive | Add/reorder pages, name the document, and export | Preserve order and settings |

## Stage 1 · Turn One Photo into a Readable Page

This stage uses small, testable changes. **The first step is complete.** It includes the FastAPI shell, responsive Turkish interface, JPEG/PNG upload, drag and drop, preview, metadata, and error validation. Document detection, perspective correction, filters, camera, and database are outside this first step.

### 1.1 Upload and Validation · Complete

- Create `.venv`, install the packages in use, and keep application/test commands in the README.
- Validate JPEG/PNG format, file size, and decoded pixel count. Initial limits are 20 MiB and 40 megapixels.
- Apply EXIF orientation for display. Preserve the source file bytes.
- Show clear errors for empty, corrupt, unsupported, and extension/MIME/content-mismatched files.
- Process file bytes in memory through a bounded request stream. Do not write the file to disk.
- Show format, file size, and pixel resolution after orientation.

The input consists of JPEG/PNG bytes, a filename, and a MIME type. The operation bounds request size, decodes with Pillow, validates the actual format and pixel limit, and applies orientation to an in-memory image with `ImageOps.exif_transpose`. The output is validated metadata and a browser preview of the original file. Corrupt or truncated bytes cannot be decoded. The extension may not match the content, or a byte/pixel limit may be exceeded. The API returns a Turkish error.

### 1.2 Document Detection and Corner Selection · Planned

- Use a detection copy with a longest side of at most 1,200 pixels. Convert to grayscale, apply a 5×5 Gaussian blur, and start Canny at 50/150.
- Join broken edges with morphological closing. Find contours and create convex quadrilateral candidates with `approxPolyDP`.
- Score area, overlap of all four sides with the edge map, and proximity to image borders together. Do not accept the largest contour as the page automatically.
- When confidence is low, skip automatic cropping and ask the user to mark four corners.
- Map manually selected points from display coordinates to source coordinates while accounting for margins added to fit the image. Reject points outside the image and quadrilaterals that are duplicate, crossing, concave, or too small.

The input is a downscaled BGR image. The operation uses grayscale conversion, Gaussian blur, Canny, morphological closing, contour/polygon extraction, and candidate scoring. Planned OpenCV functions are `cv2.cvtColor`, `cv2.GaussianBlur`, `cv2.Canny`, `cv2.morphologyEx`, `cv2.findContours`, `cv2.approxPolyDP`, and `cv2.isContourConvex`. The output is four ordered high-confidence corners or a request for manual selection. A low-contrast white page, an occluded corner, a patterned background, or a desk edge can produce a false candidate. Low confidence prevents automatic cropping.

The 5×5 Gaussian kernel is an initial value intended to reduce small noise while preserving page edges. Canny thresholds 50/150 are starting values for experiments. Tune them on real images. These settings do not guarantee accuracy.

### 1.3 Perspective Correction · Planned

Order the corners clockwise from the top-left. Estimate output dimensions from opposite side lengths. Correct the full-resolution source with `cv2.getPerspectiveTransform` and `cv2.warpPerspective`. Do not force every image to A4 proportions.

The input is a full-resolution source and four validated corners. Compute a homography between the four points and apply a perspective transform. The output is a top-down page. Incorrect corners crop content. A planar transform cannot fully correct curved paper.

### 1.4 Tone Controls and Filters · Planned

Keep color and grayscale output modes. Preserve color drawings regardless of the selected thresholding option.

| Method | Input and operation | Output | Concrete limitation |
|---|---|---|---|
| Negative | Take grayscale intensity $I$ and apply $I' = 255 - I$. Use NumPy array subtraction. | Inverted grayscale image | Shadows and noise are inverted too, so readability may not improve |
| Brightness/contrast | Take intensity $I$ and apply $I' = \operatorname{clip}(\alpha I + \beta, 0, 255)$. `np.clip` limits the range. | Adjusted grayscale or color image | Large $\alpha$ or $\beta$ values clip detail in dark or bright areas |
| Median denoising | Give an image and a 3×3 neighborhood. `cv2.medianBlur` takes the median of neighboring values. | Reduced salt-and-pepper noise | A larger window can erase thin text |
| Gaussian denoising | Give an image and a small Gaussian kernel. `cv2.GaussianBlur` computes a local weighted average. | Smoothed image | Thin text and edges can blur |
| Sharpening | Use an image and a blurred copy. Apply $I_{sharp} = I + \lambda (I - G_{\sigma} * I)$ with `cv2.GaussianBlur` and `cv2.addWeighted`. | More distinct edges | Noise and edge halos can increase |
| Morphology | Use a binary image and a 3×3 kernel. `cv2.erode`, `cv2.dilate`, and `cv2.morphologyEx` apply erosion, dilation, opening, or closing. | Changed foreground shapes | White foreground shrinks under erosion and grows under dilation. The visible effect on black text against white is the opposite |

For binary images, OpenCV treats nonzero pixels (usually white, 255) as foreground. With black text on a white background, morphology acts on the white background: erosion shrinks the background and makes the black text appear thicker, while dilation grows the background and makes the black text thinner. With white text on a black background, the white text is foreground: erosion makes it thinner and dilation makes it thicker. Invert the binary image to operate on the opposite foreground.

Brightness/contrast starts neutral. Sharpening and morphology are off by default. Recompute each setting from the source image. A 3×3 neighborhood is an initial choice for reducing small specks. Select OpenCV functions alongside tests when each algorithm is implemented.

### 1.5 Global, Otsu, and Adaptive Thresholding · Planned

Compare all three methods on the same perspective-corrected grayscale source at the same zoom level.

| Method | Operation and initial parameters | Concrete limitation |
|---|---|---|
| Global | The initial threshold is 127. Classify $I(x,y) > T$ with `cv2.threshold`. | Uneven light or shadows can misclassify part of the page |
| Otsu | `cv2.threshold(..., cv2.THRESH_OTSU)` selects global $T$ from the histogram. Otsu minimizes within-class variance $\sigma_w^2(T) = \omega_0(T)\sigma_0^2(T) + \omega_1(T)\sigma_1^2(T)$. | The threshold may be unsuitable when there are not two distinct tone groups or shadows are complex |
| Adaptive Gaussian | `cv2.adaptiveThreshold` uses a 21×21 neighborhood and `C=10`. The local threshold is $T(x,y) = (G_W * I)(x,y) - C$. | Noise and paper texture may look like text. Thin lines may change |

The input is a perspective-corrected grayscale page. Global uses one threshold, Otsu selects one threshold from the histogram, and adaptive uses local thresholds. The output is three binary images. Keep color mode separate. The 21×21 window and `C=10` are initial experimental values. Thresholding alone does not guarantee readability.

### 1.6 Intermediate Steps, Histograms, and Export · Planned

- Show the original, edges/corner candidates, perspective-corrected image, and final result as actual intermediate images.
- Compare grayscale histograms for the original and selected result with `cv2.calcHist`. $H(k)$ is the number of pixels with intensity $k$. A histogram does not show spatial arrangement or measure readability by itself.
- Encode JPEG and PNG from the same result at the same pixel dimensions. Show the selected JPEG quality and actual file sizes. A smaller file alone does not mean better quality.
- Generate PNG from a pipeline rerun on the full-resolution source instead of the downscaled preview.

### Stage 1 Test Plan

Automated tests cover upload limits, actual format, EXIF orientation, corrupt and mismatched files, corner validation, geometry, and image transforms. Synthetic tests check algorithm behavior and do not claim real-world accuracy. Manual checks cover flat/tilted/dim photos, manual corner adjustment and undo, all three threshold outputs at the same zoom, histograms, JPEG/PNG sizes, and reopening the PNG.

## Stage 2 · Desktop Camera

- Start the camera only after the user selects “Open camera”. File upload remains available if permission is denied.
- Detect on downscaled frames. Capture a high-resolution frame supplied by the camera and validate corners at source resolution.
- Compare the requested camera capture resolution with the actual stream settings and captured frame dimensions. Show the actual resolution when the camera provides less and do not report the request as applied.
- Optional automatic capture requires a stable, sharp page for about one second. Movement, blur, or a lost corner resets the timer. Manual capture is always available.
- Prevent duplicate capture of the same page. Stop all camera tracks and clear the old preview when the camera closes.

**Temporal stability algorithm.** Input consists of four corners across consecutive frames and a sharpness measurement. Measure corner movement relative to the image diagonal. Recommend capture when movement stays below the threshold for about one second and the page remains sharp. Fast movement, blur, or a page change can cause false stability. Reset the counter.

Test permission denial, an empty desk, moving/stable pages, capture resolutions offered by different devices, requested versus actual frame dimensions, duplicate capture, and camera shutdown. Report steps not tested on a real device.

## Stage 3 · Real-Photo Performance Evaluation

Report real-photo results separately from synthetic results. Keep private photos under `data/evaluation/` and out of Git. Add fixtures to version control only when explicitly approved and free of personal information.

- Create 20 photos by capturing the same five pages flat, tilted, shadowed, and in low light. Add at least five negative scenes such as an empty desk, screen, book cover, empty frame, and patterned surface.
- Label all four corners. Measure corner error and quadrilateral IoU. The initial target is the share of samples with IoU ≥ 0.90. Keep images with no detected document in the denominator.
- Report failed samples and failure types. Report means and distributions for corner error and IoU, not only an aggregate success rate.
- Report false detections on negative scenes, manual correction count on real pages, and cropped text lines separately.
- Compare global, Otsu, and adaptive outputs at the same zoom. Record histograms and JPEG/PNG sizes. Do not infer readability from one metric.
- Separate tuning images from evaluation images. Report sample count, method, parameters, environment, and unverified conditions.

## Stage 4 · Multi-Page Documents, History, and Archive

FastAPI handles application logic, HTML/CSS/JavaScript provides the editor, and SQLite stores document metadata. Keep private images under `data/`, outside directly served web paths.

| Record | Fields |
|---|---|
| Document | ID, title, draft/archive status, creation and update times |
| Page | ID, document ID, order, original, thumbnail, EXIF orientation, corners, and settings |

- History shows recently updated documents. Archiving a document does not duplicate its files.
- Keep each page source and settings separately. Regenerate edits from the source. Restore order and settings after reopening. Failed writes preserve the last valid record.
- Reorder pages by dragging. Export the selected page as JPEG or PNG.
- Preserve page order, orientation, and proportions in a multi-page PDF. Reopen the PDF as a test.

For the test, reorder A/B/C to C/A/B, apply negative only to A, save, and restart the application. Verify order, settings, PDF, single-page export, and delete isolation.

## Stage 5 · Add a Page from the Phone Gallery

Selecting “Add from phone” on the computer opens a temporary upload page scoped to the active document. A phone on the same local network sends a photo through a QR code or link. Add the page after preview approval on the computer.

- Keep the management interface on localhost. Use a separate restricted upload endpoint for the phone.
- Use trusted HTTPS, short-lived single-use access, file validation, and revocation. The phone cannot access history or the archive.
- Support JPEG/PNG initially. Show conversion guidance if HEIC is unsupported. Do not send images to an external service.

Test portrait/landscape phone photos, cancellation, network interruption, an expired link, and duplicate submission. Verify that other documents cannot be accessed.

### Preliminary Experiment and Learning Order

Ten synthetic images from the legacy ZIP were tested. The table below shows four selected image examples of black-pixel ratios measured inside the page area defined by labeled corners:

| Example | Global | Adaptive |
|---|---:|---:|
| Normal lighting | 4.9% | 8.4% |
| Heavy shadow | 7.0% | 8.2% |
| Low light | 97.5% | 7.7% |
| Salt-and-pepper noise | 5.9% | 10.2% |

The experiment used OpenCV 5.1.0 and NumPy 2.3.1. Known corners were warped to a 620×820 image, a 15-pixel border was excluded, and the black-pixel ratio was computed. This is a synthetic preliminary experiment. The ratios do not measure readability, text accuracy, or real-photo performance. The legacy project's 10/10 result is not a ScanVision success rate.

Study image capture and filtering, then edges/contours, thresholding/morphology, negative/export, and live capture. The related lab topics are Labs 2, 9, 10, 14, 16, 12, 13, 3, 5, and 15.

### Milestone Handoff

At the end of each stage, report run commands, changed files, test results, observed failures, and unverified points. Suggest an English Conventional Commit for each meaningful change. Pause for review after every stage. Commit and push only with the user's explicit approval.
