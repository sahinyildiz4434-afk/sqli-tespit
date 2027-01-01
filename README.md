# SQL Injection Tespit Sistemi

## Proje Hakkında

Bu proje, makine öğrenmesi yöntemleri kullanarak SQL Injection (SQLi) saldırılarını tespit etmek amacıyla geliştirilmiştir.

Sistem, girilen SQL sorgularını analiz ederek saldırı olup olmadığını belirler, güven skoru ve risk seviyesi üretir. Ayrıca analiz geçmişini saklar ve farklı makine öğrenmesi modellerinin performanslarını karşılaştırır.

## Kullanılan Teknolojiler

- Python 3.14.11
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- FastAPI
- Uvicorn
- SQLite
- HTML
- CSS
- JavaScript
- Google Colab
- Jupyter Notebook

## Proje Klasör Yapısı

```text
sqli-tespit/
│
├── backend/
│   ├── main.py
│   └── history.db
│
├── data/
│   ├── sqliv2.csv
│   ├── sqliv2_clean.csv
│   ├── sqliv2_train.csv
│   └── sqliv2_test.csv
│
├── frontend/
│   └── index.html
│
├── models/
│   ├── tfidf_vectorizer.joblib
│   └── linearsvc_sqli_model.joblib
│
├── notebooks/
│   ├── 01_veri_analizi.ipynb
│   └── 02_model_gelistirme.ipynb
│
├── sqli-tespit-ekran-goruntuleri/
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Not: `history.db` uygulama çalıştırıldığında otomatik oluşturulur.*

## Kurulum

### 1. Python Kurulumu

Bilgisayarda Python 3.14.11 kurulu olmalıdır.

### 2. Projeyi İndirme

GitHub deposunu bilgisayara indirin veya klonlayın.

### 3. Sanal Ortam Oluşturma

Proje klasöründe terminal açarak aşağıdaki komutu çalıştırın:

```powershell
py -m venv .venv
```

### 4. Gerekli Kütüphanelerin Yüklenmesi

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Backend Servisini Başlatma

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Backend başarıyla başlatıldığında aşağıdaki adres üzerinden Swagger arayüzüne erişilebilir:

http://127.0.0.1:8000/docs

### 6. Web Arayüzünü Açma

`frontend` klasörü içerisindeki `index.html` dosyası tarayıcıda açılarak web arayüzü kullanılabilir.

## API Uç Noktaları

| Metot | Uç Nokta | Açıklama |
|---|---|---|
| POST | `/analyze` | Girilen sorgunun ayrıntılı analizi |
| POST | `/quick-check` | Hızlı SQLi ön kontrolü |
| GET | `/history` | Analiz geçmişini listeleme |
| DELETE | `/history` | Analiz geçmişini temizleme |
| GET | `/models/metrics` | Modellerin performans metriklerini görüntüleme |

## Kullanılan Makine Öğrenmesi Modelleri

Projede üç farklı sınıflandırma algoritması karşılaştırılmıştır:

- Logistic Regression (balanced)
- LinearSVC (balanced)
- Multinomial Naive Bayes (alpha=0.1)

### Model Performansları

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.9957 | 0.9996 | 0.9877 | 0.9936 |
| LinearSVC | 0.9975 | 0.9987 | 0.9939 | 0.9963 |
| MultinomialNB | 0.9778 | 0.9420 | 0.9956 | 0.9681 |

En yüksek genel başarı ve dengeli performans nedeniyle **LinearSVC** birincil model olarak seçilmiştir.

## Uygulama Özellikleri

- Girilen sorguların SQL Injection açısından analiz edilmesi.
- Yazma sırasında hızlı ön değerlendirme yapılması.
- SQLi veya Normal sınıflandırması.
- Güven skoru ve risk seviyesinin gösterilmesi.
- Şüpheli ifadelerin tespit edilmesi.
- Analiz geçmişinin SQLite veritabanında saklanması.
- Geçmiş kayıtlarının aranması ve filtrelenmesi.
- Analiz geçmişinin temizlenebilmesi.
- Modellerin performanslarının tablo ve grafikle karşılaştırılması.

**Not:** LinearSVC için gösterilen güven skoru, karar fonksiyonundan türetilmiştir; kalibre edilmiş bir olasılık değeri değildir.

## Ekran Görüntüleri

Uygulamaya ait ekran görüntüleri `sqli-tespit-ekran-goruntuleri` klasöründe bulunmaktadır.

## Geliştirici

**Yıldız ŞAHİN**

Yazılım Mühendisliği

