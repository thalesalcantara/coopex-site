"""Faixa fixa do aplicativo COOPEX Clientes + lista de interessados.

Faixa fixa no rodapé inferior (sem atraso nem animação de propaganda),
com espaço reservado no fim da página para não cobrir o rodapé do site.

Módulo isolado: remover a chamada ``instalar_faixa_app`` em app.py desliga
tudo (faixa, página /app e cadastro) sem tocar no restante do site.

- "Quero ser avisado" pede nome e e-mail com consentimento, envia e-mail
  para a COOPEX pelo mesmo caminho do contato/currículo (Resend) e guarda
  o interessado em tabela própria (app_interessado), sem duplicar e-mail.
- A lista só é visível no painel administrativo (login existente), com
  exportação CSV e disparo único de lançamento (um e-mail em cópia oculta
  para todos, em lotes), marcando quem já foi avisado.
- App do CLIENTE já publicado na Google Play (COOPEX Clientes,
  com.coopex.cliente): o botão Play baixa de verdade e o QR (/app) manda
  Android direto para a loja. Na App Store ainda não tem: o botão Apple
  mostra "em construção, em breve, fique atento" e o "Quero ser avisado"
  guarda quem é iPhone na lista. Nunca aponta para o app do cooperado.
"""

import csv
import html
import io
import json
import re

from flask import Response, jsonify, redirect, request

# App do cliente publicado na Google Play; App Store ainda em construção.
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=com.coopex.cliente"
APP_STORE_URL = ""

_QR_PNG_B64 = "iVBORw0KGgoAAAANSUhEUgAAAXIAAAFyAQAAAADAX2ykAAACh0lEQVR4nO2bTYrjMBCF3xsJvLShD5CjyDdr5kh9A/sofYAGaS/zZiH5J2kyoRnHxENpkTjWt3hQlFR/ofCTNf76EQ4Yb7zxxhtvvPH3eNblwR4AkDzYJ7J8kGTdeE39xj/ggyQp1pfsAeh35wTASZJ0zT9bj/E78b5+pw4IH4BGAhovGQzxDUICCLh8kB7j9+X9zW8GAQxx8ihG/jhWj/H78rf2FTB5jAQATF5Ix+ox/jl8K2lY3obopCFV40vKt/yz9Ri/Kz+SJDuAfWpKLMX36MQeUwmfj9Vj/E58cdHbIuXYOWjsHHS792r6jX+wSvITIqABgBSdNMBVs5aTus01hRpeTb/xD9Y2uW3z9l2IMxMkmX1PyRdbltAqxFrQqE+thKCM4t0y+56Q3/pvtaXTelIXnzb/PS1f/fL6kK6+uj7NRUqz71n5RBbTDsmD7CYCydeNECfrL5yZJy/aFDQQPhuxbzPISwb7o/UYvxc/x8qS1qO5lLPWIDooW3x1Tn7JhdxyzW4DqhJEb+7kV9Nv/IO1xlca2qUJ3GZomPOjGk6bfU/LswdQpzbajLXTX+7kmhgfp8f4vfi5/pw6IHyfld229g/RY/y+/CbXnX/ORzOWIjQs/z05H2K1IMlGJfUNcWINsmD570n5cj7P3V2XgfaLQhshIHsgvWWg/fI6Ro/xT+GDltA5efA9TgRSo7WnxP5IPcbvzKc64Vxv4tQI4yWXwQ6Ez2ae3nlV/cbfWdsy1dIwqhsZc33D+kf/DV+K0E4Y2UgDJkqf/j7/bD3G/wu/qT/X0Zx2afcvNenB6pNn5atj1oFnB6Kdrmoew/WA3avpN/7vi/b/buONN954440/nP8D9onYj3V9HcUAAAAASUVORK5CYII="
_LOGO_URL = "/static/img/coopex-logo-320.png"
_PAGINAS_COM_FAIXA = {"/", "/sobre", "/servicos", "/anuncie", "/trabalhe", "/contato"}
_EMAIL_RE = re.compile(r"[^@\s]{1,100}@[^@\s]{1,140}\.[^@\s]{2,30}")


