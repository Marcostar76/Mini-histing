
from flask import Flask
import os

app = Flask(__name__)

def get_visites():
    try:
        if os.path.exists("compteur.txt"):
            with open("compteur.txt", "r") as f:
                n = int(f.read().strip() or 0)
        else:
            n = 0
        n += 1
        with open("compteur.txt", "w") as f:
            f.write(str(n))
        return n
    except:
        return 1

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mini-Histing | Marcostar76</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; font-family: 'Segoe UI', sans-serif; }}
body {{ background:#ADD8E6; color:#1a1a1a; min-height:100vh; }}
nav {{ display:flex; justify-content:space-between; align-items:center; padding:20px 6%; background:rgba(255,255,255,0.6); }}
.logo {{ font-size:26px; font-weight:900; font-family:'Algerian', 'Times New Roman', serif; color:#4B0082; }}
.logo span {{ color:#4B0082; }}
nav a {{ color:#4B0082; text-decoration:none; margin-left:20px; font-weight:700; }}
.hero {{ text-align:center; padding:60px 20px 30px; }}
.badge {{ background:#4B0082; color:white; padding:8px 18px; border-radius:30px; font-weight:800; font-size:13px; }}
.hero h1 {{ font-size:52px; line-height:1.1; margin:20px 0; color:#333; }}
.hero h1 span {{ color:#4B0082; font-family:'Algerian', 'Times New Roman', serif; font-size:64px; letter-spacing:2px; }}
.hero p {{ color:#333; font-size:18px; max-width:600px; margin:0 auto; }}
.compteur {{ display:inline-block; margin-top:25px; background:white; border:2px solid #4B0082; padding:12px 22px; border-radius:30px; font-weight:800; color:#333; }}
.compteur b {{ color:#4B0082; font-size:22px; }}
.buttons {{ margin-top:25px; }}
.btn {{ padding:14px 28px; border-radius:30px; border:none; font-size:16px; font-weight:800; cursor:pointer; margin:5px; }}
.btn-blue {{ background:#4B0082; color:white; }}
.btn-white {{ background:white; color:#4B0082; border:2px solid #4B0082; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:18px; padding:40px 6% 60px; }}
.card {{ background:white; padding:25px; border-radius:20px; border:1px solid #87CEEB; box-shadow:0 4px 12px rgba(0,0,0,0.08); }}
.card h3 {{ font-size:22px; margin-bottom:10px; color:#4B0082; }}
.card p {{ color:#555; line-height:1.6; }}
.card b {{ color:#4B0082; font-size:30px; font-family:'Algerian', serif; }}
footer {{ text-align:center; padding:25px; color:#333; border-top:1px solid white; font-weight:600; }}
</style>
</head>
<body>
<nav>
  <div class="logo">MINI-HISTING</div>
  <div><a href="/">Accueil</a><a href="/about">À propos</a></div>
</nav>
<div class="hero">
  <span class="badge">✦ PROJET DE MARCOSTAR76 ✦</span>
  <h1>Bienvenue sur<br><span>Mini-Histing</span></h1>
  <p>Ton premier serveur qui marche vraiment. Un projet créé, déployé et en ligne, comme un vrai développeur.</p>
  <br>
  <div class="compteur">👀 Déjà <b>{visites}</b> visites sur Mini-Histing !</div>
  <div class="buttons">
    <button class="btn btn-blue" onclick="alert('Bravo Marcostar76 ! Ton site marche ! 🎉')">🚀 Tester le site</button>
    <a href="/about"><button class="btn btn-white">Découvrir →</button></a>
  </div>
</div>
<div class="grid">
  <div class="card"><b>H</b><h3>Histoire</h3><p>Chaque grand projet commence par une première page. Celle-ci est la tienne.</p></div>
  <div class="card"><b>I</b><h3>Innovation</h3><p>Tu as appris GitHub, Python, Flask et Render en une seule journée.</p></div>
  <div class="card"><b>S</b><h3>Succès</h3><p>Ton site est Live. Accessible partout dans le monde avec un simple lien.</p></div>
  <div class="card"><b>T</b><h3>Technique</h3><p>Python + Flask + Gunicorn + Render. Une vraie stack de développeur.</p></div>
  <div class="card"><b>I</b><h3>Inspiration</h3><p>Si tu as pu faire ça, tu peux faire une app, un jeu, un business.</p></div>
  <div class="card"><b>N</b><h3>Nouveau départ</h3><p>Ce n'est que le début. Prochaine étape : un vrai projet complet.</p></div>
</div>
<footer>© 2026 Mini-Histing — Créé par Marcostar76 • Fait avec ❤️ à Fada N'Gourma</footer>
</body>
</html>
"""

@app.route('/')
def home():
    visites = get_visites()
    return HTML_TEMPLATE.format(visites=visites)

@app.route('/about')
def about():
    return """
    <body style="background:#ADD8E6;color:#1a1a1a;font-family:sans-serif;text-align:center;padding:80px 20px">
    <h1 style="font-size:44px;color:#4B0082;font-family:'Algerian',serif">Mini-Histing</h1>
    <h2 style="margin-top:10px">À propos de Mini-Histing</h2>
    <p style="color:#333;max-width:600px;margin:20px auto;line-height:1.8">Mini-Histing est le premier projet web de <b>Marcostar76</b>. Créé avec Python et Flask, déployé sur Render, il prouve qu'on peut partir de zéro et mettre un site en ligne.</p>
    <a href="/" style="background:#4B0082;color:white;padding:14px 28px;border-radius:30px;text-decoration:none;font-weight:800">← Retour à l'accueil</a>
    </body>
    """

if __name__ == '__main__':
    app.run(debug=True)
    
