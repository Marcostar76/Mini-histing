from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mini-Histing | Marcostar76</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; font-family: 'Segoe UI', sans-serif; }
body { background:#0f172a; color:white; min-height:100vh; }
nav { display:flex; justify-content:space-between; align-items:center; padding:20px 6%; background:rgba(255,255,255,0.05); }
.logo { font-size:24px; font-weight:900; }
.logo span { color:#38bdf8; }
nav a { color:white; text-decoration:none; margin-left:20px; font-weight:600; }
.hero { text-align:center; padding:70px 20px 40px; }
.badge { background:#38bdf8; color:#0f172a; padding:8px 18px; border-radius:30px; font-weight:800; font-size:13px; }
.hero h1 { font-size:52px; line-height:1.1; margin:20px 0; }
.hero h1 span { background:linear-gradient(90deg,#38bdf8,#a78bfa,#f472b6); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.hero p { color:#cbd5e1; font-size:18px; max-width:600px; margin:0 auto; }
.buttons { margin-top:30px; }
.btn { padding:14px 28px; border-radius:30px; border:none; font-size:16px; font-weight:800; cursor:pointer; margin:5px; }
.btn-blue { background:#38bdf8; color:#0f172a; }
.btn-white { background:white; color:#0f172a; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:18px; padding:40px 6% 60px; }
.card { background:#1e293b; padding:25px; border-radius:20px; border:1px solid #334155; }
.card h3 { font-size:22px; margin-bottom:10px; }
.card p { color:#94a3b8; line-height:1.6; }
.card b { color:#38bdf8; font-size:30px; }
footer { text-align:center; padding:25px; color:#64748b; border-top:1px solid #1e293b; }
</style>
</head>
<body>
<nav>
  <div class="logo">MINI-<span>HISTING</span></div>
  <div><a href="/">Accueil</a><a href="/about">À propos</a></div>
</nav>
<div class="hero">
  <span class="badge">✦ PROJET DE MARCOSTAR76 ✦</span>
  <h1>Bienvenue sur<br><span>Mini-Histing</span></h1>
  <p>Ton premier serveur qui marche vraiment. Un projet créé, déployé et en ligne, comme un vrai développeur.</p>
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
    return HTML

@app.route('/about')
def about():
    return """
    <body style="background:#0f172a;color:white;font-family:sans-serif;text-align:center;padding:80px 20px">
    <h1 style="font-size:40px">À propos de Mini-Histing</h1>
    <p style="color:#cbd5e1;max-width:600px;margin:20px auto;line-height:1.8">Mini-Histing est le premier projet web de <b>Marcostar76</b>. Créé avec Python et Flask, déployé sur Render, il prouve qu'on peut partir de zéro et mettre un site en ligne.</p>
    <a href="/" style="background:#38bdf8;color:#0f172a;padding:14px 28px;border-radius:30px;text-decoration:none;font-weight:800">← Retour à l'accueil</a>
    </body>
    """

if __name__ == '__main__':
    app.run(debug=True)
