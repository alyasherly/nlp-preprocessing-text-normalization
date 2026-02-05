# Laporan Proyek: Text Normalization untuk Bahasa Gaul

---

## 1. Ringkasan Singkat (Executive Summary)

Laporan ini membahas implementasi sistem **Text Normalization untuk Bahasa Gaul** yang dikembangkan menggunakan framework Flask. Sistem ini dirancang untuk menerima input berupa teks Bahasa Gaul (slang Indonesia), kemudian melakukan proses normalisasi melalui pipeline preprocessing NLP yang terstruktur. Hasil normalisasi mengubah teks informal menjadi Bahasa Indonesia Baku yang formal.

Komponen utama sistem berada pada folder `app/`, yang terdiri dari beberapa modul inti, yaitu:
- `normalizer.py` - Pipeline orchestrator
- `slang_dict.py` - Kamus Alay (300+ kata gaul)
- `stopwords.py` - Daftar stopwords Indonesia (150+ kata)
- `routes.py` - API endpoints

Sistem menggunakan pendekatan **rule-based** dengan dictionary lookup yang efisien, tanpa memerlukan model machine learning yang berat, sehingga cocok untuk deployment pada server dengan resource terbatas.

---

## 2. Hasil Utama dan Alur Penggunaan

### 2.1 Alur Penggunaan Singkat

(Berdasarkan implementasi pada `app/normalizer.py`)

Proses penggunaan sistem Text Normalization secara umum adalah sebagai berikut:

1. Pengguna mengakses aplikasi web melalui browser pada `http://localhost:8000`
2. Pengguna memasukkan teks Bahasa Gaul pada area input
3. Pengguna dapat mengaktifkan/menonaktifkan opsi preprocessing:
   - Case Folding
   - Slang Normalization
   - Stopword Removal
4. Sistem memproses teks melalui pipeline `TextNormalizer.normalize()`
5. Hasil normalisasi ditampilkan bersama visualisasi setiap tahap pipeline
6. Statistik pemrosesan ditampilkan (jumlah kata, kata gaul ditemukan, stopwords dihapus, waktu pemrosesan)

### 2.2 Struktur Output JSON

Struktur utama respons JSON dari endpoint `/normalize` terdiri dari beberapa field berikut:

```json
{
  "success": true,
  "original": "gw gk tau knp dia bgtu",
  "normalized": "saya tidak tahu kenapa begitu",
  "pipeline": [
    {
      "step": "Case Folding",
      "description": "Mengubah semua huruf menjadi huruf kecil",
      "result": "gw gk tau knp dia bgtu"
    },
    {
      "step": "Tokenization",
      "description": "Memecah teks menjadi kata-kata",
      "result": "gw | gk | tau | knp | dia | bgtu"
    },
    {
      "step": "Slang Normalization",
      "description": "Mengubah 5 kata gaul menjadi baku",
      "result": "saya | tidak | tahu | kenapa | dia | begitu"
    },
    {
      "step": "Stopword Removal",
      "description": "Menghapus 1 kata umum",
      "result": "saya | tidak | tahu | kenapa | begitu"
    }
  ],
  "statistics": {
    "total_words": 6,
    "slang_words_found": 5,
    "stopwords_removed": 1,
    "processing_time_ms": 0.45,
    "dictionary_size": 300,
    "stopword_list_size": 150
  }
}
```

---

## 3. Dokumentasi Visual

### 3.1 Tampilan Antarmuka Utama

*[Screenshot halaman utama aplikasi]*

### 3.2 Tampilan Hasil Normalisasi

*[Screenshot hasil normalisasi dengan pipeline visualization]*

### 3.3 Penjelasan Elemen Antarmuka (UI)

Berdasarkan implementasi pada `app/templates/index.html`, setiap elemen antarmuka dapat dipetakan sebagai berikut:

| Elemen UI | Field JSON | Deskripsi |
|-----------|------------|-----------|
| Input Area | - | Textarea untuk memasukkan teks Bahasa Gaul |
| Toggle Options | `options` | Checkbox untuk mengaktifkan/menonaktifkan tahap pipeline |
| Original Text | `original` | Teks asli yang dimasukkan pengguna |
| Normalized Text | `normalized` | Hasil akhir normalisasi |
| Pipeline Steps | `pipeline[]` | Visualisasi step-by-step setiap tahap preprocessing |
| Statistics Cards | `statistics` | Metrik pemrosesan (total kata, kata gaul, stopwords, waktu) |
| Example Cards | - | Contoh teks yang dapat diklik untuk dicoba |

---

## 4. Contoh Hasil dan Interpretasi

### 4.1 Contoh Input/Output

