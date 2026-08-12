from flask import Flask, redirect, request, jsonify
from flask_cors import CORS
from bitly import Bitly

app = Flask(__name__)
CORS(app)
bitly = Bitly()

@app.route("/shorten", methods = ["POST"])
def shorten():
    data = request.get_json()
    long_url = data["url"]
    short = bitly.userPost(long_url)
    return jsonify({"shorturl": short})


@app.route("/<code>")
def resolve(code):
    long_url = bitly.getLongUrl(code)
    if long_url is None:
        return jsonify({"error": "not found"}), 404
    return redirect(long_url)

if __name__ == "__main__":          
    app.run(port=8000)