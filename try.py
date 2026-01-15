from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# ---------- PART 1 : API ROUTE ----------
@app.route("/api")
def api_data():
    f = open("data.txt", "r")
    data = f.read().splitlines()
    f.close()
    return jsonify(data)


# ---------- PART 2 : MONGODB FORM ----------
client = MongoClient("PASTE_YOUR_MONGODB_ATLAS_URL_HERE")
db = client["assignment3"]
collection = db["users"]

@app.route("/", methods=["GET", "POST"])
def form():
    error = None
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]
            collection.insert_one({
                "name": name,
                "email": email
            })
            return redirect("/success")
        except Exception as e:
            error = str(e)

    return render_template("form.html", error=error)


@app.route("/success")
def success():
    return "Data submitted successfully"


if __name__ == "__main__":
    app.run(debug=True)
