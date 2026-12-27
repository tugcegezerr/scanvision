# ScanVision – Smart Document Scanner & Image Enhancer

**Kişisel proje · İlk sürüm için geliştirme planı**

Proje kökü ve GitHub depo adı `scanvision`. Arayüzün ilk dili Türkçe. Kaynak dosya adları, değişkenler, işlevler ve commit mesajları İngilizce olacak. Bu belge tasarımı ve eski örnekler üzerinde yapılan bir ön deneyi içeriyor. Uygulama geliştirme aşamaları henüz başlamadı.

## VS Code’da Codex için ilk mesaj

> AGENTS.md ve PROJECT_PLAN.md dosyalarını oku. Açık scanvision klasörünü proje kökü olarak kullan. İç içe proje oluşturma. Eski smart-document-scanner klasörü erişilebilir durumdaysa onu sadece referans olarak incele. Önce klasör yapısını, ilk aşamada gerekli kütüphaneleri, küçük geliştirme adımlarını ve her adımın testini Türkçe açıkla. Henüz dosya değiştirme, commit veya push yapma.

## İlk aşamayı başlatmak için

> İlk aşamaya başla. Fotoğraf yükleme ve orijinal görüntüyü önizleme ile sınırlı ilk adımı uygula. İlk adım çalışınca test et, nasıl çalıştıracağımı ve görüntünün hangi işlemlerden geçtiğini anlat. Bir İngilizce commit mesajı öner ve sonraki adım için bekle.

## Kullanım senaryosu

Masadaki üç sayfalık notun ilk iki sayfasını bilgisayar kamerasıyla tara. Üçüncü sayfayı telefon galerisinden aynı belgeye gönder. Yanlış sıradaki sayfayı sürükleyerek taşı. Gölgeli sayfaya adaptif eşikleme uygula, renkli çizim olan sayfayı renkli bırak. Belgeyi “Ders notları” adıyla arşivle. Üç sayfayı tek PDF olarak, seçtiğin sayfayı da JPEG veya PNG olarak indir. Uygulamayı yeniden açtığında belgeyi bulabilmeli ve orijinalden tekrar düzenleyebilmelisin.

**Verilen kararlar** — Bilgisayarda canlı kamera, telefondan fotoğraf yükleme, uygulama içinde geçmiş ve arşiv, JPEG, PNG ve çok sayfalı PDF.

**Önerilen varsayımlar** — Türkçe web arayüzü ve tek kişilik yerel kullanım. Kayıtların ana kopyası bilgisayarda durur. Telefon yalnızca o an açık olan belgeye fotoğraf gönderir. Telefon kamerasından canlı yayın, OCR, bulut eşitleme ve model eğitimi ilk sürümün dışında.

## Ekranlar ve davranışlar

| Ekran | Kullanıcının yaptığı işlem | Uygulamanın tepkisi |
|---|---|---|
| Başlangıç | Yeni tarama başlatır veya geçmişten seçer. | “Fotoğraf yükle”, “Kamerayı aç” ve “Telefondan ekle” seçenekleriyle son belgeleri gösterir. |
| Yakalama | Sayfayı kameraya tutar. | Köşeleri çizer. “Dört köşeyi göster”, “Sabit tut” veya “Çekime hazır” mesajı verir. Elle çekim her zaman erişilebilir. |
| Kırpma | Köşeleri sürükler, gerekirse döndürür. | Seçilen alanı ve düzeltilmiş görüntüyü gösterir. “Tüm fotoğrafı kullan” ve “Sıfırla” sunar. |
| İyileştirme | Renkli, gri, global, adaptif ya da negatif seçer. | Büyük önizlemeyi günceller. “Karşılaştır” aynı sayfayı iki yöntemle, aynı yakınlaştırmada gösterir. |
| Sayfalar | Ekleme, sıralama, yeniden çekme veya çıkarma işlemi yapar. | Küçük önizlemeleri numaralandırır. Ayarlar yalnızca seçili sayfaya uygulanır. |
| Geçmiş ve arşiv | Arar, yeniden açar, adlandırır, indirir veya siler. | Başlık, tarih, kapak ve sayfa sayısını gösterir. Silme öncesi belgenin adını ve sayfa sayısını sorar. |

