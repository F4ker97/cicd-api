from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "service": "Microservicio Transaccional Rubrika",
        "version": "1.0.0",
        "environment": os.getenv("ENVIRONMENT", "production")
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/version')
def version():
    return jsonify({"version": "1.0.0"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)