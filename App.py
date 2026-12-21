from flask import Flask, request, g
from markupsafe import escape
import sqlite3, os

app = Flask(__name__)
DB = "site.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.execute("CREATE TABLE IF NOT EXISTS visites(id INTEGER PRIMARY KEY, total INTEGER)")
        g.db.execute("CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, message TEXT, date DATETIME DEFAULT CURRENT_TIMESTAMP)")
        g.db.execute("INSERT OR IGNORE INTO visites(id, total) VALUES(1, 0)")
        g.db.commit()
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop("db", None)
    if db: db.close()

def add_visite():
    db = get_db()
    db.execute("UPDATE visites SET total = total + 1 WHERE id=1")
    db.commit()
    return db.execute("SELECT total FROM visites WHERE id=1").fetchone()[0]

def count_msgs():
    return get_db().execute("SELECT COUNT(*) FROM messages").fetchone()[0]

CSS = """
:root{--violet:#4B0082;--bleu:#ADD8E6;--bg:#f4f6fb;--card:#fff;--text:#1a1a1a}
*{margin:0;padding:0;box-sizing:border-box;font-family:'Segoe UI',system-ui,sans-serif}
body{background:var(--bg);color:var(--text);line-height:1.6}
nav{position:sticky;top:0;background:#fff;display:flex;justify-content:space-between;align-items:center;padding:16px 6%;box-shadow:0 2px 10px rgba(0,0,0,.06);z-index:10}
.logo{font-weight:900;color:var(--violet);font-size:22px;letter-spacing:1px}
nav a{color:var(--violet);text-decoration:none;margin-left:18px;font-weight:700;font-size:15px}
.hero{background:var(--bleu);padding:70px 6% 50px;text-align:center}
.badge{background:var(--violet);color:#fff;padding:8px 18px;border-radius:30px;font-size:13px;font-weight:800}
.hero h1{font-size:48px;line-height:1.1;margin:20px 0}
.hero h1 span{color:var(--violet)}
.hero p{max-width:620px;margin:0 auto;color:#333;font-size:18px}
.stats{display:flex;justify-content:center;gap:14px;margin-top:25px;flex-wrap:wrap}
.stat{background:#fff;padding:14px 24px;border-radius:30px;font-weight:800;border:2px solid var(--violet)}
.section{max-width:1100px;margin:0 auto;padding:50px 6%}
.section h2{text-align:center;color:var(--violet);font-size:32px;margin-bottom:30px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.card{background:var(--card);padding:26px;border-radius:18px;box-shadow:0 4px 14px rgba(0,0,0,.06)}
.card h3{color:var(--violet);margin-bottom:8px}
.card p{color:#555}
.box{background:#fff;max-width:600px;margin:0 auto;padding:30px;border-radius:20px;box-shadow:0 4px 14px rgba(0,0,0,.08)}
input,textarea{width:100%;padding:14px;margin:8px 0;border:2px solid #e1e5ee;border-radius:12px;font-size:16px;outline:none}
input:focus,textarea:focus{border-color:var(--violet)}
.btn{background:var(--violet);color:#fff;padding:14px 28px;border:none;border-radius:30px;font-weight:800;cursor:pointer;font-size:16px;width:100%}
footer{text-align:center;padding:30px;color:#666;border-top:1px solid #ddd}
@media(max-width:600px){.hero h1{font-size:34px}nav{flex-direction:column;gap:10px}}
"""

BASE = """<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>Mini-Histing | Marcostar76</title><style>{css}</style></head><body>
<nav><div class='logo'>MINI-HISTING</div><div><a href='/'>Accueil</a><a href='/about'>À propos</a><a href='/services'>Services</a><a href='/contact'>Contact</a></div></nav>{content}<footer>© 2026 Mini-Histing — Marcostar76. Tous droits réservés.</footer></body></html>"""