İlk ekranda yalnızca o aşamada çalışan eylemleri göster. Teknik parametreleri “Gelişmiş” bölümünde tut. Algoritmayı öğrenmek isteyen kullanıcı “İşlem adımları” bölümünde orijinal, kenarlar, dört köşe, düzeltilmiş sayfa ve sonucun her birini kısa bir açıklamayla görebilsin.

## 1. aşama · Bir fotoğraftan okunaklı sayfaya

1. JPEG veya PNG dosyasını doğrula, yön bilgisini uygula. Orijinali değiştirme. Bozuk veya desteklenmeyen dosyada anlaşılır hata ver. Dosya boyutu ve açılmış piksel sayısı için sınır koy.
2. Tespit için uzun kenarı en fazla 1.200 piksel olan bir kopya hazırla. Griye dönüştür, 5 × 5 Gauss filtresiyle gürültüyü azalt, Canny ile kenarları bul. Başlangıç eşikleri 50 ve 150 olsun.
3. Kopuk çizgileri morfolojik kapama ile birleştir. Konturları bul, çokgen yaklaşımıyla dışbükey dörtgenleri seç. Alanı, kenarların gerçekten çizgilerle örtüşmesini ve görüntü sınırına yapışmayı birlikte değerlendir. En büyük dikdörtgeni doğrudan belge kabul etme.
4. Güven düşükse otomatik kırpma yapma. “Belgenin dört köşesini işaretle” yönlendirmesini göster. Dört köşe fotoğrafın içinde kalmalı. Çapraz, çakışık ya da çok küçük seçimleri reddet. Görüntü ekrana sığdırılırken oluşan kenar boşluklarını hesaba kat.
5. Köşeleri sol üstten başlayarak saat yönünde sırala ve tam çözünürlüklü kaynağa geri taşı. Karşılıklı kenar uzunluklarından çıktı ölçülerini tahmin et. `getPerspectiveTransform` ve `warpPerspective` ile düzelt. Her görüntüyü zorla A4 oranına çekme.
6. Aynı düzeltilmiş griden iki çıktı üret. Global yöntem bütün sayfaya tek eşik uygular. Adaptif yöntem her pikselin yakın çevresine göre karar verir. Başlangıç için global eşik 127, adaptif Gauss penceresi 21 × 21, C değeri 10 olsun. Bunlar ayarlanabilir deney değerleridir.
7. Renkli ve gri seçeneklerini koru. Negatif için `255 − gri` uygula. Gürültülü görüntülerde isteğe bağlı 3 × 3 medyan filtresi sun. İnce yazıyı silebilecek işlemleri varsayılan olarak kapalı tut. PNG çıktısını önizlemeden değil, kaynak görüntüden üret.

**İlk aşamanın testi** — Düz, eğik ve loş örnekleri ayrı ayrı aç. Aynı köşelerle iki eşikleme sonucunu üret. Elle köşe değişikliğini geri al. Köşe bulunmadığında elle seçimi tamamla. PNG’yi yeniden açarak boyutunu, yönünü ve orijinalin değişmediğini kontrol et. İki ayrı sekmenin görüntüleri birbirini değiştirmemeli.

## 2. aşama · Bilgisayar kamerası

- Kamerayı yalnızca “Kamerayı aç” ile başlat. Bilgisayarda uygulamayı localhost üzerinden çalıştır. Kullanıcı izin vermezse doğrudan dosya yükleme akışına dön. [MDN kamera erişimi](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia)
- Algılamayı küçültülmüş karelerde yap. Çekim anında kameranın o anda sunduğu yüksek çözünürlüklü kareyi al. Eski web sürümünde 640 piksel genişliğindeki önizleme kaydediliyordu. Yeni sürümde bunun yerine kaynak kare üzerinde köşeleri yeniden doğrula.
- Otomatik çekimi isteğe bağlı yap. İlk denemede dört köşe yaklaşık bir saniye boyunca görüntü köşegeninin %1’inden az yer değiştirdiğinde ve sayfa netken çek. Bulanıklık, hareket ya da kayıp köşe olduğunda süreyi sıfırla. Bu sınırları gerçek kamerada ayarla.
- Aynı sayfanın ikinci kez çekilmesini engelle. Onay veya “Sonraki sayfa” komutuyla devam et. Kamera kapanınca akıştaki tüm izleri durdur. Belge kaybolduğunda önceki önizlemeyi temizle.

