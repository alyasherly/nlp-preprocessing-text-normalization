# Text Normalization - Bahasa Gaul ke Baku

Aplikasi web untuk menormalisasi teks Bahasa Gaul (slang Indonesia) menjadi Bahasa Indonesia Baku menggunakan Flask.

## Features

- **Slang Normalization**: Mengubah 300+ kata gaul menjadi baku
- **Stopword Removal**: Menghapus 150+ kata umum
- **Case Folding**: Normalisasi huruf besar/kecil
- **Pipeline Visualization**: Menampilkan proses step-by-step
- **Statistics**: Menampilkan statistik preprocessing

## Quick Start

```bash
# Masuk ke direktori project
cd "nlp-preprocessing-text-normalization"

# Aktifkan virtual environment
source sherenv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Jalankan aplikasi
python run.py
```

Buka browser ke `http://localhost:8000`

## Example

**Input:**
```
gw gk tau knp dia bgtu
```

**Output:**
```
saya tidak tahu kenapa begitu
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main page |
| `/normalize` | POST | Normalize text |
| `/api/dictionary` | GET | Get slang dictionary |
| `/api/stats` | GET | Get statistics |

## Tech Stack

- **Backend**: Flask
- **Frontend**: TailwindCSS + AlpineJS
- **NLP**: Custom Indonesian pipeline

## License

MIT
