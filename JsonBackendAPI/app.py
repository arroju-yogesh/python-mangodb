import json
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
DATA_FILE = Path(__file__).with_name("data.json")


@app.route("/api")
def getdata():
    with DATA_FILE.open(encoding="utf-8") as data_file:
        data = json.load(data_file)
    return jsonify(data)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)