**Kontrol** — Kamera reddi, hareketli sayfa, boş masa, sabit sayfa, tekrar çekim ve kamerayı kapatma senaryolarını dene. Otomatik çekim sayısını ve kayıt çözünürlüğünü yaz. Gerçek cihazda denenmeyen adımı işaretle.

## 3. aşama · Çok sayfalı belge, geçmiş ve arşiv

Python ve FastAPI işlemleri yürütür. HTML, CSS ve JavaScript düzenleme ekranını sağlar. SQLite belge bilgilerini tutar. Görselleri bilgisayarda, web üzerinden doğrudan yayımlanmayan bir veri klasöründe sakla. PDF için Pillow veya uygun bir PDF kitaplığı seç.

| Kayıt | Tutulacak bilgiler |
|---|---|
| Belge | Kimlik, başlık, taslak veya arşiv durumu, oluşturma ve güncelleme zamanı |
| Sayfa | Kimlik, belge kimliği, sıra, orijinal dosya, küçük önizleme, köşeler, yön, filtre ve eşik ayarları |

- Geçmiş, en son güncellenen belgeleri gösteren bir görünümdür. “Arşive kaydet” taslağı adlandırıp kalıcı belge olarak işaretler. Aynı dosyayı geçmiş ve arşiv için iki kez kopyalama. Taslak kaydı yapıldığında kullanıcıya göster.
- Her sayfanın kaynağını ve ayarlarını ayrı tut. Her düzenleme kaynaktan yeniden üretilsin. Yeniden açıldığında aynı sıralama ve ayarlar geri gelsin. Başarısız kayıtta önceki geçerli sürüm korunsun.
- Seçili sayfayı JPEG ve PNG olarak aynı piksel boyutunda kodla. JPEG kalite değerini ve iki dosyanın gerçek boyutunu yan yana göster. Küçük dosyayı otomatik olarak üstün ilan etme. Harf kenarlarına yakınlaştırılabilsin.
- PDF’ye tüm sayfaları ekrandaki sırayla koy. Her sayfanın yönünü ve oranını koru. Bellek tüketimini izleyerek sayfaları tek tek hazırla. PDF’ye yeniden açma testi yap.

**Kontrol** — A, B, C sayfalarını C, A, B olarak sırala. Yalnız A’ya negatif uygula. Kaydet ve uygulamayı yeniden başlat. Sırayı, filtreyi, üç sayfalık PDF’yi ve tek sayfa indirmelerini kontrol et. Deneme belgesini silince diğer belgelerin korunduğunu doğrula.

## 4. aşama · Telefon galerisinden sayfa ekleme

Bilgisayarda “Telefondan ekle” seçilince yalnızca etkin belgeye ait geçici bir yükleme sayfası aç. Telefon aynı yerel ağdayken QR kod veya kısa bağlantıyla bu sayfaya ulaşsın. Galeriden seçilen fotoğraf bilgisayarda önizlemeye gelsin. Kullanıcı onayladığında yeni sayfa eklensin. Telefona geçmişi veya arşivi açma.

Yönetim ekranını localhost üzerinde tut. Telefon yüklemesini ayrı ve sınırlı bir uçtan sun. Güvenilir HTTPS bağlantısı, kısa ömürlü ve tek kullanımlık yükleme yetkisi ile dosya doğrulaması kullan. Telefon eşleştirmesi kapanınca bağlantıyı geçersiz kıl. Harici servise yükleme yapma. İlk sürümde JPEG ve PNG desteğini açıkça belirt. HEIC desteği yoksa anlaşılır bir dönüştürme önerisi göster.