| Input (Bahasa Gaul) | Output (Bahasa Baku) |
|---------------------|----------------------|
| gw gk tau knp dia bgtu | saya tidak tahu kenapa begitu |
| lu mau kmn skrg? | kamu mau kemana sekarang? |
| udh mkn blm? | sudah makan belum? |
| gue lg sibuk bgt nih | saya sedang sibuk sangat ini |
| emg gitu yg namanya hidup | memang begitu namanya hidup |

### 4.2 Interpretasi Hasil

**Case Folding**: Mengubah semua huruf menjadi lowercase untuk konsistensi pencocokan dengan dictionary.

**Tokenization**: Memecah kalimat menjadi token-token kata individual, sekaligus menghapus URL, mention (@), hashtag (#), dan karakter khusus.

**Slang Normalization**: Mencocokkan setiap token dengan Kamus Alay (300+ entri) dan mengganti kata gaul dengan padanan formalnya. Contoh: "gw" → "saya", "gk" → "tidak".

**Stopword Removal**: Menghapus kata-kata umum yang tidak memiliki nilai semantik signifikan seperti "yang", "dan", "dia", "ini", dll.

---

## 5. Penjelasan Modul Berdasarkan Kode

### 5.1 normalizer.py

Modul ini merupakan **pipeline orchestrator** yang mengkoordinasikan seluruh tahap preprocessing. Kelas utama `TextNormalizer` memiliki metode:
- `normalize(text, options)` - Menjalankan pipeline lengkap
- `_tokenize(text)` - Memecah teks menjadi token dengan regex

```python
class TextNormalizer:
    def __init__(self):
        self.slang_dict = get_slang_dict()
        self.stopwords = get_stopwords()

    def normalize(self, text, options=None):
        # Pipeline: Case Folding → Tokenization → Slang → Stopword
        ...
```

### 5.2 slang_dict.py

Modul ini menyimpan **Kamus Alay** berupa dictionary Python dengan 300+ entri mapping kata gaul ke kata baku. Dikategorikan berdasarkan:
- **Pronouns**: gw→saya, lu→kamu, gue→saya
- **Negations**: gk→tidak, ga→tidak, blm→belum
- **Verbs**: tau→tahu, liat→lihat, pengen→ingin
- **Abbreviations**: yg→yang, dgn→dengan, utk→untuk
- **Questions**: knp→kenapa, gmn→bagaimana, dmn→dimana
- **Expressions**: bgtu→begitu, gtu→begitu, bgt→sangat
- **Time**: skrg→sekarang, ntar→nanti, bsk→besok
- **Filler words**: sih→"", deh→"", dong→"" (dihapus)

```python
SLANG_DICT = {
    "gw": "saya",
    "gk": "tidak",
    "tau": "tahu",
    "knp": "kenapa",
    "bgtu": "begitu",
    # ... 300+ entries
}
```

### 5.3 stopwords.py

Modul ini menyimpan **daftar stopwords** Indonesia (150+ kata) dalam bentuk Python set untuk lookup O(1). Dikategorikan berdasarkan:
- **Pronouns**: saya, kamu, dia, mereka
- **Conjunctions**: dan, atau, tetapi, namun
- **Prepositions**: di, ke, dari, pada, dengan
- **Auxiliary verbs**: adalah, akan, telah, sudah
- **Adverbs**: sangat, juga, masih, hanya

```python
STOPWORDS = {
    "saya", "kamu", "dia", "mereka",
    "dan", "atau", "tetapi",
    "di", "ke", "dari",
    # ... 150+ entries
}
```

### 5.4 routes.py

Modul ini mendefinisikan **API endpoints** Flask:

| Endpoint | Method | Fungsi |
|----------|--------|--------|
| `/` | GET | Render halaman utama |
| `/normalize` | POST | Proses normalisasi teks |
| `/api/dictionary` | GET | Dapatkan daftar kamus gaul |
| `/api/stats` | GET | Dapatkan statistik sistem |

### 5.5 __init__.py

Modul ini mengimplementasikan **Flask Application Factory Pattern** untuk inisialisasi aplikasi dan registrasi blueprint.

```python
def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'nlp_text_normalization_key'
    from .routes import main_bp
    app.register_blueprint(main_bp)
    return app
```

---

## 6. Konfigurasi dan Standar yang Digunakan

### 6.1 Standar Bahasa

| Standar | Kode | Deskripsi |
|---------|------|-----------|
| ISO 639-1 | `id` | Kode bahasa Indonesia (2 huruf) |
| ISO 639-3 | `ind` | Kode bahasa Indonesia (3 huruf) |
| Unicode | UTF-8 | Encoding karakter |

### 6.2 Tech Stack

| Komponen | Teknologi | Versi |
|----------|-----------|-------|
| Backend | Flask | ≥2.0 |
| NLP Library | Sastrawi | ≥1.0.1 |
| Frontend | TailwindCSS | 3.x (CDN) |
| Interactivity | AlpineJS | 3.x (CDN) |
| Font | Inter | Google Fonts |

---

## 7. Metrik dan Statistik

### 7.1 Metrik Pemrosesan

Sistem menyediakan metrik real-time untuk setiap pemrosesan:

| Metrik | Deskripsi |
|--------|-----------|
| `total_words` | Jumlah kata pada teks input |
| `slang_words_found` | Jumlah kata gaul yang ditemukan dan dinormalisasi |
| `stopwords_removed` | Jumlah stopwords yang dihapus |
| `processing_time_ms` | Waktu pemrosesan dalam milidetik |
| `dictionary_size` | Ukuran kamus gaul (300+ entri) |
| `stopword_list_size` | Ukuran daftar stopwords (150+ entri) |

### 7.2 Coverage Kamus

| Kategori | Jumlah Entri | Contoh |
|----------|--------------|--------|
| Pronouns | ~30 | gw, gue, lu, lo, elu |
| Negations | ~20 | gk, ga, gak, ngga, blm |
| Verbs | ~50 | tau, liat, mikir, pengen |
| Abbreviations | ~40 | yg, dgn, utk, sm, tp |
| Questions | ~20 | knp, gmn, dmn, kmn |
| Expressions | ~40 | bgtu, gitu, bgt, kyk |
| Time | ~30 | skrg, ntar, bsk, kmrn |
| Adjectives | ~40 | bgs, keren, gede, cpet |
| Others | ~30 | org, tmn, rmh, hp |

---

## 8. Instruksi Menjalankan Program

### 8.1 Persiapan Environment

```bash
# Masuk ke direktori proyek
cd "/home/budimanzahri/Budiman Zahri's Files/Work/nlp-preprocessing-text-normalization"

# Aktifkan virtual environment
source sherenv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 8.2 Menjalankan Aplikasi

```bash
# Jalankan server Flask
python run.py
```

Output yang diharapkan:
```
Starting Text Normalization App on http://localhost:8000
 * Running on http://127.0.0.1:8000
```

### 8.3 Mengakses Aplikasi

Buka browser dan akses: `http://localhost:8000`

### 8.4 Testing via API

```bash
# Test normalization endpoint
curl -X POST http://localhost:8000/normalize \
  -H "Content-Type: application/json" \
  -d '{"text": "gw gk tau knp dia bgtu"}'
```

---

## 9. Integrasi dengan Web Interface

### 9.1 Arsitektur Frontend

Aplikasi web menggunakan arsitektur **Single Page Application (SPA)** ringan dengan:
- **TailwindCSS** untuk styling modern dan responsif
- **AlpineJS** untuk reaktivitas dan interaksi tanpa framework berat
- **Fetch API** untuk komunikasi AJAX dengan backend

### 9.2 Fitur Antarmuka

| Fitur | Deskripsi |
|-------|-----------|
| Toggle Options | Aktifkan/nonaktifkan tahap pipeline |
| Pipeline Visualization | Tampilan step-by-step hasil setiap tahap |
| Statistics Dashboard | Kartu statistik pemrosesan |
| Example Cards | Contoh teks yang dapat diklik |
| Copy to Clipboard | Salin hasil normalisasi |
| Keyboard Shortcut | Ctrl+Enter untuk normalisasi cepat |

---

## 10. Struktur Folder Repository

```
nlp-preprocessing-text-normalization/
├── run.py                 # Entry point aplikasi Flask
├── requirements.txt       # Daftar dependencies Python
├── README.md              # Dokumentasi proyek
├── sherenv/               # Virtual environment Python
└── app/
    ├── __init__.py        # Flask app factory
    ├── routes.py          # API endpoints
    ├── normalizer.py      # Pipeline NLP
    ├── slang_dict.py      # Kamus Alay (300+ entri)
    ├── stopwords.py       # Stopwords Indonesia (150+ kata)
    └── templates/
        ├── base.html      # Template dasar
        └── index.html     # Halaman utama
```

---

## 11. Kesimpulan

Sistem Text Normalization untuk Bahasa Gaul berhasil diimplementasikan dengan fitur-fitur berikut:

1. **Pipeline NLP terstruktur** dengan 4 tahap: Case Folding, Tokenization, Slang Normalization, dan Stopword Removal
2. **Kamus Alay komprehensif** dengan 300+ entri kata gaul Indonesia
3. **Antarmuka modern** menggunakan TailwindCSS dan AlpineJS
4. **Visualisasi pipeline** yang menampilkan hasil setiap tahap pemrosesan
5. **Lightweight deployment** tanpa model ML berat, cocok untuk server dengan resource terbatas

Sistem ini dapat dikembangkan lebih lanjut dengan penambahan fitur seperti:
- Integrasi Sastrawi untuk stemming
- Typo correction menggunakan Levenshtein Distance
- Ekspor hasil ke format TXT/PDF
- API rate limiting untuk production deployment

---

*Laporan ini dibuat pada: 5 Februari 2026*
