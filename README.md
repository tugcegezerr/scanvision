# ScanVision

ScanVision, belge fotoğraflarını okunaklı taramalara dönüştürmek için geliştirilen yerel ve Türkçe bir web uygulamasıdır.

## Mevcut özellikler

- JPEG ve PNG dosyası seçme veya sürükleyip bırakma
- Görüntü biçimi, EXIF yönü, çözünürlük ve dosya boyutu doğrulaması
- Orijinal görüntü önizlemesi ve dosya bilgilerinin gösterilmesi
- Responsive, lacivert ve mavi ağırlıklı başlangıç arayüzü

Görüntüler bu aşamada diske kaydedilmez. Sunucu yüklenen dosyayı doğrulamak için bellekte okur; tarayıcı orijinal dosya üzerinden önizleme gösterir. Belge algılama, perspektif düzeltme, filtreler, kamera, arşiv ve PDF henüz uygulamada yoktur.

## Gereksinimler

- Python 3.13 veya uyumlu güncel Python 3 sürümü
- Windows PowerShell örnekleri aşağıdadır. Sanal ortam `.venv` içinde oluşturulur.

## Kurulum ve çalıştırma

Proje kökünde:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Tarayıcıda `http://127.0.0.1:8000` adresini açın. Uygulamayı durdurmak için terminalde `Ctrl+C` kullanın.

## Testler

Geliştirme ve test bağımlılıklarını kurup testleri çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

Test görselleri çalışma sırasında bellekte üretilir; kişisel veya görsel fixture dosyaları depoda tutulmaz.

## İlk adımın sınırları

Yalnızca JPEG/PNG doğrulaması vardır. Dosya boyutu en fazla 20 MiB, açılmış görüntü en fazla 40 megapiksel olabilir. Yön bilgisi görüntüleme ölçülerine uygulanır; yüklenen kaynak dosyanın baytları değiştirilmez. Bu değerler `app/main.py` içindeki sabitlerden ayarlanır.

## Geliştirme yol haritası

1. Tek fotoğrafta köşe algılama, elle düzeltme, perspektif, iyileştirme ve karşılaştırmalı dışa aktarma
2. Bilgisayar kamerası ve manuel/isteğe bağlı sabit çekim
3. Gerçek fotoğraflarla, sentetik sonuçlardan ayrı performans değerlendirmesi
4. Çok sayfalı belgeler, yerel arşiv, JPEG/PNG ve PDF dışa aktarma
5. Etkin belgeye sınırlı telefon fotoğrafı yükleme

Güncel tasarım, algoritmalar ve aşama testleri için [PROJECT_PLAN.md](PROJECT_PLAN.md) dosyasına bakın.