**Kontrol** — Gerçek telefonda dikey ve yatay fotoğraf, iptal, ağ kesintisi, süresi geçmiş bağlantı ve yinelenen gönderimi dene. Telefon bağlantısından başka belgeye erişilemediğini doğrula. Yerel bağlantı kurulamadığında bilgisayardan dosya yükleme kullanılabilir kalsın.

## Ön deney · Loş sayfada hangi yöntem neyi değiştiriyor?

Eski ZIP içindeki on yapay görüntüde, etiketlenmiş köşeler kullanılarak bağımsız bir eşikleme deneyi yapıldı. Aşağıda dört örnek var. Sütunlar sayfanın iç bölgesinde siyah olan piksel oranını gösterir.

| Örnek | Global | Adaptif |
|---|---:|---:|
| Normal aydınlatma | %4,9 | %8,4 |
| Yoğun gölge | %7,0 | %8,2 |
| Düşük ışık | %97,5 | %7,7 |
| Tuz-biber gürültüsü | %5,9 | %10,2 |

Loş örnekte tek eşik, sayfanın neredeyse tamamını siyaha çevirdi. Adaptif yöntemde bu sorun azaldı. Gürültülü örnekte fazladan siyah noktalar da oluşabilir. Siyah piksel oranı tek başına okunabilirliği, metin doğruluğunu veya köşe tespit başarısını ölçmez.

**Deneyi tekrarlama** — OpenCV 5.1.0 ve NumPy 2.3.1 kullanıldı. ZIP’teki `ornekler/test_seti/ground_truth.json` dosyasından dört köşeyi al. JPEG’i doğrudan gri oku. Referans köşeleri (0,0), (619,0), (619,819), (0,819) noktalarına taşı. 620 × 820 piksel çıktı üzerinde 1. aşamadaki iki eşiklemeyi ek filtre olmadan çalıştır. Dört kenardan 15’er piksel dışarıda bırak. Her çıktıda sıfır değerli piksel sayısını kalan toplam piksel sayısına böl ve 100 ile çarp.

## Gerçek görüntü testi ve öğrenme sırası

Model eğitimi gerekmiyor. Başlangıç için eski ZIP’teki on yapay örneği koru. Aynı beş gerçek sayfayı düz, eğik, gölgeli ve loş koşullarda çekerek 20 fotoğraf oluştur. Ayrıca boş masa, ekran, kitap kapağı, boş çerçeve ve desenli yüzey gibi beş belgesiz görüntü kullan. Bunlar planlanan testlerdir.

- Dört köşeyi elle etiketle. Tespit edilen alan ile gerçek alanın kesişimini birleşimine bölerek örtüşmeyi ölç. İlk hedef olarak 0,90 ve üzerindeki örnekleri say. Belge bulunamayan örnekleri paydada tut.
- Belgesiz görüntülerde yanlış otomatik çekimleri, gerçek sayfalarda elle düzeltme sayısını ve kırpılan metin satırlarını ayrıca kaydet. Yapay ve gerçek örnekleri ayrı raporla. Parametre ayarında kullanılan fotoğrafları son değerlendirmeden ayır.
- Laboratuvar föyünde önce Lab 2, 9 ve 10 ile görüntü edinimi ve filtrelemeyi incele. Lab 14 ve 16 ile kenar ve konturlara, Lab 12 ve 13 ile eşikleme ve morfolojiye geç. Lab 3 ve 5 negatif ve kayıt işlemlerine, Lab 15 canlı akıştaki hareketi anlamaya yardımcı olur. Dört köşenin zamana göre kararlılığı bu projeye özgü bir uygulamadır.

**Her aşamanın sonunda** çalıştırma komutunu, değişen dosyaları, gözlenen sonucu ve henüz doğrulanmamış noktaları kaydet. Eski rapordaki 10/10 algılama sayısını yeni ürünün başarı oranı olarak kullanma.
