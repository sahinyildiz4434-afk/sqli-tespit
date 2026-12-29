# SQL Injection Tespit Sistemi

Makine öğrenmesi tabanlı SQL Injection tespit projesi. FastAPI arka ucu ve 4 ekranlı saf HTML/CSS/JS arayüzü (Streamlit kullanılmadan) içerir.

## Proje Yapısı
- `backend/main.py` — FastAPI servisi (`/analyze`, `/quick-check`, `/history`, `DELETE /history`, `/models/metrics`)
- `frontend/index.html` — Tek dosyalık 4 ekranlı web arayüzü
- `models/` — Eğitilmiş model ve vektörleştirici dosyaları
- `notebooks/` — Veri analizi ve model geliştirme not defterleri
- `requirements.txt` — Python bağımlılıkları

## Kurulum ve Çalıştırma

1. Sanal ortamı oluşturun ve etkinleştirin:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
2. Bağımlılıkları yükleyin:
pip install -r requirements.txt
3. Arka uç servisini başlatın:
uvicorn backend.main:app --reload
4. Tarayıcıdan frontend/index.html dosyasını açın (API adresi varsayılan olarak [http://127.0.0.1:8000](http://127.0.0.1:8000)).
