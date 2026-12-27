[Türkçe](#türkçe) · [English](#english)

# ScanVision – Smart Document Scanner & Image Enhancer

## Türkçe

### Proje hakkında

ScanVision, belge fotoğraflarını okunaklı taramalara dönüştürmek için geliştirilen yerel bir web uygulamasıdır. Kullanıcı arayüzünün dili Türkçedir.

### Projenin amacı

Amaç, görüntü işleme algoritmalarını adım adım öğrenirken kişisel belgeleri bilgisayarda yerel olarak işleyen, test edilebilir ve sürdürülebilir bir belge tarayıcı geliştirmektir.

### Mevcut özellikler

- JPEG ve PNG dosyası seçme veya sürükleyip bırakma
- Görüntü biçimi ve dosya boyutunu doğrulama, EXIF yönünü dikkate alarak çözünürlüğü gösterme
- Orijinal dosyanın tarayıcıda önizlenmesi
- Türkçe, farklı ekran boyutlarına uyumlu, lacivert/mavi/beyaz/açık gri tasarımlı başlangıç ekranı
- En fazla 20 MiB dosya boyutu ve 40 megapiksel görüntü boyutu

### Planlanan özellikler

- Belge köşelerini algılama ve elle düzenleme, perspektif düzeltme
- Negatif, parlaklık/kontrast, gürültü giderme, keskinleştirme ve morfoloji
- Global, Otsu ve adaptif eşikleme yöntemlerini karşılaştırma
- İşlem adımlarını ve histogramları görselleştirme
- JPEG ve PNG dosya boyutu karşılaştırması ve PNG dışa aktarma
- Bilgisayar kamerasıyla görüntü yakalama ve gerçek fotoğraflarla performans değerlendirmesi
- Çok sayfalı yerel arşiv, PDF ve telefon üzerinden etkin belgeye fotoğraf ekleme

### Kullanılan teknolojiler

| Durum | Teknolojiler |
|---|---|
| Mevcut | Python, FastAPI, Uvicorn, Pillow, HTML, CSS, JavaScript |
| Geliştirme ve test | Pytest, HTTPX2 |
| Planlanan | OpenCV, NumPy, SQLite ve PDF üretim desteği |

Yalnızca mevcut uygulamanın kullandığı paketler `requirements.txt` içinde tutulur. Test paketleri `requirements-dev.txt` içindedir.

### Görüntü işleme algoritmaları

Belge algılama, perspektif düzeltme ve filtreleme henüz uygulanmadı. Yükleme doğrulaması Pillow ile dosyayı çözümler, gerçek biçimini ve boyut sınırlarını denetler, EXIF yönünü hesaba katan piksel ölçülerini bildirir. Tarayıcı seçilen kaynak dosyanın önizlemesini gösterir. Kaynak dosyanın içeriği değiştirilmez.

Planlanan algoritmalar, parametreler, girdiler, çıktılar ve başarısızlık durumları [PROJECT_PLAN.md](PROJECT_PLAN.md) içinde açıklanmıştır.

### Proje mimarisi

FastAPI statik arayüz dosyalarını sunar ve yüklenen dosyayı sınırlandırılmış istek akışından belleğe alarak doğrular. Pillow JPEG/PNG içeriğini açar ve üst veriyi döndürür. Tarayıcı `URL.createObjectURL` ile kaynak dosyanın önizlemesini gösterir. İlk adımda görüntüler kalıcı olarak kaydedilmez.

### Klasör yapısı

```text
scanvision/
├── app/
│   ├── main.py
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── app.js
├── tests/
│   └── test_upload.py
├── requirements.txt
├── requirements-dev.txt
├── AGENTS.md
├── PROJECT_PLAN.md
└── README.md
```

Görüntü işleme modülleri ve belge deposu ilgili geliştirme aşamalarında eklenecektir. `.venv`, önbellekler ve yerel `data/` içerikleri Git dışında tutulur.

### Kurulum

Python 3.13 ile doğrulanmıştır. PowerShell'de aşağıdaki komutları proje kökünden çalıştırın.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Uygulamayı çalıştırma

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Tarayıcıda `http://127.0.0.1:8000` adresini açın. Sunucuyu durdurmak için terminalde `Ctrl+C` kullanın.

### Kullanım

1. JPEG veya PNG dosyasını “Görselinizi yükleyin” alanına sürükleyin ya da bu alana tıklayıp dosyayı seçin.
2. Doğrulama başarılı olduğunda önizlemeyi, görüntünün gerçek biçimini, piksel boyutlarını ve dosya boyutunu inceleyin.
3. Dosya bozuksa, desteklenmiyorsa veya sınırları aşıyorsa ekranda gösterilen hata mesajını okuyun.

Bu aşamada kırpma, filtreleme, kamera, arşiv ve dışa aktarma eylemleri mevcut değildir.

### Testler

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

Testler JPEG/PNG üst verisini, EXIF yönünü, dosya adının güvenli biçimde ayıklanmasını, bozuk dosyaları, dosya uzantısı/içerik ve MIME türü/içerik uyuşmazlıklarını, bayt/piksel sınırlarını ve statik dosyaları kontrol eder. Test görüntüleri çalışma sırasında bellekte oluşturulur. Bu testler gerçek fotoğraflardaki tarama doğruluğunu ölçmez.

### Geliştirme yol haritası

1. Tek fotoğrafta belge algılama, köşe düzenleme, perspektif düzeltme, iyileştirme ve çıktı karşılaştırmaları
2. Bilgisayar kamerası ve manuel veya isteğe bağlı sabit çekim
3. Sentetik testlerden ayrı gerçek fotoğraf performans değerlendirmesi
4. Çok sayfalı belge, yerel arşiv, JPEG/PNG ve PDF dışa aktarma
5. Etkin belgeye sınırlı telefon fotoğrafı yükleme

### Gizlilik ve veri saklama

İlk adımda dosya baytları doğrulama isteği sırasında bellekte işlenir. Kaynak dosya ve önizleme diske yazılmaz. Gelecekte özel görüntüler, geçici yüklemeler, veritabanları ve dışa aktarılan dosyalar `data/` altında tutulacak ve Git’e eklenmeyecektir. Belge içeriği uygulama günlüklerine yazılmaz.

### Geliştirici

Tuğçe Gezer · [GitHub](https://github.com/tugcegezerr)

## English

### About the Project

ScanVision is a local web application for turning document photos into readable scans. Its user interface is in Turkish.

### Project Objectives

The goal is to build a testable and maintainable document scanner that processes personal documents locally while learning image-processing algorithms step by step.

### Current Features

- Select or drag and drop JPEG and PNG files
- Validate image format and file size, and report dimensions that account for EXIF orientation
- Preview the original file in the browser
- Turkish landing page that adapts to different screen sizes and uses navy, blue, white, and light gray
- Maximum file size of 20 MiB and maximum image size of 40 megapixels

### Planned Features

- Detect and manually adjust document corners, then correct perspective
- Negative, brightness/contrast, denoising, sharpening, and morphology
- Compare global, Otsu, and adaptive thresholding methods
- Visualize processing stages and histograms
- Compare JPEG and PNG file sizes and export PNG files
- Desktop camera capture and performance evaluation on real photos
- Multi-page local archive, PDF export, and phone uploads that add photos to the active document

### Technologies Used

| Status | Technologies |
|---|---|
| Current | Python, FastAPI, Uvicorn, Pillow, HTML, CSS, JavaScript |
| Development and testing | Pytest, HTTPX2 |
| Planned | OpenCV, NumPy, SQLite, and PDF generation support |

`requirements.txt` contains only packages used by the current application. Test packages are listed in `requirements-dev.txt`.

### Image Processing Algorithms

Document detection, perspective correction, and filtering are not implemented yet. Upload validation uses Pillow to decode the file, verify its actual format and size limits, and report pixel dimensions that account for EXIF orientation. The browser previews the selected source file without modifying its contents.

Planned algorithms, parameters, inputs, outputs, and failure cases are documented in [PROJECT_PLAN.md](PROJECT_PLAN.md).

### Project Architecture

FastAPI serves the static interface files and validates uploads from a bounded request stream in memory. Pillow opens JPEG/PNG content and returns metadata. The browser previews the source file with `URL.createObjectURL`. The first step does not persist images.

### Project Structure

```text
scanvision/
├── app/
│   ├── main.py
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── app.js
├── tests/
│   └── test_upload.py
├── requirements.txt
├── requirements-dev.txt
├── AGENTS.md
├── PROJECT_PLAN.md
└── README.md
```

Image-processing modules and document storage will be added in their respective development stages. `.venv`, caches, and local `data/` content are excluded from Git.

### Installation

Setup was verified with Python 3.13. Run these PowerShell commands from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Running the Application

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000` in a browser. Press `Ctrl+C` in the terminal to stop the server.

### Usage

1. Drag a JPEG or PNG file onto the “Görselinizi yükleyin” area, or click the area and select a file.
2. After validation succeeds, review the preview, actual image format, pixel dimensions, and file size.
3. Read the displayed error if a file is corrupt, unsupported, or exceeds a limit.

Cropping, filters, camera capture, archive, and export actions are not available in this stage.

### Testing

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

Tests check JPEG/PNG metadata, EXIF orientation, safe filename handling, corrupt files, extension/content and MIME/content mismatches, byte/pixel limits, and static files. Test images are generated in memory. These tests do not measure scanning accuracy on real photos.

### Development Roadmap

1. Single-photo document detection, corner editing, perspective correction, enhancement, and output comparisons
2. Desktop camera with manual or optional stable capture
3. Real-photo performance evaluation, reported separately from synthetic tests
4. Multi-page documents, local archive, JPEG/PNG, and PDF export
5. Phone photo upload scoped to the active document

### Privacy and Data Storage

During the first step, file bytes are processed in memory for validation. The source file and preview are not written to disk. Future private images, temporary uploads, databases, and exported files will be kept under `data/` and excluded from Git. Document contents are not written to application logs.

### Developer

Tuğçe Gezer · [GitHub](https://github.com/tugcegezerr)
