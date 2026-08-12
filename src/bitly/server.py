from flask import Flask, request, jsonify
from db2 import AppendOnlyDatabase

app = Flask(__name__)
db = AppendOnlyDatabase("append")

@app.route("/db/<key>", methods=["GET"])
def read(key):
    value = db.readfromDB(key)
    if value is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"key": key, "value": value})

@app.route("/db/<key>", methods=["PUT"])
def write(key):
    data = request.get_json()
    if data is None or "value" not in data:
        return jsonify({"error": "body must be JSON with a 'value'"}), 400
    db.appendonlywrites(key, data["value"])
    return jsonify({"ok": True, "key": key, "value": data["value"]})

if __name__ == "__main__":
    app.run(port=8001)