def validar_interesse(nome, email, consentimento):
    """Regra pura do cadastro (testável sem Flask/DB). Retorna erro ou None."""
    nome = (nome or "").strip()
    email = (email or "").strip().lower()
    if not (2 <= len(nome) <= 120):
        return "Informe seu nome."
    if not _EMAIL_RE.fullmatch(email):
        return "Informe um e-mail válido."
    if str(consentimento).lower() not in ("1", "true", "sim", "on"):
        return "Marque a autorização para receber o aviso quando o app chegar ao iPhone."
    return None


def _formulario_html(origem):
    return """
<form class="cfa-form" data-origem="__ORIGEM__" novalidate>
  <label>Seu nome <input name="nome" autocomplete="name" maxlength="120" required></label>
  <label>Seu e-mail <input name="email" type="email" autocomplete="email" maxlength="240" required></label>
  <input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;opacity:0">
  <label class="cfa-consent"><input type="checkbox" name="consentimento" value="1" required>
    Autorizo a COOPEX a guardar meu nome e e-mail e me avisar uma única vez
    quando o aplicativo para clientes estiver disponível para o meu aparelho.</label>
  <button type="submit" class="cfa-principal">Quero ser avisado</button>
  <p class="cfa-msg" role="status" aria-live="polite"></p>
</form>""".replace("__ORIGEM__", origem)


_FORM_JS = """
<script>
document.querySelectorAll(".cfa-form").forEach(function(f){
  f.addEventListener("submit",function(ev){
    ev.preventDefault();
    var msg=f.querySelector(".cfa-msg"), btn=f.querySelector("button[type=submit]");
    btn.disabled=true; msg.textContent="Enviando...";
    var dados=new FormData(f); dados.set("origem",f.dataset.origem||"site");
    fetch("/app/interesse",{method:"POST",body:dados})
      .then(function(r){return r.json().then(function(j){return {ok:r.ok,j:j}})})
      .then(function(x){
        msg.textContent=x.j.mensagem||"Pronto!";
        if(x.ok){f.querySelectorAll("input").forEach(function(i){i.value="";i.checked=false;});
          try{localStorage.setItem("coopex-faixa-app-cadastrado-v3","1")}catch(e){}}
      })
      .catch(function(){msg.textContent="Não foi possível enviar agora. Tente novamente.";})
      .finally(function(){btn.disabled=false;});
  });
});
</script>"""

_FORM_CSS = """
.cfa-form{display:grid;gap:10px;text-align:left}
.cfa-form label{display:grid;gap:4px;font-size:13.5px;font-weight:600;color:#10233f}
.cfa-form input[type=text],.cfa-form input:not([type]){font:inherit}
.cfa-form input[name=nome],.cfa-form input[name=email]{font:inherit;padding:12px 14px;border:1.5px solid #c9d8ec;border-radius:12px;min-height:48px}
.cfa-form .cfa-consent{display:flex;gap:9px;align-items:flex-start;font-weight:400;color:#43536b;line-height:1.45}
.cfa-form .cfa-consent input{width:20px;height:20px;flex:none;margin-top:1px}
.cfa-form .cfa-msg{margin:0;font-size:13.5px;color:#0b4ea2;min-height:18px}
"""


