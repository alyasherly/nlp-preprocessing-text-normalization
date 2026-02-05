"""
Indonesian Stopwords List
Common words that can be removed during text normalization
"""

STOPWORDS = {
    # Pronouns
    "saya", "aku", "kamu", "anda", "dia", "ia", "kami", "kita", "mereka",
    "beliau", "engkau", "kalian",

    # Demonstratives
    "ini", "itu", "sini", "situ", "sana",

    # Articles / Particles
    "yang", "dan", "atau", "tetapi", "namun", "serta", "maupun",
    "dengan", "tanpa", "untuk", "bagi", "kepada", "terhadap",
    "dari", "ke", "di", "pada", "dalam", "luar", "atas", "bawah",
    "antara", "sekitar", "seputar",

    # Auxiliary verbs
    "adalah", "ialah", "merupakan", "yaitu", "yakni",
    "akan", "telah", "sudah", "sedang", "masih", "belum",
    "dapat", "bisa", "mampu", "sanggup", "boleh", "harus", "wajib", "perlu", "mesti",

    # Common verbs (low semantic value)
    "ada", "jadi", "menjadi", "terjadi", "membuat", "dibuat",
    "punya", "mempunyai", "memiliki", "dimiliki",
    "lakukan", "melakukan", "dilakukan",
    "berikan", "memberikan", "diberikan",
    "ambil", "mengambil", "diambil",
    "buat", "membuat", "dibuat",
    "dapat", "mendapat", "mendapatkan", "didapat", "didapatkan",

    # Question words (when not interrogative)
    "apa", "siapa", "mengapa", "kenapa", "bagaimana", "dimana", "kemana", "kapan", "berapa",

    # Adverbs
    "sangat", "amat", "sekali", "paling", "lebih", "kurang", "cukup", "agak",
    "juga", "pun", "pula", "lagi", "masih", "sudah", "belum",
    "sering", "jarang", "selalu", "kadang", "terkadang", "biasanya",
    "hanya", "saja", "cuma", "doang",
    "mungkin", "barangkali", "bisa jadi", "boleh jadi",
    "tentu", "pasti", "tentu saja", "tentunya",

    # Conjunctions
    "karena", "sebab", "oleh karena", "akibat",
    "supaya", "agar", "biar",
    "kalau", "jika", "bila", "apabila", "seandainya", "andai",
    "meskipun", "walaupun", "biarpun", "kendati", "sekalipun",
    "ketika", "saat", "waktu", "sewaktu", "tatkala",
    "sebelum", "sesudah", "setelah", "sejak", "sampai", "hingga",
    "bahwa", "bahkan", "malah", "justru",

    # Prepositions
    "oleh", "melalui", "lewat", "via",
    "menurut", "berdasarkan", "sesuai",
    "tentang", "mengenai", "perihal", "soal",
    "seperti", "sebagai", "bagaikan", "layaknya", "ibarat",

    # Numbers (low semantic value in most contexts)
    "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh",
    "pertama", "kedua", "ketiga", "keempat", "kelima",

    # Others
    "hal", "perkara", "urusan", "masalah",
    "cara", "jalan", "langkah", "tahap",
    "semua", "seluruh", "setiap", "tiap", "masing-masing",
    "beberapa", "sebagian", "banyak", "sedikit",
    "lain", "lainnya", "berbagai", "macam",
    "sama", "berbeda", "serupa", "mirip",
    "baik", "buruk", "bagus", "jelek",
    "baru", "lama", "besar", "kecil",
    "begitu", "demikian", "tersebut",
    "nya", "lah", "kah", "pun", "per",
}

def get_stopwords():
    """Return the stopwords set"""
    return STOPWORDS

def get_stopword_count():
    """Return the number of stopwords"""
    return len(STOPWORDS)

def is_stopword(word):
    """Check if a word is a stopword"""
    return word.lower() in STOPWORDS