@app.route("/")
def home():
    v = add_visite(); m = count_msgs()
    content = f"""
    <div class='hero'><span class='badge'>PROJET DE MARCOSTAR76</span>
    <h1>Bienvenue sur<br><span>Mini-Histing</span></h1>
    <p>Un site web rapide, fiable et professionnel. Créé, déployé et en ligne.</p>
    <div class='stats'><div class='stat'>👀 {v} visites</div><div class='stat'>💬 {m} messages</div><div class='stat'>✅ 100% En ligne</div></div></div>
    <div class='section'><h2>Ce que je fais</h2><div class='grid'>
    <div class='card'><h3>H — Histoire</h3><p>Chaque projet a une histoire. La mienne commence ici, avec un premier site qui fonctionne vraiment.</p></div>
    <div class='card'><h3>I — Innovation</h3><p>Utilisation des technologies modernes : Python, Flask, SQLite, Render et GitHub.</p></div>
    <div class='card'><h3>S — Sérieux</h3><p>Un travail propre, un code structuré, un site qui ne plante pas.</p></div>
    <div class='card'><h3>T — Travail</h3><p>Rigueur, correction des erreurs, amélioration continue. C'est comme ça qu'on devient développeur.</p></div>
    </div></div>
    <div class='section'><div class='box'><h2>Contact rapide</h2>
    <form action='/contact' method='POST'><input name='nom' placeholder='Ton nom' maxlength='50' required><textarea name='message' placeholder='Ton message' maxlength='500' rows='4' required></textarea><button class='btn'>Envoyer le message</button></form>
    <p style='text-align:center;margin-top:12px'><a href='/messages'>Voir les messages reçus</a></p></div></div>
    """
    return BASE.format(css=CSS, content=content)

@app.route("/about")
def about():
    content = "<div class='section'><div class='box'><h2>À propos</h2><p><b>Mini-Histing</b> est le projet de <b>Marcostar76</b>.</p><br><p>Objectif : créer des sites web efficaces, rapides et utiles. Pas des jouets. Des outils qui fonctionnent.</p><br><p>Technologies : Python, Flask, SQLite, HTML / CSS.</p><br><a href='/'>← Retour à l'accueil</a></div></div>"
    return BASE.format(css=CSS, content=content)

@app.route("/services")
def services():
    content = "<div class='section'><h2>Services</h2><div class='grid'><div class='card'><h3>Création de site web</h3><p>Site vitrine rapide, propre, adapté mobile et PC.</p></div><div class='card'><h3>Page de contact</h3><p>Formulaire qui enregistre les messages de vos visiteurs.</p></div><div class='card'><h3>Mise en ligne</h3><p>Déploiement sur Render, avec domaine et suivi des visites.</p></div></div></div>"
    return BASE.format(css=CSS, content=content)

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        nom = request.form.get("nom","").strip()[:50]
        msg = request.form.get("message","").strip()[:500]
        if not nom or not msg:
            return BASE.format(css=CSS, content="<div class='section'><div class='box'><h2>Erreur</h2><p>Nom et message obligatoires.</p><br><a href='/'>Retour</a></div></div>")
        db = get_db()
        db.execute("INSERT INTO messages(nom, message) VALUES(?,?)", (nom, msg))
        db.commit()
        return BASE.format(css=CSS, content=f"<div class='section'><div class='box'><h2>Merci {escape(nom)} !</h2><p>Ton message a bien été enregistré.</p><br><a href='/'>Retour à l'accueil</a></div></div>")
    content = "<div class='section'><div class='box'><h2>Contacte-moi</h2><form action='/contact' method='POST'><input name='nom' placeholder='Ton nom' maxlength='50' required><textarea name='message' placeholder='Ton message' maxlength='500' rows='5' required></textarea><button class='btn'>Envoyer</button></form></div></div>"
    return BASE.format(css=CSS, content=content)

@app.route("/messages")
def messages():
    rows = get_db().execute("SELECT nom, message, date FROM messages ORDER BY id DESC").fetchall()
    items = "".join([f"<div style='background:#f4f6fb;padding:14px;border-radius:12px;margin-bottom:10px;text-align:left'><b>{escape(r[0])}</b><br>{escape(r[1])}<br><small>{r[2]}</small></div>" for r in rows]) or "<p>Aucun message pour le moment.</p>"
    content = f"<div class='section'><div class='box'><h2>Messages reçus ({len(rows)})</h2>{items}<br><a href='/'>Retour</a></div></div>"
    return BASE.format(css=CSS, content=content)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
