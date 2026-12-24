from flask import Flask
from backend.routes import api, error

app = Flask(__name__, static_folder="../frontend", static_url_path="")
app.register_blueprint(api)

@app.get("/")
def home():
    return app.send_static_file("index.html")

@app.errorhandler(500)
def server_error(e):
    return error("INTERNAL_ERROR", "Unexpected server error.", 500)

if __name__ == "__main__":
    app.run(port=5000)