def _faixa_html():
    return """
<style>
#coopex-faixa-app{position:fixed;left:0;right:0;bottom:0;z-index:9990;background:linear-gradient(100deg,#06244d,#0b4ea2);color:#fff;border-top:1px solid rgba(255,255,255,.18);box-shadow:0 -6px 24px rgba(4,26,58,.28);padding:12px 20px calc(12px + env(safe-area-inset-bottom));display:flex;align-items:center;gap:16px;flex-wrap:wrap;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
#coopex-faixa-app[hidden]{display:none!important}
#coopex-faixa-app *{box-sizing:border-box}
#coopex-faixa-app .cfa-logo{background:#fff;border-radius:14px;padding:8px 12px;position:relative;flex:none}
#coopex-faixa-app .cfa-logo img{height:46px;width:auto;display:block}
#coopex-faixa-app .cfa-selo{position:absolute;top:-11px;right:-9px;background:linear-gradient(180deg,#ffd76a,#e8a91c);color:#4a3200;font-weight:800;font-size:10px;letter-spacing:.06em;padding:4px 9px;border-radius:999px;box-shadow:0 3px 8px rgba(0,0,0,.25);white-space:nowrap}
#coopex-faixa-app .cfa-txt{flex:1 1 260px;min-width:220px}
#coopex-faixa-app .cfa-txt h2{margin:0 0 3px;font-size:20px;line-height:1.2;color:#fff}
#coopex-faixa-app .cfa-txt p{margin:0;color:#cfe2fb;font-size:13.5px;line-height:1.4}
#coopex-faixa-app .cfa-acoes{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
#coopex-faixa-app button{font:inherit;cursor:pointer}
#coopex-faixa-app button:focus-visible{outline:3px solid #ffd76a;outline-offset:2px}
.cfa-principal{border:0;border-radius:999px;padding:13px 22px;font-weight:700;font-size:14.5px;background:#fff;color:#0b3f83;min-height:48px;cursor:pointer}
#coopex-faixa-aviso .cfa-principal{background:#0b4ea2;color:#fff;width:100%}
#coopex-faixa-app .cfa-loja{border:1.5px solid rgba(255,255,255,.55);background:transparent;color:#fff;border-radius:999px;padding:8px 16px;font-size:13px;line-height:1.15;text-align:left;min-height:48px}
#coopex-faixa-app .cfa-loja small{display:block;color:#bcd6f7;font-size:10.5px}
#coopex-faixa-app .cfa-qr{text-align:center;flex:none}
#coopex-faixa-app .cfa-qr img{width:74px;height:74px;background:#fff;border-radius:10px;padding:5px;display:block}
#coopex-faixa-app .cfa-qr div{font-size:11px;color:#cfe2fb;margin-top:3px}
#coopex-faixa-app .cfa-fechar{position:absolute;top:8px;right:10px;background:none;border:0;color:#cfe2fb;font-size:18px;cursor:pointer;width:40px;height:40px;border-radius:50%}
#coopex-faixa-aviso{position:fixed;inset:0;background:rgba(4,20,44,.55);display:none;align-items:center;justify-content:center;z-index:9991;padding:20px;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
#coopex-faixa-aviso .cfa-caixa{background:#fff;border-radius:20px;max-width:400px;width:100%;padding:26px;box-shadow:0 18px 50px rgba(0,0,0,.3);color:#10233f;position:relative;max-height:92vh;overflow:auto}
#coopex-faixa-aviso h3{margin:0 24px 8px 0;font-size:19px}
#coopex-faixa-aviso p{color:#43536b;line-height:1.5;font-size:14.5px;margin:0 0 16px}
#coopex-faixa-aviso .cfa-x{position:absolute;top:10px;right:12px;background:none;border:0;font-size:18px;color:#5a6b82;cursor:pointer;width:40px;height:40px}
__FORM_CSS__
@media(max-width:640px){#coopex-faixa-app{padding:10px 14px calc(10px + env(safe-area-inset-bottom));gap:10px}#coopex-faixa-app .cfa-qr{display:none}#coopex-faixa-app .cfa-txt{flex:1 1 180px;min-width:160px}#coopex-faixa-app .cfa-txt h2{font-size:16px}#coopex-faixa-app .cfa-txt p{font-size:12.5px}#coopex-faixa-app .cfa-logo{padding:6px 9px}#coopex-faixa-app .cfa-logo img{height:34px}#coopex-faixa-app .cfa-acoes{gap:8px}.cfa-principal{padding:11px 18px;min-height:44px}#coopex-faixa-app .cfa-loja{min-height:44px;padding:7px 13px}}
</style>
<div id="coopex-faixa-app" role="region" aria-label="Aplicativo COOPEX Clientes">
  <button type="button" class="cfa-fechar" id="cfa-fechar" aria-label="Fechar aviso do aplicativo">✕</button>
  <div class="cfa-logo"><span class="cfa-selo">NOVO</span><img src="__LOGO__" alt="COOPEX entregas" width="140" height="46"></div>
  <div class="cfa-txt"><h2>Peça pelo app da Coopex</h2>
  <p>Já disponível para Android: peça, veja o preço e acompanhe suas entregas pelo celular. Para iPhone, em breve.</p></div>
  <div class="cfa-acoes">
    <button type="button" class="cfa-principal" id="cfa-avisar">Quero ser avisado</button>
    <button type="button" class="cfa-loja" id="cfa-play">▶ Google Play<small>Baixar agora</small></button>
    <button type="button" class="cfa-loja" id="cfa-apple"> App Store<small>Em breve</small></button>
  </div>
  <div class="cfa-qr"><img src="data:image/png;base64,__QR__" alt="QR code para coopexentregas.com.br/app" width="74" height="74"><div>Aponte a câmera</div></div>
</div>
<div id="coopex-faixa-aviso" role="dialog" aria-modal="true" aria-labelledby="cfa-aviso-titulo" hidden>
  <div class="cfa-caixa">
    <button type="button" class="cfa-x" id="cfa-aviso-x" aria-label="Fechar">✕</button>
    <h3 id="cfa-aviso-titulo"></h3><p id="cfa-aviso-texto"></p>
    <div id="cfa-aviso-form" hidden>__FORM__</div>
    <button type="button" class="cfa-principal" id="cfa-aviso-ok">Entendi</button>
  </div>
</div>
<script>
(function(){
  "use strict";
  var PLAY="__PLAY__", APPLE="__APPLE__";
  var faixa=document.getElementById("coopex-faixa-app"), aviso=document.getElementById("coopex-faixa-aviso");
  if(!faixa||!aviso) return;
  var caminho=(location.pathname||"").toLowerCase();
  function esconder(){faixa.hidden=true;faixa.style.display="none";document.body.style.paddingBottom="";}
  if(["pedido","pagamento","checkout","area-do-cliente","admin"].some(function(p){return caminho.indexOf(p)>-1})){esconder();return;}
  try{
    // v3: quem fechou/cadastrou nas versões anteriores volta a ver a faixa.
    localStorage.removeItem("coopex-faixa-app-fechada-v2");
    localStorage.removeItem("coopex-faixa-app-cadastrado-v2");
    var fechada=+localStorage.getItem("coopex-faixa-app-fechada-v3");
    var idade=Date.now()-fechada;
    if(fechada && idade>=0 && idade < 30*24*3600*1000){esconder();return;}
    // Cadastro no "Quero ser avisado" NÃO esconde a faixa: o botão da
    // Google Play continua útil para quem já deixou o e-mail do iPhone.
  }catch(e){}
  faixa.hidden=false; faixa.style.display="flex";
  // Faixa fixa: visível de imediato, reservando espaço no fim da página
  // para o rodapé do site não ficar escondido atrás dela.
  function reservar(){if(!faixa.hidden)document.body.style.paddingBottom=faixa.offsetHeight+"px";}
  reservar();
  window.addEventListener("resize",reservar);
  window.addEventListener("load",reservar);
  document.getElementById("cfa-fechar").onclick=function(){
    esconder();
    try{localStorage.setItem("coopex-faixa-app-fechada-v3",Date.now())}catch(e){}
  };
  function mostrar(titulo,texto,comForm){
    document.getElementById("cfa-aviso-titulo").textContent=titulo;
    document.getElementById("cfa-aviso-texto").textContent=texto;
    document.getElementById("cfa-aviso-form").hidden=!comForm;
    document.getElementById("cfa-aviso-ok").hidden=!!comForm;
    aviso.hidden=false; aviso.style.display="flex";
  }
  function fechar(){aviso.hidden=true;aviso.style.display="none";}
  document.getElementById("cfa-aviso-ok").onclick=fechar;
  document.getElementById("cfa-aviso-x").onclick=fechar;
  aviso.addEventListener("click",function(ev){if(ev.target===aviso)fechar();});
  document.getElementById("cfa-avisar").onclick=function(){
    mostrar("Quero ser avisado","O aplicativo já está na Google Play. Para iPhone ainda está em construção: deixe seu nome e e-mail e avisaremos uma única vez, quando estiver na App Store.",true);
  };
  function loja(url,nome){
    if(url){window.open(url,"_blank","noopener");return;}
    mostrar("Em construção","Nosso aplicativo para iPhone ainda está em construção e em breve estará na App Store. Fique atento — ou deixe seu e-mail em \\u201cQuero ser avisado\\u201d.",false);
  }
  document.getElementById("cfa-play").onclick=function(){loja(PLAY,"Google Play");};
  document.getElementById("cfa-apple").onclick=function(){loja(APPLE,"App Store");};
})();
</script>
__FORM_JS__
""".replace("__FORM_CSS__", _FORM_CSS).replace("__FORM__", _formulario_html("faixa")) \
   .replace("__FORM_JS__", _FORM_JS).replace("__LOGO__", _LOGO_URL) \
   .replace("__QR__", _QR_PNG_B64).replace("__PLAY__", PLAY_STORE_URL) \
   .replace("__APPLE__", APP_STORE_URL)


