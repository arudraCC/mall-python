from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def index():
    stores = ["Coffee Shop", "Bookstore", "Clothing", "Food Court"]
    return render_template("index.html", stores=stores)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)