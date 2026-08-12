from flask import Flask, render_template, request, jsonify
from sys import path
path.insert(0, '/var/task')

from main import transcribe_audio_from_bytes

app = Flask(__name__, template_folder='templates', static_folder='.')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe():
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file provided'}), 400
    
    audio_file = request.files['audio']
    audio_bytes = audio_file.read()
    
    result = transcribe_audio_from_bytes(audio_bytes)
    return jsonify({'text': result})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
