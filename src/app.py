from flask import Flask, jsonify
import datetime
import socket

app = Flask(__name__)

@app.route("/api/v1/details")
def details():
    return jsonify({
        'time': datetime.datetime.now().strftime("%m/%d/%Y, %H:%M:%S"),
        'hostname': socket.gethostname()
    })

@app.route("/api/v1/health")
def health():
    return jsonify({
        'status': 'up'
    }), 200


if __name__ == '__main__':
    app.run()