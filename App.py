from flask import Flask, request
import os
app = Flask(__name__)

def get_visites():
    try:
        n=0
        if os.path.exists("compteur.txt"):
            with open("compteur.txt") as f: n=int(f.read().strip() or 0)
        n+=1
        with open("compteur.txt","w") as f: f.write(str(n))
        return n
    except: return 1

def get_msgs():
    try:
        if os.path.exists("messages.txt"):
            with open("messages.txt",encoding="utf-8") as f: return f.read().splitlines()
        return []
    except: return []

CSS="body{background:#ADD8E6;font-family:sans-serif;margin:0;text-align:center}nav{display:flex;justify-content:space-between;padding:18px 6%;background:rgba(255,255,255,.7)}nav a{color:#4B0082;text-decoration:none;margin-left:12px;font-weight:800}.logo{font-weight:900;color:#4B0082;font-size:22px}.badge{background:#4B0082;color:white;padding:8px 18px;border-radius:30px;font-weight:800;font-size:13px}h1{font-size:42px;line-height:1.1}h1 span{color:#4B0082}.box{background:white;max-width:520px;margin:20px auto;padding:22px;border-radius:20px;box-shadow:0 4px 12px rgba(0,0,0,.1)}input,textarea{width:95%;padding:13px;margin:8px;border:2px solid #ADD8E6;border-radius:12px}button{background:#4B0082;color:white;padding:13px 26px;border:none;border-radius:30px;font-weight:800}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;padding:20px 6%}.card{background:white;padding:20px;border-radius:20px}.card b{color:#4B0082;font-size:28px}.card h3{color:#4B0082;margin:8px 0}.card p{color:#555;line-height:1.5}footer{padding:20px;font-weight:600}"

@app.route("/")
def home():
    v=get_visites(); m=len(get_msgs())
    return f"<html><head><meta name='viewport' content='width=device-width, initial-scale=1'><style>{CSS}</style></head><body><nav><div class='logo'>MINI-HISTING</div><div><a href='/'>Accueil</a><a href='/about'>A propos</a><a href='/contact'>Contact</a></div></nav><br><span class='badge'>✦ PROJET DE MARCOSTAR76 ✦</span><h1>Bienvenue sur<br><span>Mini-Histing</span></h1><p>Ton premier serveur qui marche vraiment.</p><p>👀 Deja <b>{v}</b> visites | 💬 {m} messages</p><div class='grid'><div class='card'><b>H</b><h3>Histoire</h3><p>Chaque grand projet commence par une premiere page.</p></div><div class='card'><b>I</b><h3>Innovation</h3><p>Tu as appris GitHub, Python, Flask et Render.</p></div><div class='card'><b>S</b><h3>Succes</h3><p>Ton site est Live, accessible partout dans le monde.</p></div><div class='card'><b>T</b><h3>Travail</h3><p>Tu corriges tes erreurs comme un vrai developpeur.</p></div></div><div class='box'><h2 style='color:#4B0082'>Contacte-moi</h2><form action='/contact' method='POST'><input name='nom' placeholder='Ton nom' required><br><textarea name='message' placeholder='Ton message' required></textarea><br><button>Envoyer</button></form><br><a href='/messages'>Voir les messages recus</a></div><footer>© 2026 Mini-Histing | Marcostar76</footer></body></html>"

@app.route("/about")
def about():
    return f"<html><head><style>{CSS}</style></head><body><h1>A propos</h1><div class='box'><p>Mini-Histing est le projet de Marcostar76.<br><br>Apprendre, creer, publier.</p><a href='/'>Retour</a></div></body></html>"

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method=="POST":
        nom=request.form.get("nom",""); msg=request.form.get("message","")
        with open("messages.txt","a",encoding="utf-8") as f: f.write(f"{nom}: {msg}\n")
        return f"<html><head><style>{CSS}</style></head><body><div class='box'><h1>Merci ! 🎉</h1><p>Message recu {nom} !</p><a href='/'>Retour</a></div></body></html>"
    return f"<html><head><style>{CSS}</style></head><body><div class='box'><h1>Contact</h1><form action='/contact' method='POST'><input name='nom' placeholder='Ton nom' required><br><textarea name='message' placeholder='Ton message' required></textarea><br><button>Envoyer</button></form><br><a href='/'>Retour</a></div></body></html>"

@app.route("/messages")
def messages():
    liste=get_msgs()
    html="<p>Aucun message pour le moment.</p>" if not liste else "".join([f"<p style='background:#f0f0f0;padding:10px;border-radius:10px;text-align:left'>💬 {x}</p>" for x in liste])
    return f"<html><head><style>{CSS}</style></head><body><h1>Messages recus ({len(liste)})</h1><div class='box'>{html}<br><a href='/'>Retour</a></div></body></html>"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=10000)
