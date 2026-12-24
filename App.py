from flask import Flask, Response
import json
app = Flask(__name__)

MANIFEST = {"name":"XRAY TUNNEL","short_name":"XRAY TUNNEL","start_url":"/","display":"standalone","background_color":"#0f0a1e","theme_color":"#4B0082","icons":[{"src":"https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp","sizes":"512x512","type":"image/webp","purpose":"any"}]}
SW = "self.addEventListener('install',e=>{self.skipWaiting()});self.addEventListener('activate',e=>{e.waitUntil(clients.claim())});self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))});"

HTML = r"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>XRAY TUNNEL</title><link rel="icon" href="https://i.ibb.co/1fHkqLm5/IMG-20261221-WA0031.webp"><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#4B0082"><style>
<style>
*{box-sizing:border-box;margin:0;font-family:'Segoe UI',system-ui}
html,body{width:100%;overflow-x:hidden}
body{background:#0f0a1e;color:#fff;padding:16px;padding-bottom:90px}
.top{display:flex;justify-content:space-between;align-items:center;gap:10px}
.logo{font-weight:900;font-size:20px}
.badge{background:#4B0082;padding:6px 12px;border-radius:20px;font-size:12px;font-weight:800;white-space:nowrap}
.hero{background:linear-gradient(135deg,#4B0082,#7c3aed);padding:22px;border-radius:20px;text-align:center;margin:16px 0}
.status{font-size:42px;font-weight:900;color:#FF6D00;letter-spacing:1px;line-height:1.1;word-break:break-word;text-shadow:0 2px 0 #fff,0 4px 12px rgba(0,0,0,.45)}
.btn{background:#fff;color:#4B0082;border:none;padding:13px 22px;border-radius:30px;font-weight:900;width:100%;cursor:pointer}
.btn2{background:#22c55e;color:#fff}
.btn-orange{background:#FFB74D;color:#fff}
.card{background:#1e1740;padding:16px;border-radius:16px;margin:12px 0}
input,select,textarea{width:100%;max-width:100%;padding:13px;margin:6px 0;background:#0f0a1e;border:2px solid #3b2f6b;border-radius:12px;color:#fff;font-size:15px}
textarea{height:80px}
.small{font-size:13px;color:#aaa;line-height:1.5}
.srv{background:#0f0a1e;padding:14px;border-radius:12px;margin:8px 0;border-left:4px solid #a855f7}
.tag{background:#4B0082;padding:3px 8px;border-radius:10px;font-size:11px}
.del{background:#ef4444;color:#fff;border:none;padding:6px 12px;border-radius:20px;float:right}
.nav{position:fixed;bottom:0;left:0;right:0;background:#1e1740;display:flex;justify-content:space-around;padding:14px}
.nav button{background:none;border:none;color:#fff;font-weight:800}
.nav button.on{color:#a855f7}
.hidden{display:none}
</style>
</style></head><body>
<div class="top"><div class="logo" id="stat">🔴 DÉCONNECTÉ</div><div class="badge">PWA • v1.1</div></div>
<div class="hero"><p>STATUT</p><div class="status">XRAY TUNNEL</div><p id="info">Aucun serveur sélectionné</p><button class="btn btn2" id="connBtn" onclick="toggle()">▶ TESTER (MODE DÉMO)</button><p class="small" style="margin-top:10px">Mode démo uniquement. Un vrai VPN Android nécessite une app native avec VpnService + Xray.</p></div>
<div id="page-home">
<div class="card"><h3>📥 Importer une config</h3><textarea id="importLink" placeholder="Colle ici ton lien vless:// , vmess:// , trojan:// , ss://"></textarea><button class="btn btn-orange" onclick="importLink()">Importer</button><p id="importMsg" class="small"></p></div>
<div class="card"><h3>✍️ Config Manuelle</h3><input id="mName" placeholder="Nom"><input id="mServer" placeholder="Serveur / IP"><input id="mPort" placeholder="Port" value="443" inputmode="numeric"><input id="mUuid" placeholder="UUID / Mot de passe"><select id="mType"><option>VLESS</option><option>VMESS</option><option>TROJAN</option><option>SS</option></select><select id="mTls"><option value="tls">TLS : Oui</option><option value="none">TLS : Non</option></select><button class="btn btn-orange" onclick="addManual()">➕ Ajouter</button><p id="manualMsg" class="small"></p></div>
<div class="card"><h3>🖥️ Mes Serveurs (<span id="count">0</span>)</h3><div id="list"></div><p class="small" id="empty">Aucun serveur.</p></div>
</div>
<div id="page-gen" class="hidden"><div class="card"><h3>⚙️ Générateur VLESS</h3><input id="gName" placeholder="Nom"><input id="gServer" placeholder="Serveur / IP"><input id="gPort" value="443" inputmode="numeric"><input id="gUuid" placeholder="UUID"><select id="gTls"><option value="tls">TLS : Oui</option><option value="none">TLS : Non</option><option value="reality">Reality</option></select><input id="gSni" placeholder="SNI"><button class="btn" onclick="genUuid()">🎲 Générer un UUID sécurisé</button><br><br><button class="btn btn2" onclick="generate()">Générer le lien VLESS</button><textarea id="gOut"></textarea><button class="btn" onclick="copyGen()">📋 Copier</button></div></div>
<div id="page-about" class="hidden"><div class="card"><h3>ℹ️ Infos</h3><p class="small">Import et génération fonctionnent. La connexion réelle n'est pas possible en PWA seule.</p></div></div>
<div class="nav"><button id="n1" class="on" onclick="show('home')">🏠 Accueil</button><button id="n2" onclick="show('gen')">⚙️ Générateur</button><button id="n3" onclick="show('about')">ℹ️ Infos</button></div>
<script>
let servers=[];try{servers=JSON.parse(localStorage.getItem('xray_servers')||'[]')}catch(e){servers=[]}
let selected=parseInt(localStorage.getItem('xray_sel')||'-1');if(selected>=servers.length)selected=-1;
let connected=false;
const $=id=>document.getElementById(id);
function esc(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function validPort(p){p=parseInt(p);return p>=1&&p<=65535?p:null}
function save(){localStorage.setItem('xray_servers',JSON.stringify(servers));localStorage.setItem('xray_sel',selected);render()}
function show(p){['home','gen','about'].forEach(x=>$('page-'+x).classList.toggle('hidden',x!==p));['n1','n2','n3'].forEach((n,i)=>$(n).classList.toggle('on',['home','gen','about'][i]===p))}
function render(){$('count').textContent=servers.length;$('empty').style.display=servers.length?'none':'block';
$('list').innerHTML=servers.map((s,i)=>`<div class="srv"><button class="del" onclick="del(${i})">X</button><b>${esc(s.name)}</b> <span class="tag">${esc(s.type)}</span><br><span class="small">${esc(s.server)}:${esc(s.port)} • ${esc(s.tls||'')} • ${esc(s.uuid?s.uuid.slice(0,8)+'...':'')}</span><br><button class="btn" style="margin-top:8px;padding:8px" onclick="selectSrv(${i})">${selected===i?'✅ Sélectionné':'Sélectionner'}</button></div>`).join('');
if(selected>=0&&servers[selected])$('info').textContent='Serveur: '+servers[selected].name+' - '+servers[selected].server;}
function selectSrv(i){selected=i;connected=false;updateBtn();save()}
function del(i){if(!confirm('Supprimer ce serveur ?'))return;servers.splice(i,1);if(selected===i)selected=-1;else if(selected>i)selected--;connected=false;updateBtn();save()}
function b64(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';return decodeURIComponent(escape(atob(s)))}
function parseLink(v){
 if(v.startsWith('vless://')||v.startsWith('trojan://')){let u=new URL(v);if(!u.hostname||!u.username)throw new Error('Serveur ou identifiant manquant');let p=validPort(u.port||443);if(!p)throw new Error('Port invalide');return{type:v.startsWith('vless')?'VLESS':'TROJAN',name:decodeURIComponent(u.hash.slice(1)||u.protocol.replace(':','')),server:u.hostname,port:p,uuid:decodeURIComponent(u.username),tls:u.searchParams.get('security')||'tls',raw:v}}
 if(v.startsWith('vmess://')){let j=JSON.parse(b64(v.slice(8)));if(!j.add||!j.id)throw new Error('VMess incomplet');return{type:'VMESS',name:j.ps||'VMESS',server:j.add,port:validPort(j.port)||443,uuid:j.id,tls:j.tls||'none',raw:v}}
 if(v.startsWith('ss://')){let body=v.slice(5);let name='Shadowsocks';if(body.includes('#')){let a=body.split('#');body=a[0];name=decodeURIComponent(a.slice(1).join('#'))}body=body.split('?')[0];
  if(body.includes('@')){let u=new URL('ss://'+body);let cred=u.username;try{cred=b64(cred)}catch(e){}return{type:'SS',name,server:u.hostname,port:validPort(u.port)||8388,uuid:cred,tls:'',raw:v}}
  let d=b64(body);let m=d.match(/^(.+):(.+)@(.+):(\d+)$/);if(!m)throw new Error('SS invalide');return{type:'SS',name,server:m[3],port:validPort(m[4]),uuid:m[1]+':'+m[2],tls:'',raw:v}}
 throw new Error('Type non supporté')}
function importLink(){let v=$('importLink').value.trim();if(!v)return alert("Colle un lien d'abord");try{let s=parseLink(v);servers.push(s);selected=servers.length-1;save();$('importMsg').textContent='✅ Importé: '+s.name;$('importLink').value=''}catch(e){$('importMsg').textContent='❌ Lien invalide: '+e.message}}
function addManual(){let s=$('mServer').value.trim(),p=validPort($('mPort').value),u=$('mUuid').value.trim();if(!s||!p||!u)return alert('Serveur, port valide et UUID/mot de passe obligatoires');servers.push({type:$('mType').value,name:$('mName').value.trim()||'XRAY Serveur',server:s,port:p,uuid:u,tls:$('mTls').value});selected=servers.length-1;save();$('manualMsg').textContent='✅ Ajouté'}
function genUuid(){$('gUuid').value=crypto.randomUUID?crypto.randomUUID():([1e7]+-1e3+-4e3+-8e3+-1e11).replace(/[018]/g,c=>(c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>c/4).toString(16))}
function generate(){let s=$('gServer').value.trim(),p=validPort($('gPort').value),u=$('gUuid').value.trim(),n=$('gName').value.trim()||'XRAY Serveur';if(!s||!p||!u)return alert('Serveur, port valide et UUID obligatoires');let q=new URLSearchParams({encryption:'none',security:$('gTls').value,type:'tcp'});if($('gSni').value.trim())q.set('sni',$('gSni').value.trim());let link=`vless://${encodeURIComponent(u)}@${s}:${p}?${q}#${encodeURIComponent(n)}`;$('gOut').value=link;servers.push({type:'VLESS',name:n,server:s,port:p,uuid:u,tls:$('gTls').value,raw:link});selected=servers.length-1;save()}
async function copyGen(){try{await navigator.clipboard.writeText($('gOut').value);alert('Lien copié !')}catch(e){$('gOut').select();document.execCommand('copy')}}
function updateBtn(){$('stat').textContent=connected?'🟡 MODE DÉMO':'🔴 DÉCONNECTÉ';$('connBtn').textContent=connected?'⏹ ARRÊTER LE TEST':'▶ TESTER (MODE DÉMO)';$('connBtn').style.background=connected?'#ef4444':'#22c55e'}
function toggle(){if(selected<0||!servers[selected])return alert("Sélectionne un serveur d'abord");connected=!connected;updateBtn();$('info').textContent=connected?'Test démo: '+servers[selected].name+' (aucun tunnel VPN réel)':'Serveur: '+servers[selected].name}
render();if('serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js');
</script></body></html>"""

@app.route("/")
def home(): return HTML
@app.route("/manifest.json")
def manifest(): return Response(json.dumps(MANIFEST), mimetype="application/json")
@app.route("/sw.js")
def sw(): return Response(SW, mimetype="application/javascript")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
