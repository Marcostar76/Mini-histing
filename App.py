from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# --- MANIFEST AVEC TON NOUVEAU LOGO XT ---
MANIFEST = {
    "name": "XRAY TUNNEL",
    "short_name": "XRAY TUNNEL",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#0a1f14",
    "theme_color": "#0a1f14",
    "description": "XRAY TUNNEL - Config Manager",
    "icons": [{"src": "https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp", "sizes": "512x512", "type": "image/webp"}]
}

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>XRAY TUNNEL</title>
<link rel="icon" href="https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp">
<link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#0a1f14">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif}
body{background:#0a1f14;color:#fff;min-height:100vh;padding:15px}
.header{text-align:center;padding:20px 0}
.logo{font-size:32px;font-weight:900;letter-spacing:2px}
.logo span{color:#00ff88}
.subtitle{color:#aaa;font-size:13px;margin-top:5px}
.card{background:#123324;border:1px solid #1e4d32;border-radius:15px;padding:15px;margin:12px 0}
input,select,textarea{width:100%;padding:12px;margin:6px 0;border-radius:10px;border:1px solid #2a6b48;background:#0a1f14;color:#fff;font-size:14px}
button{width:100%;padding:13px;border:none;border-radius:10px;background:#00c853;color:#000;font-weight:900;font-size:15px;cursor:pointer;margin-top:8px}
button.sec{background:#1e4d32;color:#fff}
.serveur{background:#0a1f14;border:1px solid #2a6b48;border-radius:12px;padding:12px;margin:8px 0;display:flex;justify-content:space-between;align-items:center}
.serveur b{font-size:15px}
.serveur small{color:#aaa}
.del{background:#ff1744;color:#fff;width:auto;padding:8px 12px;font-size:12px}
.config-box{background:#000;border-radius:10px;padding:12px;font-size:12px;word-break:break-all;white-space:pre-wrap;max-height:200px;overflow:auto;border:1px solid #333}
</style>
</head>
<body>
<div class="header">
<div class="logo">XRAY <span>TUNNEL</span></div>
<div class="subtitle">Config Manager - VLESS / Xray</div>
</div>

<div class="card">
<h3>➕ Ajouter un serveur</h3>
<input id="nom" placeholder="Nom : Ex: XRAY Serveur 1">
<input id="adresse" placeholder="Adresse : Ex: 1.2.3.4 ou domaine.com">
<input id="port" placeholder="Port : Ex: 443" value="443">
<input id="uuid" placeholder="UUID">
<input id="sni" placeholder="SNI / Host : Ex: domaine.com">
<input id="chemin" placeholder="Path : Ex: /vless" value="/vless">
<button onclick="ajouter()">AJOUTER LE SERVEUR</button>
</div>

<div class="card">
<h3>📋 Mes Serveurs</h3>
<div id="liste"></div>
</div>

<div class="card">
<h3>🔗 Config Générée</h3>
<div id="config" class="config-box">Sélectionne un serveur pour voir la config...</div>
<button class="sec" onclick="copier()">COPIER LA CONFIG</button>
</div>

<script>
let serveurs = JSON.parse(localStorage.getItem('xray_servers') || '[]');
let sel = localStorage.getItem('xray_sel') || '';

function sauver(){
  localStorage.setItem('xray_servers', JSON.stringify(serveurs));
  localStorage.setItem('xray_sel', sel);
  afficher();
}
function ajouter(){
  let s = {
    nom: document.getElementById('nom').value || 'XRAY Serveur ' + (serveurs.length+1),
    adresse: document.getElementById('adresse').value,
    port: document.getElementById('port').value || '443',
    uuid: document.getElementById('uuid').value,
    sni: document.getElementById('sni').value,
    chemin: document.getElementById('chemin').value || '/vless'
  };
  if(!s.adresse || !s.uuid){ alert('Mets au moins Adresse et UUID'); return; }
  serveurs.push(s);
  sel = serveurs.length - 1;
  sauver();
  document.getElementById('nom').value='';
  document.getElementById('adresse').value='';
  document.getElementById('uuid').value='';
  document.getElementById('sni').value='';
}
function afficher(){
  let h = '';
  serveurs.forEach((s,i)=>{
    h += `<div class="serveur" onclick="sel=${i};sauver()"><div><b>${s.nom} ${sel==i?'✅':''}</b><br><small>${s.adresse}:${s.port}</small></div><button class="del" onclick="event.stopPropagation();supprimer(${i})">Supp.</button></div>`;
  });
  if(!serveurs.length) h = '<p style="color:#aaa">Aucun serveur pour le moment.</p>';
  document.getElementById('liste').innerHTML = h;
  if(serveurs[sel]){
    let s = serveurs[sel];
    let cfg = `vless://${s.uuid}@${s.adresse}:${s.port}?encryption=none&security=tls&sni=${s.sni}&fp=chrome&type=ws&host=${s.sni}&path=${encodeURIComponent(s.chemin)}#${encodeURIComponent(s.nom)}`;
    document.getElementById('config').innerText = cfg;
  }
}
function supprimer(i){ serveurs.splice(i,1); sel=''; sauver(); }
function copier(){
  let t = document.getElementById('config').innerText;
  navigator.clipboard.writeText(t).then(()=>alert('Config copiée !'));
}
afficher();
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/manifest.json')
def manifest():
    return jsonify(MANIFEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
