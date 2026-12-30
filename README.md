# SQL Injection Tespit Sistemi

Bu proje, makine öğrenmesi yöntemlerini kullanarak SQL sorgularını analiz etmek ve SQL Injection (SQLi) saldırısı şüphesi taşıyan sorguları tespit etmek amacıyla geliştirilmiştir.

Proje kapsamında farklı makine öğrenmesi algoritmaları karşılaştırılmış ve en başarılı sonuçları veren LinearSVC modeli kullanılmıştır.

## Kullanılan Teknolojiler

- Python
- Pandas ve NumPy
- Scikit-learn
- FastAPI
- HTML, CSS ve JavaScript
- Matplotlib
- Joblib

## Proje Yapısı

```text
sqli-tespit/
│
├── backend/                  # FastAPI uygulaması
├── data/                     # Eğitim ve test veri setleri
├── frontend/                 # Web arayüzü
├── models/                   # Eğitilmiş model ve TF-IDF dosyaları
├── notebooks/                # Veri analizi ve model eğitimi
├── sqli-tespit ekran görüntüleri/
├── requirements.txt
└── README.md
```

## Kurulum

Projeyi bilgisayarınıza indirdikten veya klonladıktan sonra proje klasörüne girin.

Python 3.14.11 kullanılarak geliştirilmiştir.

Sanal ortam oluşturmak için:

```bash
python -m venv .venv
```

Windows PowerShell üzerinde gerekli kütüphaneleri yüklemek için:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

Proje klasöründeyken aşağıdaki komutla backend uygulamasını başlatın:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

API dokümantasyonuna aşağıdaki adresten ulaşılabilir:

http://127.0.0.1:8000/docs

Web arayüzünü kullanmak için `frontend` klasöründeki `index.html` dosyasını tarayıcıda açın.

## API İşlevleri

| Metot | Adres | Açıklama |
|---|---|---|
| POST | `/analyze` | SQL sorgusunu analiz eder. |
| POST | `/quick-check` | Hızlı sorgu kontrolü yapar. |
| GET | `/history` | Analiz geçmişini listeler. |
| DELETE | `/history` | Analiz geçmişini temizler. |
| GET | `/models/metrics` | Modellerin performans sonuçlarını getirir. |

## Makine Öğrenmesi Modelleri

Proje kapsamında üç farklı algoritma karşılaştırılmıştır:

- Logistic Regression
- LinearSVC
- Multinomial Naive Bayes

Karşılaştırma sonucunda LinearSVC modeli seçilmiştir.

## Model Performansı

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 99.57% | 99.96% | 98.77% | 99.36% |
| LinearSVC | 99.75% | 99.87% | 99.39% | 99.63% |
| MultinomialNB | 97.78% | 94.20% | 99.56% | 96.81% |

## Uygulama Özellikleri

- SQL sorgularının analiz edilmesi
- SQL Injection şüphesinin tespit edilmesi
- Güven ve risk seviyesinin gösterilmesi
- Şüpheli sorgu bölümlerinin belirtilmesi
- Analiz geçmişinin görüntülenmesi ve temizlenmesi
- Model performanslarının görüntülenmesi

## Ekran Görüntüleri

Uygulamaya ait ekran görüntüleri `sqli-tespit ekran görüntüleri` klasöründe bulunmaktadır.

## Geliştirici

Yıldız Şahin

Yazılım Mühendisliği Öğrencisi
