import os
from flask import Flask, jsonify

app = Flask('')

@app.route('/')
def home():
    return "Bot online"

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
    
    @app.route('/health')
def health():
eturn jsonify({
        "status": "alive",
        "bot_ready": bot_ready
    })