def _pagina_app_html():
    return """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Aplicativo COOPEX Clientes</title><link rel="icon" href="/favicon.png">
<style>
*{box-sizing:border-box;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
body{margin:0;background:linear-gradient(160deg,#06244d,#0b4ea2);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:22px}
.caixa{background:#fff;border-radius:24px;max-width:440px;width:100%;padding:30px;box-shadow:0 24px 60px rgba(0,0,0,.35);color:#10233f;text-align:center}
.caixa img.logo{height:54px;width:auto}
.selo{display:inline-block;background:linear-gradient(180deg,#ffd76a,#e8a91c);color:#4a3200;font-weight:800;font-size:11px;letter-spacing:.06em;padding:5px 12px;border-radius:999px;margin:14px 0 6px}
h1{margin:4px 0 8px;font-size:25px} p{color:#43536b;line-height:1.55;font-size:15px}
.lojas{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:18px 0}
.loja{border:1.5px solid #c9d8ec;background:#fff;color:#0b3f83;border-radius:999px;padding:9px 18px;font-size:14px;cursor:pointer;min-height:48px;line-height:1.15}
.loja small{display:block;color:#5a6b82;font-size:10.5px}
.cfa-principal{background:#0b4ea2;color:#fff;width:100%}
.voltar{display:inline-block;margin-top:16px;color:#0b4ea2;font-size:14px}
__FORM_CSS__
</style></head><body><main class="caixa">
<img class="logo" src="__LOGO__" alt="COOPEX entregas"><br><span class="selo">NOVO</span>
<h1>Peça pelo app da Coopex</h1>
<p>Nosso aplicativo para clientes já está na Google Play: pedir, ver o
preço, pagar e acompanhar suas entregas de moto pelo celular. Para iPhone
ainda está em construção — deixe seu nome e e-mail e avisaremos uma única
vez, quando estiver na App Store.</p>
__FORM__
<div class="lojas">
<button type="button" class="loja" onclick="loja('__PLAY__','Google Play')">▶ Google Play<small>Baixar agora</small></button>
<button type="button" class="loja" onclick="loja('__APPLE__','App Store')"> App Store<small>Em breve</small></button>
</div>
<a class="voltar" href="/">← Voltar ao site</a>
</main>
<script>
(function(){
  var ua=navigator.userAgent||"";
  var PLAY="__PLAY__", APPLE="__APPLE__";
  // QR único: Android vai direto à Play Store; iPhone vê o aviso/formulário.
  if(/Android/i.test(ua) && PLAY) location.replace(PLAY);
  else if(/iPhone|iPad|iPod/i.test(ua) && APPLE) location.replace(APPLE);
})();
function loja(url,nome){
  if(url){window.open(url,"_blank","noopener");return;}
  alert("Nosso aplicativo para iPhone ainda está em construção e em breve estará na App Store. Fique atento!");
}
</script>
__FORM_JS__
</body></html>""".replace("__FORM_CSS__", _FORM_CSS).replace("__FORM__", _formulario_html("pagina-app")) \
   .replace("__FORM_JS__", _FORM_JS).replace("__LOGO__", _LOGO_URL) \
   .replace("__PLAY__", PLAY_STORE_URL).replace("__APPLE__", APP_STORE_URL)


