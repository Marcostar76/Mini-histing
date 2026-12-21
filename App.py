from flask import Flask, request
import os
app = Flask(__name__)

def get_visites():
    try:
        n = 0
        if os.path.exists("compteur.txt"):
            with open("compteur.txt") as f:
                n = int(f.read().strip() or 0)
        n += 1
        with open("compteur.txt","w") as f:
            f.write(str(n))
        return n
    except:
        return 1

def get_msgs():
    try:
        if os.path.exists("messages.txt"):
            with open("messages.txt", encoding="utf-8") as f:
                return len(f.read().splitlines())
        return 0
    except:
        return 0

@app.route("/")
def home():
    v = get_visites()
    m = get_msgs()
    return f"""
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>body{{background:#ADD8E6;font-family:sans-serif;text-align:center;padding:20px}}
    a{{color:#4B0082;font-weight:700;margin:10px;text-decoration:none}}
    .box{{background:white;max-width:500px;margin:20px auto;padding:20px;border-radius:20px}}
    input,textarea{{width:95%;padding:12px;margin:8px;border:2px solid #ADD8E6;border-radius:10px}}
    button{{background:#4B0082;color:white;padding:13px 25px;border:none;border-radius:20px;font-weight:800}}</style></head>
    <body>
    <a href='/'>Accueil</a><a href='/about'>A propos</a><a href='/contact'>Contact</a>
    <h1>MINI-HISTING</h1><p>Projet de Marcostar76</p>
    <p>👀 Deja <b>{v}</b> visites | 💬 {m} messages</p>
    <div class='box'><h2>Contacte-moi</h2>
    <form action='/contact' method='POST'>
    <input name='nom' placeholder='Ton nom' required><br>
    <textarea name='message' placeholder='Ton message' required></textarea><br>
    <button>Envoyer</button></form></div>
    </body></html>
    """

@app.route("/about")
def about():
    return "<h1 style='text-align:center;font-family:sans-serif'>A propos<br><a href='/'>Retour</a></h1>"

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        nom = request.form.get("nom","")
        msg = request.form.get("message","")
        with open("messages.txt","a",encoding="utf-8") as f:
            f.write(f"{nom}: {msg}\n")
        return "<h1 style='text-align:center'>Merci ! Message recu 🎉<br><a href='/'>Retour</a></h1>"
    return "<h1 style='text-align:center'>Contact<br><a href='/'>Retour</a></h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
