from transformers import pipeline
from flask import Flask, request, jsonify

app = Flask(__name__)

# Charger le modèle de traduction français → anglais
translator = pipeline("translation", model="Helsinki-NLP/opus-mt-fr-en")

# Limite du corps de la requête (10 Mo)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  

# Fonction pour découper un texte en morceaux respectant max_length
def chunk_text(text, chunk_size=1000):
    words = text.split()
    chunks = []
    current_chunk = []
    current_len = 0
    for word in words:
        current_len += len(word.split())  # approx tokens
        current_chunk.append(word)
        if current_len >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_len = 0
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    return chunks

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "")
    if not text:
        return jsonify({"error": "Aucun texte fourni"}), 1000

    chunks = chunk_text(text, chunk_size=1000)
    translations = []
    for chunk in chunks:
        translated = translator(chunk, max_length=1000)[0]["translation_text"]
        translations.append(translated)

    return jsonify({"translated_text": " ".join(translations)})

@app.route("/", methods=["GET"])
def healthcheck():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7070)