def instalar_faixa_app(app, db_run, rows, one, send_email, login_required, agora_iso, env):
    """Liga faixa, /app, cadastro e lista do admin. Retorna a faixa HTML."""

    def garantir_tabela():
        db_run("""CREATE TABLE IF NOT EXISTS app_interessado (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            consentimento INTEGER NOT NULL DEFAULT 1,
            origem TEXT NOT NULL DEFAULT 'site',
            criado_em TEXT,
            avisado_em TEXT
        )""")

    faixa = _faixa_html()

    @app.after_request
    def _injetar_faixa(resposta):
        try:
            if (request.method == "GET" and request.path in _PAGINAS_COM_FAIXA
                    and resposta.status_code == 200
                    and "text/html" in (resposta.content_type or "")
                    and not resposta.direct_passthrough):
                corpo = resposta.get_data(as_text=True)
                if "</body>" in corpo and "coopex-faixa-app" not in corpo:
                    resposta.set_data(corpo.replace("</body>", faixa + "</body>", 1))
        except Exception:
            pass  # a faixa nunca pode quebrar a página
        return resposta

    @app.get("/app")
    @app.get("/app/")
    def pagina_app():
        return Response(_pagina_app_html(), mimetype="text/html",
                        headers={"Cache-Control": "no-store"})

    @app.post("/app/interesse")
    def registrar_interesse_app():
        if request.form.get("website"):  # honeypot, igual ao contato
            return jsonify(ok=False, mensagem="Não foi possível enviar."), 400
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        erro = validar_interesse(nome, email, request.form.get("consentimento"))
        if erro:
            return jsonify(ok=False, mensagem=erro), 400
        origem = (request.form.get("origem") or "site").strip()[:30]
        try:
            garantir_tabela()
            existente = one("SELECT id FROM app_interessado WHERE email = ? LIMIT 1", email)
            if existente:
                return jsonify(ok=True, ja_cadastrado=True,
                               mensagem="Você já está na lista! Avisaremos quando o app estiver na App Store.")
            db_run("INSERT INTO app_interessado (nome, email, consentimento, origem, criado_em) "
                   "VALUES (?, ?, 1, ?, ?)", nome, email, origem, agora_iso())
        except Exception:
            return jsonify(ok=False,
                           mensagem="Não foi possível registrar agora. Tente novamente."), 503
        # Mesmo caminho do elogio/reclamação/currículo: e-mail para a COOPEX.
        # Se o e-mail falhar, o cadastro na lista continua valendo.
        try:
            send_email("Interesse no aplicativo COOPEX — " + nome,
                       "Uma pessoa pediu para ser avisada quando o aplicativo "
                       "para clientes estiver na App Store (iPhone).\n\n"
                       f"Nome: {nome}\nE-mail: {email}\nOrigem: {origem}\n\n"
                       "Ela já entrou na lista de interessados do painel "
                       "administrativo do site (App — interessados).", email)
        except Exception:
            pass
        return jsonify(ok=True, mensagem="Pronto! Avisaremos por e-mail quando o aplicativo estiver na App Store.")

    def _lista():
        garantir_tabela()
        return rows("SELECT id, nome, email, origem, criado_em, avisado_em "
                    "FROM app_interessado ORDER BY criado_em ASC, id ASC")

    @app.get("/admin-coopex/app-interessados")
    @app.get("/admin-site/app-interessados")
    def admin_app_interessados():
        if not login_required():
            return redirect("/admin-coopex")
        interessados = _lista()
        if request.args.get("formato") == "csv":
            saida = io.StringIO()
            escritor = csv.writer(saida)
            escritor.writerow(["nome", "email", "origem", "criado_em", "avisado_em"])
            for i in interessados:
                escritor.writerow([i.get("nome"), i.get("email"), i.get("origem"),
                                   i.get("criado_em"), i.get("avisado_em") or ""])
            return Response(saida.getvalue(), mimetype="text/csv",
                            headers={"Content-Disposition":
                                     "attachment; filename=interessados-app-coopex.csv",
                                     "Cache-Control": "no-store"})
        linhas = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(str(i.get("nome") or "")), html.escape(str(i.get("email") or "")),
                html.escape(str(i.get("origem") or "")), html.escape(str(i.get("criado_em") or "")),
                "avisado" if i.get("avisado_em") else "aguardando")
            for i in interessados) or '<tr><td colspan="5">Nenhum interessado ainda.</td></tr>'
        pendentes = sum(1 for i in interessados if not i.get("avisado_em"))
        corpo = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>App — interessados | COOPEX</title>
