# SQL Injection Tespit Sistemi

Bu proje, makine öğrenmesi yöntemlerini kullanarak SQL sorgularını analiz etmek ve SQL Injection (SQLi) saldırısı şüphesi taşıyan sorguları tespit etmek amacıyla geliştirilmiştir.

Proje kapsamında farklı makine öğrenmesi algoritmaları karşılaştırılmış ve en başarılı sonuçları veren **LinearSVC** modeli kullanılmıştır.

## Kullanılan Teknolojiler

- Python 3.14.11
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- HTML, CSS ve JavaScript
- Matplotlib
- Joblib
- SQLite

## Proje Yapısı

```text
sqli-tespit/
│
├── backend/                       # FastAPI uygulaması
│   ├── main.py                    # API ve backend işlemleri
│   └── history.db                 # SQLite analiz geçmişi (çalışırken oluşur)
│
├── data/                          # Eğitim ve test veri setleri
├── frontend/                      # Web arayüzü
│   └── index.html
│
├── models/                        # Eğitilmiş model ve TF-IDF dosyaları
├── notebooks/                     # Veri analizi ve model eğitimi
├── sqli-tespit ekran görüntüleri/ # Uygulama ekran görüntüleri
├── requirements.txt               # Gerekli Python kütüphaneleri
└── README.md
```

## Kurulum

Projeyi bilgisayarınıza indirdikten veya klonladıktan sonra proje klasörüne girin.

Python 3.14.11 kullanılarak geliştirilmiştir.

### 1. Sanal ortam oluşturma

Windows PowerShell üzerinde:

```powershell
py -m venv .venv
```

### 2. Gerekli kütüphaneleri yükleme

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

Proje klasöründeyken aşağıdaki komutla backend uygulamasını başlatın:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Backend başarıyla başlatıldığında aşağıdaki adres üzerinden API dokümantasyonuna ulaşılabilir:

http://127.0.0.1:8000/docs

Web arayüzünü kullanmak için `frontend` klasöründeki `index.html` dosyasını tarayıcıda açın.

## API İşlevleri

| Metot | Adres | Açıklama |
|---|---|---|
| POST | `/analyze` | SQL sorgusunu detaylı analiz eder ve sonucu geçmişe kaydeder. |
| POST | `/quick-check` | Sorgu için hızlı kontrol gerçekleştirir. |
| GET | `/history` | Analiz geçmişini listeler. |
| DELETE | `/history` | Analiz geçmişini temizler. |
| GET | `/models/metrics` | Karşılaştırılan modellerin performans sonuçlarını getirir. |

## Makine Öğrenmesi Modelleri

Proje kapsamında üç farklı makine öğrenmesi algoritması karşılaştırılmıştır:

- Logistic Regression (balanced)
- LinearSVC (balanced)
- Multinomial Naive Bayes

Karşılaştırma sonucunda en yüksek genel başarıyı gösteren LinearSVC modeli seçilmiştir.

## Model Performansı

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 99.57% | 99.96% | 98.77% | 99.36% |
| LinearSVC | 99.75% | 99.87% | 99.39% | 99.63% |
| MultinomialNB | 97.78% | 94.20% | 99.56% | 96.81% |

LinearSVC modeli, Accuracy ve F1-Score değerlerinin en yüksek olması nedeniyle tercih edilmiştir.

## Uygulama Özellikleri

- SQL sorgularının analiz edilmesi
- SQL Injection şüphesinin tespit edilmesi
- Güven skorunun gösterilmesi
- Risk seviyesinin belirlenmesi
- Şüpheli sorgu bölümlerinin belirtilmesi
- Gerçek zamanlı hızlı sorgu kontrolü
- Analiz geçmişinin görüntülenmesi
- Geçmiş kayıtlarının aranması ve filtrelenmesi
- Analiz geçmişinin temizlenmesi
- Model performanslarının tablo ve grafik ile karşılaştırılması

## Veri Saklama

Analiz geçmişi SQLite veritabanında saklanmaktadır.

Bu sayede uygulama yeniden başlatıldığında önceki analiz kayıtları korunur. Veritabanı dosyası uygulama çalıştırıldığında backend klasöründe otomatik olarak oluşturulur.

## Güven Skoru Hakkında

LinearSVC modelinin karar fonksiyonundan elde edilen değer kullanılarak güven skoru hesaplanmaktadır. Gösterilen değer kalibre edilmiş bir olasılık değildir.

## Ekran Görüntüleri

Uygulamaya ait ekran görüntüleri `sqli-tespit ekran görüntüleri` klasöründe bulunmaktadır.

Bu klasörde uygulamanın farklı ekranlarına ve çalışma sonuçlarına ait görüntüler yer almaktadır.

## Geliştirici

**Yıldız Şahin**

Yazılım Mühendisliği Öğrencisi