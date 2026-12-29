import os
import threading
import asyncio
from flask import Flask, jsonify

app = Flask('')

@app.route('/')
def home():
    return "Bot online"

@app.route('/health')
def health():
    try:
        import main
        return jsonify({"status": "alive", "bot_ready": main.bot_ready})
    except Exception as e:
        return jsonify({"status": "alive", "bot_ready": False, "error": str(e)})


def _start_bot():
    """Arranca el bot de Discord en un hilo separado."""
    try:
        import main
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(main.client.start(os.getenv('DISCORD_TOKEN')))
    except Exception as e:
        print(f"[bot] Error al iniciar el bot: {e}", flush=True)


# Cuando Gunicorn importa este módulo, arrancamos el bot en un hilo.
_bot_thread = threading.Thread(target=_start_bot, daemon=True)
_bot_thread.start()


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