<style>body{{font-family:system-ui,sans-serif;margin:24px;color:#10233f}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #d7e2f0;padding:9px;text-align:left;font-size:14px}}
input{{font:inherit;padding:11px 14px;border:1.5px solid #c9d8ec;border-radius:12px;min-height:48px;width:min(520px,100%)}}
button{{font:inherit;font-weight:700;border:0;border-radius:999px;padding:13px 22px;background:#0b4ea2;color:#fff;cursor:pointer;min-height:48px}}
.caixa{{background:#eef3f9;border-radius:16px;padding:18px;margin:20px 0;display:grid;gap:12px}}</style></head><body>
<h1>Interessados no aplicativo</h1>
<p>{len(interessados)} pessoa(s) na lista · {pendentes} aguardando o aviso de lançamento.
<a href="?formato=csv">Exportar CSV</a> · <a href="/admin-coopex/painel">Voltar ao painel</a></p>
<table><tr><th>Nome</th><th>E-mail</th><th>Origem</th><th>Cadastro</th><th>Situação</th></tr>{linhas}</table>
<form class="caixa" method="post" action="/admin-coopex/app-interessados/disparar">
<h2 style="margin:0">Disparo único de lançamento</h2>
<p style="margin:0">Envia <b>um único e-mail</b> em cópia oculta para todos os que ainda
não foram avisados (em lotes de 50), dizendo que o app está liberado, com o link abaixo.
Quem já foi avisado não recebe de novo.</p>
<label>Link do aplicativo <input name="link" type="url" required placeholder="https://..."></label>
<label>Para confirmar, digite ENVIAR <input name="confirmacao" required autocomplete="off"></label>
<button type="submit">Enviar para todos os aguardando</button>
</form></body></html>"""
        return Response(corpo, mimetype="text/html", headers={"Cache-Control": "no-store"})

    @app.post("/admin-coopex/app-interessados/disparar")
    @app.post("/admin-site/app-interessados/disparar")
    def admin_app_disparar():
        if not login_required():
            return redirect("/admin-coopex")
        link = request.form.get("link", "").strip()
        if request.form.get("confirmacao", "").strip() != "ENVIAR" or not link.startswith("https://"):
            return Response("Confira o link (https) e a confirmação ENVIAR.",
                            status=400, mimetype="text/plain")
        garantir_tabela()
        pendentes = rows("SELECT id, email FROM app_interessado WHERE avisado_em IS NULL "
                         "ORDER BY id ASC")
        if not pendentes:
            return Response("Ninguém aguardando aviso.", mimetype="text/plain")
        # Mesmo provedor/segredos do e-mail do site; um e-mail por lote,
        # destinatários em cópia oculta para ninguém ver o e-mail do outro.
        from js import JSON, fetch
        from pyodide.ffi import run_sync
        key = getattr(env(), "RESEND_API_KEY", None)
        sender = getattr(env(), "SITE_MAIL_FROM", None)
        if not key or not sender:
            return Response("Serviço de e-mail ainda não configurado.", status=503,
                            mimetype="text/plain")
        enviados = 0
        for inicio in range(0, len(pendentes), 50):
            lote = pendentes[inicio:inicio + 50]
            payload = {
                "from": str(sender), "to": ["contato@coopexentregas.com.br"],
                "bcc": [i["email"] for i in lote],
                "subject": "O aplicativo COOPEX está liberado!",
                "text": ("Olá!\n\nVocê pediu para ser avisado e chegou a hora: "
                         "o aplicativo COOPEX para clientes está liberado.\n\n"
                         f"Baixe aqui: {link}\n\n"
                         "Peça e acompanhe suas entregas de moto pelo celular.\n\n"
                         "COOPEX Entregas — cooperativa de motoboys de Natal/RN"),
            }
            options = {"method": "POST",
                       "headers": {"Authorization": "Bearer " + str(key),
                                   "Content-Type": "application/json"},
                       "body": json.dumps(payload)}
            resposta = run_sync(fetch("https://api.resend.com/emails",
                                      JSON.parse(json.dumps(options))))
            if not resposta.ok:
                return Response(f"Envio interrompido após {enviados} pessoa(s). "
                                "Quem já recebeu ficou marcado; tente de novo para o restante.",
                                status=502, mimetype="text/plain")
            for i in lote:
                db_run("UPDATE app_interessado SET avisado_em = ? WHERE id = ?",
                       agora_iso(), i["id"])
            enviados += len(lote)
        return redirect("/admin-coopex/app-interessados")

    return faixa
