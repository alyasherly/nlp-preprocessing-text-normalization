import re
import time
from .slang_dict import get_slang_dict
from .stopwords import get_stopwords, get_stopword_count
from .slang_dict import get_slang_count

class TextNormalizer:
    def __init__(self):
        self.slang_dict = get_slang_dict()
        self.stopwords = get_stopwords()

    def normalize(self, text, options=None):
        if options is None:
            options = {}

        enable_case_folding = options.get('enable_case_folding', True)
        enable_slang_normalization = options.get('enable_slang_normalization', True)
        enable_stopword_removal = options.get('enable_stopword_removal', True)

        start_time = time.time()

        pipeline = []
        current_text = text
        slang_words_found = 0
        stopwords_removed = 0

        if enable_case_folding:
            current_text = current_text.lower()
            pipeline.append({
                'step': 'Case Folding',
                'description': 'Mengubah semua huruf menjadi huruf kecil',
                'result': current_text
            })

        tokens = self._tokenize(current_text)
        pipeline.append({
            'step': 'Tokenization',
            'description': 'Memecah teks menjadi kata-kata',
            'result': ' | '.join(tokens)
        })

        if enable_slang_normalization:
            normalized_tokens = []
            for token in tokens:
                if token in self.slang_dict:
                    normalized = self.slang_dict[token]
                    if normalized:
                        normalized_tokens.append(normalized)
                        slang_words_found += 1
                    else:
                        slang_words_found += 1
                else:
                    normalized_tokens.append(token)
            tokens = normalized_tokens
            pipeline.append({
                'step': 'Slang Normalization',
                'description': f'Mengubah {slang_words_found} kata gaul menjadi baku',
                'result': ' | '.join(tokens)
            })

        if enable_stopword_removal:
            filtered_tokens = []
            for token in tokens:
                if token.lower() not in self.stopwords:
                    filtered_tokens.append(token)
                else:
                    stopwords_removed += 1
            tokens = filtered_tokens
            pipeline.append({
                'step': 'Stopword Removal',
                'description': f'Menghapus {stopwords_removed} kata umum',
                'result': ' | '.join(tokens)
            })

        normalized_text = ' '.join(tokens)

        processing_time = round((time.time() - start_time) * 1000, 2)

        return {
            'success': True,
            'original': text,
            'normalized': normalized_text,
            'pipeline': pipeline,
            'statistics': {
                'total_words': len(self._tokenize(text)),
                'slang_words_found': slang_words_found,
                'stopwords_removed': stopwords_removed,
                'processing_time_ms': processing_time,
                'dictionary_size': get_slang_count(),
                'stopword_list_size': get_stopword_count()
            }
        }

    def _tokenize(self, text):
        text = re.sub(r'https?://\S+|www\.\S+', '', text)
        text = re.sub(r'@\w+', '', text)
        text = re.sub(r'#\w+', '', text)
        text = re.sub(r'[^\w\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        tokens = text.split()
        return tokens


_normalizer = None

def get_normalizer():
    global _normalizer
    if _normalizer is None:
        _normalizer = TextNormalizer()
    return _normalizer
