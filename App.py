from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Bienvenue sur Mini-Histing</h1>
    <p>Ton premier serveur marche !</p>
    <p>Projet de Marcostar76</p>
    """

@app.route("/ping")
def ping():
    return {"status": "ok", "message": "Serveur en ligne"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
