import string
import random
from flask import Blueprint, request, jsonify, redirect

shortener_bp = Blueprint('shortener', __name__)

# In-memory storage
url_mapping = {}

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'Missing URL in request'}), 400

    original_url = data['url']
    short_code = generate_short_code()
    url_mapping[short_code] = original_url

    return jsonify({'short_url': short_code}), 201

@shortener_bp.route('/<short_code>', methods=['GET'])
def redirect_url(short_code):
    original_url = url_mapping.get(short_code)
    if original_url:
        return redirect(original_url)
    return jsonify({'error': 'URL not found'}), 404
