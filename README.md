# SQL Injection Tespit Sistemi

Makine öğrenmesi tabanlı SQL Injection tespit projesi. FastAPI arka ucu ve 4 ekranlı saf HTML/CSS/JS arayüzü (Streamlit kullanılmadan) içerir.

## Proje Yapısı
- `backend/` — FastAPI servisi (`/analyze`, `/quick-check`, `/history`, `/models/metrics`)
- `frontend/index.html` — Tek dosyalık 4 ekranlı web arayüzü
- `requirements.txt` — Python bağımlılıkları

## Kurulum ve Çalıştırma

1. Sanal ortamı oluşturun ve etkinleştirin:
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
