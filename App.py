from flask import Flask, Response
import json
app = Flask(__name__)

MANIFEST = {"name":"XRAY TUNNEL","short_name":"XRAY TUNNEL","start_url":"/","display":"standalone","background_color":"#0f0a1e","theme_color":"#4B0082","icons":[{"src":"https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp","sizes":"512x512","type":"image/webp"}]}

SW = "self.addEventListener('install',e=>{self.skipWaiting()});self.addEventListener('fetch',e=>{e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))});"

HTML = r"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>XRAY TUNNEL</title><link rel="icon" href="https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp"><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#4B0082"><style>
*{box-sizing:border-box;margin:0;font-family:'Segoe UI',system-ui}body{background:#0f0a1e;color:#fff;padding:16px;padding-bottom:90px}
.top{display:flex;justify-content:space-between;align-items:center}.logo{font-weight:900;font-size:22px}.logo span{color:#a855f7}.badge{background:#4B0082;padding:6px 12px;border-radius:20px;font-size:12px;font-weight:800}
.hero{background:linear-gradient(135deg,#4B0082,#7c3aed);padding:22px;border-radius:20px;text-align:center;margin:16px 0}
.hero h1{font-size:26px}.hero p{opacity:.8;margin:6px 0 14px}
.status{font-size:44px;font-weight:900}.btn{background:#fff;color:#4B0082;border:none;padding:13px 22px;border-radius:30px;font-weight:900;width:100%;cursor:pointer}.btn2{background:#22c55e;color:#fff}.btn-orange{background:#FFB74D;color:#fff}
.card{background:#1e1740;padding:16px;border-radius:16px;margin:12px 0}
.card h3{margin-bottom:10px}input,select,textarea{width:100%;padding:13px;margin:6px 0;background:#0f0a1e;border:2px solid #3b2f6b;border-radius:12px;color:#fff;font-size:15px}textarea{height:80px}
.small{font-size:13px;color:#aaa;line-height:1.5}.srv{background:#0f0a1e;padding:14px;border-radius:12px;margin:8px 0;border-left:4px solid #a855f7}
.srv b{font-size:16px}.tag{background:#4B0082;padding:3px 8px;border-radius:10px;font-size:11px}
.del{background:#ef4444;color:#fff;border:none;padding:6px 12px;border-radius:20px;float:right}
.nav{position:fixed;bottom:0;left:0;right:0;background:#1e1740;display:flex;justify-content:space-around;padding:14px}.nav button{background:none;border:none;color:#fff;font-weight:800;font-size:14px}.nav button.on{color:#a855f7}
.hidden{display:none}
</style></head><body>
<div class="top"><div class="logo" id="stat">🔴 DÉCONNECTÉ</div><div class="badge">PWA • v1.0</div></div>
<div class="hero"><p>STATUT</p><div class="status">XRAY TUNNEL</div><p id="info">Aucun serveur sélectionné</p><button class="btn btn2" id="connBtn" onclick="toggle()">▶ CONNECTER</button><p class="small" style="margin-top:10px">Sans VPS, la connexion est en mode démo. Avec ton VPS, elle deviendra réelle.</p></div>

<div id="page-home">
<div class="card"><h3>📥 Importer une config</h3><textarea id="importLink" placeholder="Colle ici ton lien vless:// , vmess:// , trojan:// , ss://"></textarea><button class="btn btn-orange" onclick="importLink()">Importer fichier</button><p id="importMsg" class="small"></p></div>
<div class="card"><h3>✍️ Config Manuelle - Sans Fichier</h3>
<input id="mName" placeholder="Nom : Ex: XRAY Serveur 1">
<input id="mServer" placeholder="Serveur / IP">
<input id="mPort" placeholder="Port" value="443">
<input id="mUuid" placeholder="UUID / Mot de passe">
<select id="mType"><option value="VLESS">VLESS</option><option value="VMESS">VMESS</option><option value="TROJAN">TROJAN</option><option value="SS">SS</option></select>
<select id="mTls"><option value="tls">TLS : Oui</option><option value="none">TLS : Non</option></select>
<button class="btn btn-orange" onclick="addManual()">➕ Ajouter manuellement</button>
<p id="manualMsg" class="small"></p>
</div>
<div class="card"><h3>🖥️ Mes Serveurs (<span id="count">0</span>)</h3><div id="list"></div><p class="small" id="empty">Aucun serveur. Importe ton premier lien ci-dessus.</p></div>
</div>

<div id="page-gen" class="hidden">
<div class="card"><h3>⚙️ Générateur VLESS</h3>
<input id="gName" placeholder="Nom : Ex: XRAY Serveur 1">
<input id="gServer" placeholder="Serveur / IP : Ex: 123.45.67.89">
<input id="gPort" placeholder="Port : Ex: 443" value="443">
<input id="gUuid" placeholder="UUID">
<select id="gTls"><option value="tls">TLS : Oui (443)</option><option value="none">TLS : Non</option></select>
<input id="gSni" placeholder="SNI / Domaine : Ex: ton-domaine.com">
<button class="btn" onclick="genUuid()">🎲 Générer un UUID</button><br><br>
<button class="btn btn2" onclick="generate()">Générer le lien VLESS</button>
<textarea id="gOut" placeholder="Ton lien généré apparaîtra ici"></textarea>
<button class="btn" onclick="copyGen()">📋 Copier le lien</button></div>
</div>

<div id="page-about" class="hidden">
<div class="card"><h3>ℹ️ Comment ça marche ?</h3><p class="small">1. Tu importes un lien VLESS / VMESS<br>2. Lapp le décode et lenregistre<br>3. Tu sélectionnes un serveur<br>4. Tu cliques CONNECTER<br><br>Sans VPS = Mode Démo.<br>Avec VPS + Xray = VPN réel.<br><br><b>Prochaine étape :</b> Prendre un VPS Contabo ~4€/mois et installer Xray.</p></div>
<div class="card"><h3>📲 Installer lapp</h3><p class="small">Sur Chrome : Menu (3 points) > Ajouter à lécran daccueil > Installer.<br>Licône XRAY TUNNEL apparaîtra comme une vraie app.</p></div>
</div>

<div class="nav"><button id="n1" class="on" onclick="show('home')">🏠 Accueil</button><button id="n2" onclick="show('gen')">⚙️ Générateur</button><button id="n3" onclick="show('about')">ℹ️ Infos</button></div>

<script>
let servers = JSON.parse(localStorage.getItem('xray_servers')||'[]');
let selected = parseInt(localStorage.getItem('xray_sel')||'-1');
let connected = false;
function save(){localStorage.setItem('xray_servers',JSON.stringify(servers));localStorage.setItem('xray_sel',selected);render();}
function show(p){['home','gen','about'].forEach(x=>document.getElementById('page-'+x).classList.toggle('hidden',x!==p));['n1','n2','n3'].forEach((n,i)=>document.getElementById(n).classList.toggle('on',['home','gen','about'][i]===p));}
function render(){let l=document.getElementById('list');document.getElementById('count').innerText=servers.length;document.getElementById('empty').style.display=servers.length?'none':'block';l.innerHTML=servers.map((s,i)=>`<div class="srv"><button class="del" onclick="del(${i})">X</button><b>${s.name}</b> <span class="tag">${s.type}</span><br><span class="small">${s.server}:${s.port} • ${s.tls||''} • ${s.uuid? s.uuid.slice(0,8)+'...':''}</span><br><button class="btn" style="margin-top:8px;padding:8px" onclick="selectSrv(${i})">${selected===i?'✅ Sélectionné':'Sélectionner'}</button></div>`).join('');}
function selectSrv(i){selected=i;save();document.getElementById('info').innerText='Serveur: '+servers[i].name+' - '+servers[i].server; }
function del(i){servers.splice(i,1);if(selected===i)selected=-1;save();}
function importLink(){let v=document.getElementById('importLink').value.trim();if(!v)return alert('Colle un lien dabord');try{let s=parseLink(v);servers.push(s);save();document.getElementById('importMsg').innerText='✅ Importé: '+s.name+' ('+s.type+') - '+s.server+':'+s.port;document.getElementById('importLink').value='';}catch(e){document.getElementById('importMsg').innerText='❌ Lien invalide: '+e.message;}}
function parseLink(v){
if(v.startsWith('vless://')){let u=new URL(v);return{type:'VLESS',name:decodeURIComponent(u.hash.slice(1)||'VLESS'),server:u.hostname,port:u.port||'443',uuid:u.username,tls:u.searchParams.get('security')||'tls'};}
if(v.startsWith('trojan://')){let u=new URL(v);return{type:'TROJAN',name:decodeURIComponent(u.hash.slice(1)||'Trojan'),server:u.hostname,port:u.port||'443',uuid:u.username,tls:'tls'};}
if(v.startsWith('ss://')){return{type:'SS',name:'Shadowsocks',server:'serveur',port:'8388',uuid:'',tls:''};}
if(v.startsWith('vmess://')){let j=JSON.parse(atob(v.slice(8)));return{type:'VMESS',name:j.ps||'VMESS',server:j.add,port:j.port,uuid:j.id,tls:j.tls||''};}
if(v.startsWith('darktunnel://')){throw new Error('Format DarkTunnel verrouillé - utilise un lien vless:// en clair');}
throw new Error('Type non supporté');}
function addManual(){let n=document.getElementById('mName').value||'XRAY Serveur',s=document.getElementById('mServer').value,p=document.getElementById('mPort').value||'443',u=document.getElementById('mUuid').value,t=document.getElementById('mType').value,tls=document.getElementById('mTls').value;if(!s)return alert('Mets le serveur / IP');servers.push({type:t,name:n,server:s,port:p,uuid:u,tls:tls});save();document.getElementById('manualMsg').innerText='✅ Ajouté: '+n+' - '+s+':'+p;}
function genUuid(){let u='xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g,c=>{let r=Math.random()*16|0,v=c=='x'?r:(r&0x3|0x8);return v.toString(16)});document.getElementById('gUuid').value=u;}
function generate(){let n=document.getElementById('gName').value||'XRAY Serveur',s=document.getElementById('gServer').value,p=document.getElementById('gPort').value||'443',u=document.getElementById('gUuid').value,t=document.getElementById('gTls').value,sni=document.getElementById('gSni').value;if(!s||!u)return alert('Serveur et UUID obligatoires');let link=`vless://${u}@${s}:${p}?encryption=none&security=${t}&type=tcp${sni?'&sni='+sni:''}#${encodeURIComponent(n)}`;document.getElementById('gOut').value=link;servers.push({type:'VLESS',name:n,server:s,port:p,uuid:u,tls:t});save();}
function copyGen(){let o=document.getElementById('gOut');o.select();document.execCommand('copy');alert('Lien copié !');}
function toggle(){if(selected<0)return alert('Sélectionne un serveur dabord');connected=!connected;document.getElementById('stat').innerText=connected?'🟢 CONNECTÉ':'🔴 DÉCONNECTÉ';document.getElementById('connBtn').innerText=connected?'⏹ DÉCONNECTER':'▶ CONNECTER';document.getElementById('connBtn').style.background=connected?'#ef4444':'#22c55e';document.getElementById('connBtn').style.color='#fff';if(connected)document.getElementById('info').innerText='Connecté à: '+servers[selected].name+' (Mode Démo - VPS requis pour VPN réel)';}
render();
if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js');}
</script></body></html>"""

@app.route("/")
def home(): return HTML
@app.route("/manifest.json")
def manifest(): return Response(json.dumps(MANIFEST), mimetype="application/json")
@app.route("/sw.js")
def sw(): return Response(SW, mimetype="application/javascript")
if __name__=="__main__": app.run(host="0.0.0.0", port=10000)
