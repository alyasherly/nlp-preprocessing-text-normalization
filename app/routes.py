from flask import Blueprint, render_template, request, jsonify
from .normalizer import get_normalizer
from .slang_dict import get_slang_dict, get_slang_count
from .stopwords import get_stopword_count

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Render the main homepage"""
    stats = {
        'slang_count': get_slang_count(),
        'stopword_count': get_stopword_count()
    }
    return render_template('index.html', stats=stats)

@main_bp.route('/normalize', methods=['POST'])
def normalize():
    """
    Normalize text endpoint
    Accepts JSON with text and options
    Returns normalized text with pipeline steps
    """
    data = request.get_json()

    if not data or 'text' not in data:
        return jsonify({'error': 'No text provided'}), 400

    text = data.get('text', '')
    options = data.get('options', {})

    if not text.strip():
        return jsonify({'error': 'Text is empty'}), 400

    normalizer = get_normalizer()
    result = normalizer.normalize(text, options)

    return jsonify(result)

@main_bp.route('/api/dictionary')
def get_dictionary():
    """Return the slang dictionary for browsing"""
    slang_dict = get_slang_dict()
    entries = [{'slang': k, 'formal': v} for k, v in slang_dict.items() if v]
    return jsonify({
        'count': len(entries),
        'entries': entries
    })

@main_bp.route('/api/stats')
def get_stats():
    """Return statistics about the normalizer"""
    return jsonify({
        'slang_dictionary_size': get_slang_count(),
        'stopword_list_size': get_stopword_count(),
        'language': 'Indonesian (id)',
        'version': '1.0.0'
    })
