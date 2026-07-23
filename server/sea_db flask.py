# sea_db.py
from flask import Flask, request

app = Flask(__name__)
DB_FILE = "db.txt"

@app.route("/")
def index():
    return "<h1>Hello, SEA DB!</h1>"

@app.route("/store", methods=["POST"])
def store_data():
    try:
        data = request.data.decode("utf-8")  # get raw string
        with open(DB_FILE, "w") as f:
            f.write(data)
        return data
    except Exception as e:
        return f"Error: {e}", 500

@app.route("/fetch", methods=["GET"])
def fetch_data():
    try:
        with open(DB_FILE, "r") as f:
            data = f.read()
        return data
    except Exception as e:
        return f"Error: {e}", 500

if __name__ == "__main__":
    app.run(debug=True)

