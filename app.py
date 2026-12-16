import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)


def get_config():
    return {
        "port": os.environ.get("APP_PORT", "5000"),
        "mode": os.environ.get("APP_MODE", "dev"),
        "external_url": os.environ.get("EXTERNAL_URL", "http://localhost"),
    }


@app.route("/")
def index():
    cfg = get_config()
    return f"Hello depuis Flask sur {socket.gethostname()} (mode={cfg['mode']})\n"


@app.route("/config")
def config():
    return jsonify(get_config())


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/secrets")
def secrets_status():
    names = ["SECRET_PASSWORD", "SECRET_API_KEY", "SECRET_TOKEN"]
    return jsonify({name.lower(): bool(os.environ.get(name)) for name in names})


if __name__ == "__main__":
    port = int(os.environ.get("APP_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
