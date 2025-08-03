from flask import Flask, request, jsonify, redirect

app = Flask(__name__)
url_map = {}

@app.route("/", methods=["GET"])
def home():
    return '''
    <h2>URL Shortener</h2>
    <form action="/shorten" method="post">
        <input type="text" name="url" placeholder="Enter long URL">
        <input type="submit" value="Shorten">
    </form>
    '''

@app.route("/shorten", methods=["POST"])
def shorten_url():
    url = request.form.get("url") or request.json.get("url")
    if not url:
        return jsonify({"error": "URL is required"}), 400

    import random, string
    short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    url_map[short_code] = url
    return jsonify({"short_url": short_code})

@app.route("/shorten", methods=["GET"])
def shorten_get():
    return redirect("/")

@app.route("/<short_code>")
def redirect_url(short_code):
    long_url = url_map.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found", 404

# This is REQUIRED to run the app
if __name__ == "__main__":
    app.run(debug=True)
