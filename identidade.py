"""Recursos públicos independentes dos estilos e scripts da administração."""
import hashlib

CSS = r'''@font-face{
  font-family:Jakarta;
  src:url(/static/fonts/jakarta-latin.woff2) format("woff2");
  font-style:normal;font-weight:200 800;font-display:swap;
}
:root{
  --ink:#0c2345;--body:#455972;--muted:#5b6d85;--blue:#065edb;--deep:#044cb9;
  --paper:#fff;--mist:#eaf4ff;--ice:#e9f2ff;--line:#dce5f0;--gold:#efa918;--sun:#ffca46;
  --width:1240px;--gap:clamp(24px,5.65vw,112px);--header:82px;--radius:18px;
  font:500 16px/1.62 Jakarta,Arial,sans-serif;color:var(--body);background:var(--paper);
  -webkit-text-size-adjust:100%;scroll-padding-top:calc(var(--header) + 12px);
}
*{box-sizing:border-box}
body,h1,h2,h3,p,figure,ul,fieldset{margin:0}
body{min-height:100vh;display:flex;flex-direction:column;word-spacing:.035em}
main{flex:1}
button,a,input,select,textarea,summary{-webkit-tap-highlight-color:transparent}
button,a,summary{color:inherit;cursor:pointer;text-decoration:none;transition:color .18s,background-color .18s,border-color .18s,box-shadow .18s,transform .18s}
button,input,select,textarea{font:inherit;letter-spacing:inherit}
button{padding:0;border:none;background:none}
button:disabled{cursor:wait;opacity:.6}
a:hover,.text-link:hover{color:var(--deep)}
:focus-visible{outline:3px solid #408af1;outline-offset:4px}
:where(section,main)[tabindex="-1"]:focus{outline:none}
[hidden]{display:none!important}
img{display:block;max-width:100%}
iframe,fieldset{border:0;min-width:0;padding:0}
h1,h2,h3,strong,b,summary{color:var(--ink)}
h1,h2,h3{font-weight:780;line-height:1.17;letter-spacing:-.039em;word-spacing:.04em;text-wrap:balance}
h1{font-size:clamp(36px,3.45vw,52px)}
h2{font-size:clamp(21px,1.65vw,26px)}
h3{font-size:19px}
em{font-style:normal;color:var(--blue)}
p{overflow-wrap:anywhere;text-wrap:pretty}
p+p{margin-top:.8em}
small{display:block;color:var(--muted);font-size:13px}
.icon{display:block;fill:none;stroke:currentColor;stroke-width:1.85;stroke-linecap:round;stroke-linejoin:round;width:21px;height:21px;flex:none}
.container{width:min(calc(100% - 2 * var(--gap)),var(--width));margin-inline:auto}
.eyebrow{display:flex;align-items:center;gap:12px;color:var(--blue);font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.135em;line-height:1.5}
.eyebrow:before{content:"";display:block;width:32px;height:2px;background:currentColor}
.actions,.heading-row,.dialog-head,.cx-contact-dialog-head,.client-tools{display:flex;align-items:center;gap:14px}
.actions{flex-wrap:wrap}
.btn,.text-link{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-weight:730;letter-spacing:-.012em;line-height:1.4}
.btn{min-height:50px;padding:13px 22px;font-size:15px;border-radius:11px;text-align:center;border:1px solid transparent}
.primary,.customer-access{background:var(--blue);color:white}
.primary{box-shadow:0 5px 14px #075bd81c}
.secondary{color:var(--ink);background:#ffffffeb;border-color:#cddbec}
.secondary .icon{color:#128059}
.secondary:hover{color:var(--blue);border-color:var(--blue);background:white}
.primary:hover,.customer-access:hover{color:white;background:var(--deep);box-shadow:0 6px 15px #074cb229}
.btn:active{transform:translateY(1px)}
.text-link{color:var(--blue);font-size:14px;gap:6px}
.text-link .icon{width:17px;height:17px;stroke-width:2.1}
.text-link:hover{text-decoration:underline;text-underline-offset:4px}
.skip{position:fixed;z-index:50;left:8px;top:-100px;background:white;padding:12px 24px;border-radius:8px}
.skip:focus{top:8px}

/* Cabeçalho compartilhado */
.mast{background:var(--paper);z-index:10;position:sticky;top:0;box-shadow:0 1px 0 #102e5912}
.nav{display:flex;height:var(--header);align-items:center;justify-content:space-between;gap:18px}
.brand img{width:clamp(140px,11.1vw,164px);height:auto}
#mainNavigation{display:flex;gap:clamp(16px,2.05vw,34px);align-items:stretch;height:100%}
#mainNavigation a{color:#263e5c;font-weight:640;letter-spacing:-.012em;font-size:clamp(13px,1.01vw,15px);white-space:nowrap;display:flex;align-items:center;position:relative}
#mainNavigation a:hover,#mainNavigation a[aria-current]{color:var(--blue)}
#mainNavigation a[aria-current]:after{content:"";position:absolute;bottom:16px;left:0;right:0;height:2.5px;background:var(--blue);border-radius:3px}
.menu-btn{display:none}
.customer-access{font-size:14px;min-height:44px;padding:11px 19px;gap:8px;border-radius:10px;white-space:nowrap}
.customer-access .icon{width:18px;height:18px;stroke-width:2}
.site-flashes{margin-top:18px}
.flash{background:#edfaf5;color:#096344;border-radius:10px;padding:12px 18px;font-weight:650}
.flash.erro{background:#fff0ed;color:#943418}

/* A fotografia ocupa toda a altura, com respiro para a ponte e a moto. */
.hero{position:relative;isolation:isolate;--ocean:#075fda;background:var(--ocean);display:grid;align-items:center;min-height:max(430px,34.25vw)}
.hero-scene{position:absolute;inset:0 0 0 auto;width:81%;z-index:-1;background:#53bfff;clip-path:ellipse(121% 236% at 150% 124%)}
.hero-bg{width:100%;height:100%;object-fit:cover;object-position:76% 60%;clip-path:ellipse(121% 236% at 150.68% 124%)}
.hero-copy{width:46%;padding-block:clamp(46px,4.2vw,82px)}
.hero h1{font-size:clamp(48px,4.55vw,68px);line-height:1.105;letter-spacing:-.05em;word-spacing:.045em;margin-block:19px 21px}
.hero h1.custom-title{font-size:clamp(36px,3.1vw,50px);overflow-wrap:anywhere}
.hero p{font-size:clamp(16px,1.25vw,19px);line-height:1.65;max-width:27em;letter-spacing:-.008em;color:#fff}
.hero .actions{margin-top:29px}
.hero .eyebrow{color:#e0f4ff}
.hero .eyebrow:before{background:var(--sun);height:3px}
.hero h1{color:white}
.hero h1 em{color:#dcf5ff}
.hero .primary{background:var(--sun);box-shadow:0 4px 12px #00378028;color:#08284e;font-weight:790;gap:18px}
.hero .primary:hover{background:#ffdc77;box-shadow:0 5px 14px #002c6b38}
.hero .secondary{color:white;border-color:#ffffffad;background:transparent}
.hero .secondary .icon{color:inherit}
.hero .secondary:hover{background:#ffffff29;border-color:white}
.hero.no-photo{background:linear-gradient(120deg,#085bd4,#0780ef)}
.no-photo .hero-copy{width:min(100%,860px)}
.trust{background:#f5f9ff}
.trust-row{display:grid;grid-template-columns:1.03fr 1fr 1.06fr;padding-block:30px;align-items:center}
.trust-row>:is(a,button){display:flex;align-items:center;gap:18px;text-align:left;color:var(--body);min-width:0}
.trust-row>:not(:first-child){border-left:1px solid var(--line);padding-left:clamp(22px,3.3vw,56px)}
.trust-row>:not(:last-child){padding-right:clamp(20px,2.8vw,42px)}
.trust-row img{object-fit:contain;flex:none;width:55px;height:55px}
.trust-row>:is(a,button)>.icon{width:39px;height:39px;color:var(--blue);stroke-width:1.55}
.trust-row strong{display:flex;align-items:center;gap:4px;font-weight:760;line-height:1.3;font-size:clamp(16px,1.27vw,19px);letter-spacing:-.025em}
.trust-row strong .icon{width:16px;height:16px;color:var(--blue)}
.trust-row :is(button,a):hover strong{color:var(--blue)}
.trust-row span:not(.region-text){display:block;font-size:clamp(13px,.98vw,15px);margin-top:5px;line-height:1.55}

/* Avaliações e parceiros */
.home-reviews{background:#e1efff;padding-block:34px}
.review-layout{display:grid;grid-template-columns:clamp(215px,17.5vw,260px) minmax(0,1fr) 40px;gap:clamp(14px,1.6vw,28px);align-items:center}
.review-heading h2{display:flex;align-items:center;gap:9px;font-size:clamp(16px,1.23vw,20px);letter-spacing:-.025em;font-weight:750}
.review-heading h2 svg{width:27px;height:27px}
.score-line{display:flex;align-items:center;gap:15px;margin-block:15px}
.score-line b{color:var(--blue);font-size:49px;letter-spacing:-.055em;font-weight:780;line-height:1.1;font-variant-numeric:tabular-nums}
.score-line small{margin-top:4px}
.review-heading .text-link{margin-top:3px;font-size:13px}
.track{display:flex;gap:var(--space);position:relative;min-width:0;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-inline:contain;scrollbar-width:none}
.track::-webkit-scrollbar{display:none}
.track>*{min-width:0;flex:0 0 calc((100% + var(--space))/var(--count) - var(--space));scroll-snap-align:start}
.review-track{--space:16px;--count:3;align-items:stretch}
.review{background:white;border:1px solid #e4ebf4;border-radius:15px;padding:18px 19px;min-height:166px;line-height:1.45}
.review header{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:10px;align-items:center}
.review header strong{display:block;font-size:14px;font-weight:760;letter-spacing:-.015em;text-overflow:ellipsis;white-space:nowrap;overflow:hidden}
.review header small{font-size:12px;margin-top:1px}
.review header svg{width:19px;height:19px}
.avatar{display:grid;place-items:center;border-radius:50%;width:38px;height:38px;position:relative;overflow:hidden;background:#e5efff;color:#1655ac;font-weight:750}
.avatar img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.review:nth-child(3n+2) .avatar{background:#def3f1;color:#226465}
.review:nth-child(3n+3) .avatar{background:#eeeafe;color:#584999}
.stars{font:20px/1 Arial,sans-serif;letter-spacing:1px;width:max-content;position:relative;color:#dae2ed}
.stars>span+span{position:absolute;inset:0 auto 0 0;white-space:nowrap;overflow:hidden;color:var(--gold)}
.review .stars{font-size:17px;margin-block:13px 7px}
.review p{font-size:14px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.review .more{font-size:13px;margin:2px 0 -4px;padding-block:4px}
.arrows{display:flex;gap:9px}
.arrows button,.menu-btn,.dialog-head button,.cx-dialog-close{width:39px;height:39px;border:1px solid #d7e2ef;background:white;color:var(--ink);border-radius:50%;align-items:center;justify-content:center;flex:none}
.arrows button,.dialog-head button,.cx-dialog-close{display:flex}
.arrows button:hover,.dialog-head button:hover,.cx-dialog-close:hover{color:var(--blue);border-color:currentColor}
.review-layout .arrows{flex-direction:column-reverse}
.home-partners{padding-block:32px 40px}
.heading-row h2{margin-right:auto;color:var(--blue)}
.heading-row .text-link{margin-right:12px}
.partner-track{scroll-snap-type:none;overflow-anchor:none;--count:9;--space:24px;margin-top:24px}
.home-partner{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;font-size:14px;font-weight:700;overflow-wrap:anywhere}
.home-partner img{height:80px;width:100%;object-fit:contain;transition:transform .2s;transform:scale(.94)}
.home-partner:hover img{transform:scale(1)}
.partner-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:24px 18px;padding:16px 0}
.partner-grid a{justify-content:flex-start}
/* Rodapé da cooperativa */
.site-footer{background:#065bcf;color:white;position:relative;overflow:hidden}
.site-footer a{font-size:14px;font-weight:580;line-height:1.5;color:white;width:fit-content}
.site-footer a:hover{text-decoration:underline;text-underline-offset:4px}
.site-footer :focus-visible,.hero :focus-visible{outline-color:white}
.footer-row{display:flex;align-items:center;justify-content:space-between;gap:24px;padding-block:21px}
.footer-company .footer-name{font-size:23px;line-height:1.2;letter-spacing:-.045em;font-weight:800}
.footer-name span{font-weight:520}
.footer-company p{font-size:14px;color:#e3f2ff;margin-top:10px;line-height:1.55}
.footer-contact,.footer-nav{display:flex;flex-direction:column;gap:10px}
.footer-contact a,.footer-legal a{display:flex;align-items:center;gap:10px;overflow-wrap:anywhere}
.site-footer .icon{width:19px;height:19px}
.footer-legal{border-top:1px solid #ffffff42;display:flex;justify-content:space-between;gap:10px;align-items:center;padding-block:16px}
.footer-legal span,.footer-legal a{font-size:13px;color:#eef7ff}
.somos-wrap{position:relative;display:flex;align-items:center;justify-content:center;isolation:isolate}
.somos-wrap:before{content:"";position:absolute;inset:-25px -30px -25px 15%;background:radial-gradient(ellipse,#83daff57,transparent 69%);z-index:-1}
.coop-caption{display:flex;flex-direction:column;gap:4px;align-items:flex-end;margin-right:8px}
.coop-caption strong{font-size:24px;font-weight:780;letter-spacing:-.04em;color:white;line-height:1.18}
.coop-caption .season-label{color:#fff;font-size:14px;text-align:right;line-height:1.3;max-width:135px}
.somos-wrap img{height:129px;width:126px;object-fit:contain;filter:drop-shadow(0 4px 4px #002a6845)}
.season-prop{height:93px;width:90px;margin:21px 0 0 -14px}
.season-corner{position:absolute;top:0;left:0;width:clamp(34px,3.8vw,68px);pointer-events:none}
.season-corner.right{left:auto;right:0;transform:scaleX(-1)}
@media(max-width:1140px){
 .footer-row{gap:18px}
 .footer-nav{display:none}
 .somos-wrap img{height:116px;width:112px}
 .season-prop{width:82px;height:82px}
}
@media(max-width:890px){
 .footer-row{display:grid;grid-template-columns:1fr auto;gap:16px}
 .footer-contact{grid-row:2}
 .somos-wrap{grid-row:1/3;grid-column:2}
 .footer-company p br{display:none}
 .footer-legal span,.footer-legal a{font-size:12px}
}
@media(max-width:700px){
 .footer-row{display:flex;flex-direction:column;gap:21px;padding:29px 0 15px;text-align:center}
 .footer-company p{margin-top:6px;max-width:320px}
 .footer-contact{gap:13px;align-items:center}
 .footer-nav{display:flex;flex-direction:row;justify-content:center;flex-wrap:wrap;gap:12px 22px}
 .footer-nav a{font-size:13px;font-weight:680}
 .somos-wrap img{height:111px;width:108px}
 .season-prop{width:78px;height:78px}
 .coop-caption strong{font-size:22px}
 .coop-caption .season-label{font-size:13px}
 .footer-legal{flex-direction:column-reverse;text-align:center;gap:12px}
 .footer-legal span{font-size:11px}
}
@media(max-width:360px){
 .somos-wrap img{width:101px}
 .season-prop{width:64px;height:64px}
 .coop-caption{margin-right:2px}
 .coop-caption strong{font-size:19px}
}

/* Apresentação, catálogo de serviços e mídia nos baús */
.page-section:not(#inicio):not(#cliente-integrado){background:linear-gradient(#e4f3ff,white 320px)}
.inner{padding-top:clamp(38px,4vw,65px);padding-bottom:clamp(42px,4vw,65px)}
.inner .eyebrow{margin-bottom:15px}
.inner h1{margin-bottom:20px}
.story,.split,.intro{display:grid;gap:clamp(36px,6vw,98px);grid-template-columns:minmax(0,1fr) minmax(0,1.1fr)}
.story{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:center}
.story h1{max-width:580px}
.story p{line-height:1.73}
.story .text-link{margin-top:20px}
.story:not(:has(figure)){grid-template-columns:1fr;max-width:860px}
.institutional-photo{position:relative;overflow:hidden;min-height:290px;border-radius:var(--radius);align-self:stretch}
.institutional-photo img{width:100%;height:100%;object-fit:cover;position:absolute;inset:0}
.story .institutional-photo img{object-position:74% center}
.milestones{display:flex;align-items:center;justify-content:space-evenly;margin-block:42px;padding:29px 16px;background:var(--mist);border-radius:var(--radius)}
.milestones>div:not(:last-child){border-right:1px solid #cfdff2}
.milestones>div{width:30%;text-align:center}
.milestones strong{font-size:33px;line-height:1.2;letter-spacing:-.04em;color:var(--blue);font-weight:780}
.milestones span{display:block;margin-top:3px;font-size:14px}
.milestones>div:last-child{display:flex;align-items:center;gap:15px;justify-content:center}
.milestones>div:last-child strong{color:var(--ink);font-size:22px}
.milestones img{width:59px}
.intro{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);align-items:end;margin-bottom:36px}
.intro h1{margin:0}
.intro p{max-width:480px;font-size:17px}
.columns,.services,.ad-photos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(30px,4vw,64px)}
.inner h2{font-size:clamp(19px,1.45vw,23px);line-height:1.28;letter-spacing:-.03em}
.inner article>.icon{width:32px;height:32px;margin-bottom:14px;stroke-width:1.65;color:var(--blue)}
.inner article h2{margin-bottom:10px}
.inner article p,.inner article li,.callout p{font-size:15px;line-height:1.65}
.inner article p:first-letter{text-transform:uppercase}
.inner ul{padding-left:20px}
.inner li{margin-block:5px}
.inner li::marker{color:var(--blue)}
.services{column-gap:clamp(30px,3vw,50px);row-gap:28px}
#servicos .institutional-photo{margin-bottom:30px;min-height:clamp(215px,22vw,340px)}
.services article{border-top:1px solid var(--line);padding-top:24px;display:flex;flex-direction:column;align-items:flex-start}
.services details{margin-top:auto;padding-top:12px}
.services summary{font-size:14px;color:var(--blue);font-weight:700;justify-content:start}
.services summary .icon{width:17px;height:17px}
.services ul{margin-top:10px}
summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:740}
summary::-webkit-details-marker{display:none}
summary:hover{color:var(--blue)}
details[open] summary .icon{transform:rotate(180deg)}
.callout{display:flex;align-items:center;justify-content:space-between;padding:28px 32px;gap:26px;border-radius:var(--radius);background:linear-gradient(120deg,#0657d3,#0876ea);color:white;margin-top:38px}
.callout h2{color:white}.callout .primary{background:white;color:#0751bd}.callout .secondary{border-color:white;color:white;background:#0458c6}
.callout .btn,.callout .actions{flex:none}
.callout p,.commercial p{margin-top:6px}
.ad-photos{gap:24px;margin-bottom:37px}
.ad-photos figure{display:flex;align-items:center;gap:10px;flex-direction:column}
.ad-photos img,.ad-photos .icon{object-fit:contain;width:100%;height:clamp(160px,16vw,245px);padding:10px}
.ad-photos .icon{color:var(--muted);width:80px}
.ad-photos figcaption{font-weight:670;font-size:14px;color:var(--ink)}
#anuncie .columns{grid-template-columns:.82fr .96fr 1.22fr;padding-top:30px;border-top:1px solid var(--line)}

/* Candidatura e contato */
.split{align-items:start}
.split h1{font-size:clamp(36px,3.15vw,49px)}
.work-info .requirements{padding:0;margin-top:18px;list-style:none}
.requirements li{display:flex;align-items:flex-start;gap:12px;margin-top:9px;font-size:15px}
.requirements .icon{color:var(--blue);margin-top:2px;width:19px;height:19px}
.box-info{display:flex;align-items:center;gap:22px;margin-block:25px;padding-block:22px;border-block:1px solid var(--line)}
.box-info img{width:32%;height:145px;object-fit:contain}
.box-info p{font-size:14px;margin-top:6px}
.docs ul{font-size:14px;margin-top:14px;columns:2;column-gap:25px}
.docs li{break-inside:avoid;margin:0 0 8px}
form{display:grid;min-width:0;gap:16px;padding:clamp(24px,2.55vw,39px);border:1px solid var(--line);border-radius:20px;background:white;box-shadow:0 12px 48px #0b345411}
form h2{margin-bottom:5px}
form label,legend{font-size:14px;color:var(--ink);font-weight:670;display:block;min-width:0;padding:0}
input:not([type=radio],[type=checkbox]),select,textarea{background:white;color:var(--ink);min-width:0;display:block;width:100%;margin-top:6px;padding:10px 12px;border-radius:9px;border:1px solid #c7d4e3;min-height:46px;font-size:15px;font-weight:500;line-height:1.4}
input[type=date]{-webkit-appearance:none}
input[type=file]{overflow:hidden;text-overflow:ellipsis}
input::file-selector-button{font:inherit;background:var(--ice);border:none;font-size:13px;color:var(--deep);border-radius:5px;padding:6px 10px;margin-right:12px;cursor:pointer;font-weight:660}
input::placeholder,textarea::placeholder{color:#64768c;opacity:1}
form :is(input,select,textarea):focus-visible{outline:2px solid var(--blue);outline-offset:1px}
input[type=checkbox],input[type=radio]{width:18px;height:18px;flex:none;accent-color:var(--blue);margin:0}
textarea{min-height:110px;resize:vertical}
.candidate-identity,.contact-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.contact-full{grid-column:1/-1}
label.check-line,.topic-options label{display:flex;gap:9px;align-items:center;cursor:pointer;font-weight:560}
.form-note{line-height:1.6}
.contact-list{margin-top:22px;margin-bottom:28px}
.contact-list a{display:flex;align-items:center;font-size:15px;gap:18px;padding-block:14px;line-height:1.52;overflow-wrap:anywhere}
.contact-list a+a{border-top:1px solid var(--line)}
.contact-list .icon{color:var(--blue);width:24px;height:24px}
.contact-list .icon:last-child{margin-left:auto;width:18px;height:18px}
.contact-list strong{display:block;font-size:16px}
.commercial{padding:24px 26px;border-radius:16px;background:var(--mist)}
.commercial p{font-size:15px;margin:7px 0 18px}
.commercial .btn{font-size:14px;min-height:46px}
.topic-options{display:flex;flex-wrap:wrap;gap:9px;margin-top:10px}
.topic-options label{border:1px solid var(--line);padding:8px 11px;border-radius:8px;font-size:13px;gap:7px}
.topic-options label:has(:checked){border-color:var(--blue);background:var(--mist);color:var(--blue)}
.topic-options input{width:15px;height:15px}
#site-contact-feedback{font-size:14px;font-weight:650}
#site-contact-feedback:empty{display:none}
.support{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-block:34px}
.support button{display:flex;align-items:center;justify-content:flex-start;gap:13px;color:var(--ink);font-weight:680;text-align:left;padding:18px 0;border-block:1px solid var(--line);font-size:14px;line-height:1.4}
.support button:hover{color:var(--blue)}
.support button .icon{color:var(--blue);width:23px;height:23px}
.support button .icon:last-child{margin-left:auto;width:17px}
.location{display:flex;gap:22px}
.location>*{flex:1;min-width:0;width:100%;min-height:280px;border-radius:var(--radius);background:var(--mist)}

/* Janelas e consultas */
body:has(dialog[open]){overflow:hidden}
dialog{padding:0 28px 28px;max-height:84dvh;border:0;width:min(560px,92vw);background:white;color:var(--body);border-radius:20px;box-shadow:0 30px 110px #071b4044;overscroll-behavior:contain;overflow-wrap:anywhere}
dialog::backdrop{background:#06163385;backdrop-filter:blur(4px)}
.dialog-head,.cx-contact-dialog-head{background:white;position:sticky;top:0;z-index:2;justify-content:space-between;padding-block:21px 16px;margin-bottom:16px;border-bottom:1px solid var(--line)}
.dialog-head h2,.cx-contact-dialog-head h2{font-size:23px}
dialog p{margin-block:14px;white-space:pre-line}
dialog .full{display:flex;width:100%;margin-top:22px}
dialog details{border-bottom:1px solid var(--line);padding-block:13px}
dialog summary:after{content:"+";color:var(--blue);font-size:22px}
dialog[open] details[open] summary:after{content:"−"}
#allPartners{width:min(900px,94vw)}
#historiaCompleta{width:min(710px,94vw)}
#historiaCompleta p:first-of-type,.review-stars{font-weight:700;color:var(--ink)}
#cx-contact-region{width:min(720px,94vw)}
#cx-region-map{isolation:isolate;background:var(--mist);height:clamp(185px,33vh,360px);border-radius:14px;overflow:hidden}
#cx-region-status,.cx-region-legend{font-size:14px}
.cx-region-legend span{display:inline-block;width:12px;height:12px;background:#d5eaff;border:2px solid var(--blue);border-radius:50%}
#modalSolicitacao{width:min(1200px,98vw);height:94dvh}
#modalSolicitacao iframe{height:calc(100% - 95px);width:100%}

/* O sistema do cliente permanece hospedado no endereço próprio. */
.customer-embedded,.standalone-client{height:100vh;height:100dvh;min-height:0;overflow:hidden}
.customer-embedded .site-footer,.customer-embedded .site-flashes{display:none}
.customer-embedded main,.customer-page,.standalone-client iframe{display:flex;flex:1 1 auto;min-height:0;min-width:0;flex-direction:column}
.client-tools,.customer-embedded .customer-access{display:none}
.customer-embedded .client-tools{display:flex;gap:18px}
.customer-embedded .nav{height:66px}
.customer-embedded .brand img{width:127px}
.customer-embedded #mainNavigation a[aria-current]:after{display:none}
@media(max-width:1250px){
 .client-tools a span{display:none}
 .client-tools a{width:34px;height:36px;border:1px solid var(--line);border-radius:8px}
 .customer-embedded .client-tools{gap:11px;margin-left:auto}
}
.client-tools .text-link{min-height:25px;font-size:13px}
.customer-page iframe,.standalone-client iframe{background:var(--mist);width:100%;min-height:0;flex:1}
.client-header .nav{height:66px}
.client-header strong{margin-right:auto}
.client-header .brand img{width:120px}
.policy-card{max-width:850px;padding-block:48px}
.policy-card h1{font-size:clamp(29px,3vw,43px);margin-bottom:25px}
.policy-card h2{margin-block:32px 14px;font-size:23px}
.policy-card .btn{margin-top:36px}

/* Larguras intermediárias e telas ampliadas */
/* A largura acompanha o monitor na capa e na navegação. Nas páginas de
   texto e nos formulários, as linhas continuam com o limite de leitura. */
@media(min-width:1201px){
 .mast:not(.client-header),#inicio,.site-footer{--width:100%;--gap:4.5vw}
 .nav{gap:clamp(18px,1.7vw,36px)}
 #mainNavigation{gap:clamp(21px,2.3vw,62px)}
 #mainNavigation a{font-size:clamp(14px,1.03vw,17px)}
 .hero .eyebrow{font-size:clamp(12px,.83vw,15px)}
 .hero .btn{font-size:clamp(15px,.93vw,17px);min-height:clamp(49px,3.08vw,57px);padding-inline:clamp(20px,1.56vw,32px)}
 .hero h1{font-size:clamp(55px,4.42vw,94px)}
 .hero p{font-size:clamp(16px,1.28vw,23px)}
 .trust-row strong{font-size:clamp(17px,1.3vw,22px)}
 .trust-row span:not(.region-text){font-size:clamp(14px,1vw,17px);text-wrap:balance;max-width:36ch}
 .trust-row>:not(:first-child){padding-left:4vw}
 .trust-row>:not(:last-child){padding-right:2.6vw}
 .review-layout{grid-template-columns:clamp(234px,18vw,312px) minmax(0,1fr) 40px}
 .review-heading h2{font-size:clamp(18px,1.32vw,23px)}
}
@media(min-width:1500px){
 :root{--header:88px}
 .mast .brand img{width:clamp(164px,10vw,190px)}
 .customer-access{font-size:16px;min-height:48px;padding-inline:24px}
 .hero .actions{gap:18px;margin-top:34px}
 .hero h1{margin-block:22px 24px}
 .trust-row img{width:62px;height:62px}
 .trust-row>:is(a,button)>.icon{width:45px;height:45px}
 .review-track{--space:18px}
 .partner-track{--count:10}
 .home-partners .home-partner img{height:clamp(82px,5.4vw,106px)}
 .home-partners h2{font-size:clamp(25px,1.64vw,32px)}
 .site-footer a,.footer-company p,.coop-caption .season-label{font-size:16px}
 .footer-company .footer-name,.coop-caption strong{font-size:27px}
 .footer-legal span,.footer-legal a{font-size:14px}
 .somos-wrap img{height:148px;width:144px}
 .season-prop{height:108px;width:104px}
}
@media(min-width:1660px){
 .review-track{--count:4}
 .partner-track{--count:11}
 .review-heading .text-link,.review .more,.heading-row .text-link{font-size:15px}
 .review header strong,.review p{font-size:15px}
 .review header small{font-size:13px}
 .review{padding:19px 20px}
 .review .stars{font-size:18px}
 .score-line b{font-size:56px}
}
@media(min-width:2190px){
 .review-track{--count:5}
 .partner-track{--count:13}
}

@media(max-width:1200px){
 :root{--gap:4vw;--header:76px}
 .hero{min-height:36vw}
 .hero h1{font-size:4.7vw}
 .hero p{max-width:26em}
 .btn{padding-inline:17px;font-size:14px}
 .hero-copy{width:45%;padding-block:3.2vw}
 .trust-row{padding-block:25px}
 .trust-row>:is(a,button){gap:14px}
 .trust-row>:not(:first-child){padding-left:22px}
 .review-track{--space:12px}
 .review-layout{gap:14px}
 .review{padding:15px}
 .split,.story{gap:34px}
 .services,.columns{gap:30px}
 .partner-track{--count:8}
}
@media(max-width:1050px){
 :root{--header:70px}
 .nav{gap:16px}
 .menu-btn{display:flex;border:0;border-radius:9px;color:var(--ink);width:40px;height:42px}
 .menu-btn .icon{height:26px;width:26px}
 .menu-btn[aria-expanded=false] .icon:last-child,.menu-btn[aria-expanded=true] .icon:first-child{display:none}
 .customer-access{margin-left:auto}
 #mainNavigation{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;height:auto;max-height:calc(100dvh - var(--header));overflow:auto;background:white;padding:8px var(--gap) 18px;gap:0;box-shadow:0 15px 28px #1129471c;border-top:1px solid var(--line)}
 .menu-open #mainNavigation{display:flex}
 #mainNavigation a{font-size:16px;min-height:49px;border-bottom:1px solid #ecf0f6}
 #mainNavigation a[aria-current]:after{inset:auto 4px auto auto;width:7px;height:7px;border-radius:50%}
 .hero{min-height:37.5vw}
 .hero-scene{width:80%;clip-path:ellipse(121% 236% at 155% 122%)}
 .hero-bg{object-position:76% center;clip-path:ellipse(121% 236% at 155.72% 122%)}
 .hero p{max-width:min(90%,25em)}
 .hero-copy{width:50%;padding-block:3vw}
 .hero .actions{gap:10px;margin-top:21px}
 .hero .btn{font-size:14px;min-height:48px;padding-inline:15px;gap:10px}
 .trust-row span:not(.region-text){font-size:13px}
 .trust-row{align-items:stretch}
 .trust-row>:is(a,button){align-items:flex-start}
 .trust-row>:is(a,button)>.icon{width:31px;height:31px}
 .trust-row img{width:42px;height:42px}
 .review-track{--count:2;--space:16px}
 .review{padding:18px}
 .partner-track{--count:7}
 .services,.columns{gap:25px}
 .intro{gap:30px}
 .callout{flex-wrap:wrap;gap:18px}
 .milestones>div:last-child{width:36%;gap:10px}
 .milestones>div:last-child strong{font-size:19px}
 .milestones img{width:46px}
 .milestones span{font-size:13px}
 .support{gap:18px}
 .support button{font-size:13px;gap:8px}
 .support button .icon{width:20px}
}
@media(max-width:900px){
 .hero h1{font-size:4.9vw;margin-block:12px 15px}
 .hero .btn{padding-inline:12px;gap:8px;font-size:13px}
 .hero p{font-size:15px;line-height:1.5}
 .trust-row>:is(a,button){flex-direction:column;gap:10px}
 .trust-row img,.trust-row>:is(a,button)>.icon{height:37px;width:37px}
 .trust-row strong{font-size:15px}
 .review-layout{grid-template-columns:1fr auto;gap:20px}
 .review-heading{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
 .review-heading .text-link{margin-top:0}
 .review-layout .arrows{grid-row:1;grid-column:2;flex-direction:row}
 .score-line{gap:10px;margin:0}
 .score-line b{font-size:34px}
 .score-line small{margin-top:3px;font-size:12px;line-height:1.3}
 .score-line .stars{font-size:17px}
 .review-track{grid-column:1/-1}
 .review{min-height:157px}
 .partner-track{--count:6;--space:18px}
 .split{grid-template-columns:1fr;max-width:660px}
 .services{grid-template-columns:repeat(2,minmax(0,1fr))}
 .columns,#anuncie .columns{grid-template-columns:1fr;gap:24px}
 .columns article{position:relative;padding-left:51px}
 .columns article>.icon{position:absolute;left:0;top:0}
 .columns article p+p{margin-top:4px}
 .intro,.story{grid-template-columns:1fr;gap:15px}
 .intro p{max-width:620px}
 .story .institutional-photo{aspect-ratio:2.25;min-height:0;margin-top:12px}
 .support{grid-template-columns:1fr 1fr;gap:0 30px}
 .support button{font-size:14px;gap:12px;border-top:0}
 .support button:nth-child(-n+2){border-top:1px solid var(--line)}
}
@media(min-width:741px) and (max-width:824px){
 .hero .wa-intro{display:none}
 .hero .btn{min-height:43px;padding:11px 12px}
}
@media(min-width:1051px) and (max-width:1130px){
 .review-track{--count:2}
}
@media(max-width:740px){
 :root{--gap:clamp(18px,5.6vw,36px);--header:66px;--radius:14px}
 .nav{gap:10px}
 .brand img{width:125px}
 .customer-access{padding:10px 13px;font-size:13px;min-height:41px;gap:7px}
 .customer-access .icon{width:17px;height:17px}
 .menu-btn{margin-right:-7px;width:38px}
 .hero{display:flex;flex-direction:column;min-height:0;background:var(--ocean)}
 .hero-copy{width:100%;padding:32px 0 14px;max-width:520px}
 .hero h1{font-size:clamp(32px,9.8vw,54px);line-height:1.12;margin:15px 0 14px;letter-spacing:-.048em}
 .hero h1.custom-title{font-size:clamp(28px,7vw,42px)}
 .hero .eyebrow,.eyebrow{font-size:11px;gap:9px}
 .eyebrow:before{width:25px}
 .hero p{font-size:16px;line-height:1.57;max-width:27em}
 .hero .actions{margin-top:23px}
 .hero .btn{padding:12px 13px;min-height:48px;gap:9px;font-size:14px}
 .hero-scene{order:2;position:relative;width:100%;height:clamp(210px,59vw,320px);margin-top:0;overflow:hidden;clip-path:ellipse(146% 100% at 66% 100%)}
 .hero-bg{object-position:81% 55%;clip-path:ellipse(146% 100% at 66% 101.6%)}
 .hero.no-photo{padding-bottom:32px}
 .trust-row{display:flex;flex-direction:column;gap:0;padding-block:9px}
 .trust-row>:is(a,button){flex-direction:row;padding:17px 0;align-items:center;gap:17px}
 .trust-row>:not(:first-child){border-left:0;border-top:1px solid var(--line);padding-left:0}
 .trust-row>:not(:last-child){padding-right:0}
 .trust-row strong{font-size:16px}
 .trust-row img,.trust-row>:is(a,button)>.icon{width:43px;height:43px}
 .trust-row>:is(a,button)>.icon{padding:4px}
 .trust-row span:not(.region-text){margin-top:3px}
 .home-reviews{padding-block:26px}
 .review-layout{gap:18px}
 .review-heading{gap:9px 15px;display:grid;grid-template-columns:max-content auto}
 .review-heading h2{grid-column:1/-1}
 .review-heading .text-link{font-size:12px}
 .score-line{gap:8px}
 .score-line b{font-size:31px}
 .score-line .stars{font-size:15px}
 .review-track{--count:1;--space:14px}
 .review{position:relative;min-height:134px;padding:15px 16px}
 .review header{align-items:start;min-height:39px}
 .review header .avatar{height:36px;width:36px}
 .review header small{position:absolute;right:16px;top:36px;font-size:11px}
 .review .stars{margin:-18px 0 11px 46px;font-size:15px}
 .review .more{margin-top:1px}
 .arrows{gap:6px}
 .arrows button{height:37px;width:37px}
 .arrows .icon{width:19px;height:19px}
 .home-partners{padding-block:26px}
 .heading-row{gap:10px;display:grid;grid-template-columns:1fr auto}
 .heading-row h2{font-size:19px}
 .heading-row .text-link{justify-self:start;font-size:13px;grid-column:1}
 .heading-row .arrows{grid-row:1/3;grid-column:2}
 .partner-track{--count:4;--space:14px;margin-top:17px}
 .home-partner img{height:72px}
 .social{grid-row:2;grid-column:1}
 .client-header .nav{gap:12px}
 .client-header .text-link{font-size:12px;white-space:nowrap}
 .client-header strong{display:none}
 .customer-embedded .client-tools{gap:8px}.customer-embedded .brand img{width:104px}
 .client-tools .text-link{font-size:12px}
 .client-header .brand img{width:95px}
 .client-header .nav{height:57px}
 .inner,.policy-card{padding-block:34px}
 .inner .eyebrow{margin-bottom:12px}
 .inner h1,.split h1{font-size:clamp(32px,7vw,42px)}
 .inner h1{margin-bottom:14px}
 .intro{gap:0;margin-bottom:24px}
 .intro p,.story p,.policy-card p{font-size:15px}
 .story .institutional-photo{aspect-ratio:1.64}
 .milestones{margin-block:25px;flex-wrap:wrap;gap:16px 0;padding:18px}
 .milestones>div{width:50%}
 .milestones>div:nth-child(2){border:0}
 .milestones span{font-size:12px}
 .milestones>div:last-child{width:100%;text-align:left;border-top:1px solid var(--line);padding-top:14px}
 .milestones strong{font-size:28px}
 .milestones>div:last-child strong{font-size:17px}
 .columns article{padding-left:40px}
 .columns article>.icon{width:26px;height:26px}
 .services{grid-template-columns:1fr;gap:20px}
 .services article{padding:19px 0 0 42px;position:relative}
 .services article>.icon{position:absolute;left:0;top:18px;height:27px;width:27px}
 .services article h2{margin-bottom:7px}
 .inner article p,.inner article li{font-size:14px}
 .callout{padding:22px;margin-top:26px}
 .callout .actions,.callout .btn{width:100%}
 .ad-photos{gap:10px;margin-bottom:20px}
 .ad-photos img,.ad-photos .icon{height:clamp(95px,23vw,152px);padding:0}
 .ad-photos figcaption{font-size:12px;text-align:center}
 .split{gap:28px}
 .docs ul{columns:1;font-size:14px}
 .box-info{gap:14px}
 .box-info img{height:105px}
 .commercial{padding:19px}
 .commercial .btn{font-size:13px}
 .contact-list a{font-size:14px;gap:14px}
 input:not([type=radio],[type=checkbox]),select,textarea{font-size:16px}
 .candidate-identity,.contact-fields{grid-template-columns:1fr}
 form{padding:22px 18px;border-radius:var(--radius);box-shadow:0 7px 24px #17334f0b}
 .support{margin-block:24px;gap:0 18px}
 .support button{font-size:13px;gap:7px}
 .support button .icon:last-child{display:none}
 .location{flex-direction:column}
 .location>*{min-height:220px}
 dialog{padding:0 19px 21px;max-height:88dvh;font-size:15px;border-radius:16px}
 .dialog-head h2,.cx-contact-dialog-head h2{font-size:20px}
 .partner-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:470px){
 .hero .btn{flex:1;min-width:0;padding-inline:6px;gap:6px;white-space:nowrap;font-size:clamp(12px,3.25vw,14px)}
 .hero .btn .icon{width:18px;height:18px}
 .partner-track{--count:3}
 .brand img{width:clamp(106px,29vw,128px)}
 .client-header .brand{display:none}
 .review-layout{gap:16px 6px}
 .review-heading{column-gap:10px}
}
@media(max-width:385px){
 :root{--gap:16px;--header:62px}
 .hero .actions{gap:7px}
 .hero .btn{gap:4px}
 .hero p{font-size:15px}
 .hero-copy{padding-top:29px}
 .hero .secondary .wa-intro{display:none}
 .nav{gap:7px}
 .customer-access{font-size:12px;padding-inline:9px}
 .review-heading{display:flex;gap:10px 12px}
 .review-heading h2{font-size:15px}
 .review-layout .arrows{align-self:start}
 .arrows{gap:4px}
 .arrows button{width:34px;height:34px}
 .support{grid-template-columns:1fr}
 .support button:nth-child(2){border-top:0}
 .support button .icon:last-child{display:block}
}
@media(max-width:340px){
 .hero h1{font-size:9.6vw}
 .customer-access .icon,.customer-embedded .client-tools button .icon{display:none}
 .customer-embedded .brand img{width:88px}
 .partner-grid{gap:18px 12px}
}
@media(prefers-reduced-motion:reduce){
 *,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}
}

/* Calendário da cooperativa */
.photo-action{position:absolute;inset:0;z-index:1;width:100%;height:100%;pointer-events:none}
.holiday{position:absolute;inset:0;z-index:1;overflow:hidden;pointer-events:none}
.ornaments{position:absolute;width:clamp(75px,7.2vw,111px);top:0;right:2.9%;filter:drop-shadow(0 2px 4px #76491435)}
.flake{position:absolute;top:0;border-radius:50%;background:white;box-shadow:0 0 5px #fff9}
.flake:nth-child(4n){filter:blur(1.1px)}
.still .flake{visibility:hidden}
.snow-toggle{position:absolute;right:21px;bottom:18px;padding:8px 13px;min-height:37px;display:flex;align-items:center;gap:7px;font-size:12px;border-radius:99px;color:white;background:#0b2346ad;border:1px solid #ffffff59;backdrop-filter:blur(6px);font-weight:630}
.snow-toggle .icon{width:17px;height:17px}
.snow-toggle:hover{background:var(--ink)}
@media(max-width:1150px){
 .snow-toggle{padding:10px;right:12px;bottom:12px}
 .snow-toggle span{display:none}
}
@media(max-width:740px){
 .ornaments{top:0;right:2%;width:55px}
 .snow-toggle{right:10px;bottom:10px}
}

'''

SCRIPT = r''''use strict';

const pages = JSON.parse(document.getElementById('coopex-page-meta').textContent);
const menu = document.querySelector('.menu-btn');
const nav = document.getElementById('mainNavigation');
const customer = document.getElementById('cliente-integrado');
const frame = document.getElementById('customer-embed-frame');
const motion = matchMedia('(prefers-reduced-motion: reduce)');
const pathFor = page => page === 'inicio' ? '/' : '/' + page;
const pathPage = () => {
  const slug = location.pathname.replaceAll('/', '') || location.hash.slice(1);
  return Object.hasOwn(pages, slug) ? slug : 'inicio';
};

function setMenu(show) {
  document.body.classList.toggle('menu-open', show);
  menu.setAttribute('aria-expanded', String(show));
  menu.setAttribute('aria-label', show ? 'Fechar menu' : 'Abrir menu');
}
menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') === 'false'));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && document.body.classList.contains('menu-open')) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener('focusin', e => {
  if (!e.target.closest('.mast')) setMenu(false);
});

function mostrarPagina(id, push = true) {
  const embedded = id === customer.id;
  const page = embedded ? pathPage() : id;
  if (!Object.hasOwn(pages, page)) return;
  setMenu(false);
  document.querySelectorAll('main > .page-section').forEach(section => {
    section.hidden = section.id !== id;
    section.classList.toggle('active', !section.hidden);
  });
  nav.querySelectorAll('a').forEach(link => {
    if (link.dataset.page === id) link.setAttribute('aria-current','page');
    else link.removeAttribute('aria-current');
  });
  document.body.classList.toggle('customer-embedded', embedded);
  const cta = document.querySelector('.customer-access');
  if (embedded) {
    if (!frame.hasAttribute('src')) frame.src = frame.dataset.src;
    cta.setAttribute('aria-current','page');
  } else {
    cta.removeAttribute('aria-current');
  }
  if (push) {
    const url = pathFor(page) + location.search + (embedded ? '#cliente-integrado' : '');
    if (location.pathname + location.search + location.hash !== url) history.pushState({ id }, '', url);
    document.querySelector('.site-flashes')?.remove();
  }
  const [title, desc] = pages[page];
  const canonical = 'https://www.coopexentregas.com.br' + pathFor(page);
  document.title = embedded ? 'Área do Cliente | COOPEX Entregas' : title;
  document.querySelector('link[rel="canonical"]').href = canonical;
  document.querySelector('meta[property="og:url"]').content = canonical;
  document.querySelector('meta[property="og:title"]').content = title;
  document.querySelectorAll('meta[name="description"],meta[property="og:description"]').forEach(el => el.content = desc);
  const structured = document.getElementById('page-schema');
  const schema = JSON.parse(structured.textContent);
  structured.textContent = JSON.stringify({...schema, name:title, description:desc, url:canonical, '@id':canonical+'#webpage'});
  if (push) document.getElementById('conteudo').focus({preventScroll:true});
  window.scrollTo(0, 0);
}

function abrirClienteIntegrado() {
  document.querySelectorAll('dialog[open]').forEach(d => d.close());
  if (customer.hidden) mostrarPagina(customer.id);
}
function fecharClienteIntegrado() {
  if (customer.hidden) return;
  if (history.state?.id === customer.id) history.back();
  else {
    history.replaceState(null,'',location.pathname + location.search);
    mostrarPagina(pathPage(), false);
  }
}
document.getElementById('back-to-site').addEventListener('click', fecharClienteIntegrado);
function syncPath() {
  document.querySelectorAll('dialog[open]').forEach(d => d.close());
  if (location.hash === '#conteudo') return;
  const id = location.hash === '#cliente-integrado' ? customer.id : pathPage();
  if (Object.hasOwn(pages, location.hash.slice(1))) history.replaceState(null,'',pathFor(id) + location.search);
  mostrarPagina(id, false);
}
window.addEventListener('popstate', syncPath);
window.addEventListener('hashchange', syncPath);
if (location.hash) syncPath();

function abrirSolicitacao() {
  const iframe = document.getElementById('iframeSolicitacao');
  if (!iframe.hasAttribute('src')) iframe.src = iframe.dataset.src;
  document.getElementById('modalSolicitacao').showModal();
}
function fecharSolicitacao() {
  document.getElementById('modalSolicitacao').close();
}

document.addEventListener('click', e => {
  const control = e.target.closest('button,a');
  if (!e.target.closest('.mast')) setMenu(false);
  if (!control || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
  if (control.hasAttribute('data-customer') || control.matches('.cx-go-customer')) {
    e.preventDefault();
    abrirClienteIntegrado();
  } else if (control.dataset.page) {
    e.preventDefault();
    mostrarPagina(control.dataset.page);
  } else if (control.dataset.open || control.dataset.contactDialog) {
    const dialog = document.getElementById(control.dataset.open || control.dataset.contactDialog);
    dialog.showModal();
    dialog.scrollTop = 0;
  } else if (control.matches('[data-close], .cx-dialog-close')) {
    control.closest('dialog').close();
  }
});
document.querySelectorAll('dialog').forEach(d => d.addEventListener('click', e => {
  if (e.target !== d) return;
  const r = d.getBoundingClientRect();
  if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close();
}));

// Esteira circular sem clonar links. O movimento só consome quadros enquanto a faixa está visível.
function partnerRail(track, controls) {
  const play = document.createElement('button');
  play.type='button';
  play.setAttribute('aria-controls',track.id);
  controls.prepend(play);
  const size = track.children.length;
  let stride=0, visible=false, dragging=false, timer=0, last=0, offset=0, hold=0, paused=motion.matches;
  function refreshLabel(){
    const label=paused?'Movimentar parceiros':'Pausar parceiros';
    play.title=label;
    play.setAttribute('aria-label',label);
    play.innerHTML='<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">'+
      (paused?'<path d="m8 5 11 7-11 7Z" fill="currentColor"/>':'<path d="M8 6v12M16 6v12" stroke-width="3"/>')+'</svg>';
  }
  function update() {
    cancelAnimationFrame(timer);
    last=0;
    offset=track.scrollLeft;
    if (stride && visible && !paused && !document.hidden && !document.querySelector('dialog[open]')) {
      timer=requestAnimationFrame(tick);
    }
  }
  function tick(now){
    const dt=last?Math.min(now-last,55):0;
    last=now;
    if (!dragging && now>=hold && !track.querySelector('a:focus-visible')) {
      offset+=dt*(innerWidth < 740 ? .033 : .046);
      while (offset>=stride && stride>0) {
        track.append(track.firstElementChild);
        offset-=stride;
      }
      track.scrollLeft=offset;
    } else offset=track.scrollLeft;
    timer=requestAnimationFrame(tick);
  }
  function measure(){
    const first=track.firstElementChild;
    stride=first && size>1 && track.scrollWidth>track.clientWidth+2 ?
      first.getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap) : 0;
    controls.hidden=!stride;
    update();
  }
  function rest(){ hold=performance.now()+2300; }
  function step(dir){
    if (!stride) return;
    rest();
    let left=track.scrollLeft, max=track.scrollWidth-track.clientWidth;
    if (left<stride-1 && dir<0) {
      track.prepend(track.lastElementChild);
      left+=stride;
    } else if (max-left<stride-1 && dir>0) {
      track.append(track.firstElementChild);
      left-=stride;
    }
    track.scrollLeft=left;
    track.scrollTo({left:left+dir*stride,behavior:motion.matches?'instant':'smooth'});
  }
  controls.querySelectorAll('[data-step]').forEach(b=>b.addEventListener('click',()=>step(Number(b.dataset.step))));
  play.addEventListener('click',()=>{paused=!paused;hold=0;refreshLabel();update();});
  motion.addEventListener('change',e=>{paused=e.matches;refreshLabel();update();});
  track.addEventListener('keydown',e=>{
    if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
      e.preventDefault();
      step(e.key==='ArrowLeft'?-1:1);
    }
  });
  track.addEventListener('pointerdown',()=>{dragging=true;rest();});
  const release=()=>{if(dragging){dragging=false;rest();}};
  ['pointerup','pointercancel','blur'].forEach(key=>window.addEventListener(key,release));
  track.addEventListener('touchmove',rest,{passive:true});
  track.addEventListener('wheel',rest,{passive:true});
  document.addEventListener('visibilitychange',update);
  document.querySelectorAll('dialog').forEach(d=>new MutationObserver(update).observe(d,{attributes:true,attributeFilter:['open']}));
  new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;update();}).observe(track);
  new ResizeObserver(measure).observe(track);
  refreshLabel();
  measure();
}

document.querySelectorAll('.track').forEach(track => {
  const controls = document.querySelector('[aria-controls="'+track.id+'"]').parentElement;
  if (track.id === 'partners') return partnerRail(track,controls);
  const step = dir => {
    const delta = (track.children[1]?.offsetLeft || 0) - track.firstElementChild.offsetLeft;
    const max = track.scrollWidth - track.clientWidth;
    if (max < 2 || !delta) return;
    const end = dir > 0 && track.scrollLeft >= max-2;
    const start = dir < 0 && track.scrollLeft <= 2;
    track.scrollTo({left: end ? 0 : start ? max : track.scrollLeft + dir * delta,
                    behavior: motion.matches || end || start ? 'instant' : 'smooth'});
  };
  controls.querySelectorAll('button').forEach(btn => btn.addEventListener('click', () => step(Number(btn.dataset.step))));
  track.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      e.preventDefault();
      step(e.key === 'ArrowLeft' ? -1 : 1);
    }
  });
  const measure = () => {
    if (track.clientWidth) controls.hidden = track.scrollWidth <= track.clientWidth + 2;
    track.querySelectorAll('.review').forEach(card => {
      const p = card.querySelector('p');
      if (p.clientHeight) card.querySelector('.more').hidden = p.scrollHeight <= p.clientHeight + 1;
    });
  };
  new ResizeObserver(measure).observe(track);
  document.fonts.ready.then(measure);

});
document.querySelectorAll('.review .more').forEach(b => b.addEventListener('click', () => {
  const card = b.closest('.review'), d = document.getElementById('cxg-review-dialog');
  d.querySelector('h2').textContent = card.querySelector('strong').textContent;
  d.querySelector('.review-stars').textContent = card.querySelector('.stars').getAttribute('aria-label');
  d.querySelector('p').textContent = card.querySelector('p').textContent;
  d.querySelector('small').textContent = card.querySelector('small').textContent;
  d.showModal();
}));

const resume = document.querySelector('.work-form input[type=file]');
resume.addEventListener('change', () => {
  resume.setCustomValidity(resume.files[0]?.size > 4*1024*1024 ? 'Escolha um arquivo de até 4 MB.' : '');
  resume.reportValidity();
});
document.querySelector('.work-form [name=cpf]').addEventListener('input', e => {
  const digits = e.target.value.replace(/\D/g,'').slice(0,11);
  e.target.value = digits.replace(/(\d{3})(\d)/,'$1.$2').replace(/(\d{3})(\d)/,'$1.$2').replace(/(\d{3})(\d)/,'$1-$2');
});
document.getElementById('site-contact-form').addEventListener('submit', async function(e) {
  e.preventDefault();
  const btn = this.querySelector('[type=submit]'), out = document.getElementById('site-contact-feedback');
  btn.disabled = true;
  out.textContent = 'Enviando…';
  try {
    const r = await fetch(this.action, {method:'POST', body:new FormData(this)});
    const j = await r.json();
    out.textContent = j.mensagem || 'Não foi possível enviar.';
    if (r.ok && j.ok) this.reset();
  } catch {
    out.textContent = 'Não foi possível enviar. Fale conosco pelo WhatsApp.';
  } finally {
    btn.disabled = false;
  }
});

// Mapa do RN, carregado sob demanda.

(function(){
 const cities=[['Rio Grande do Norte','24']];
 let map=null,busy=false,complete=false;
 const layers=new Map();
 const out=document.getElementById('cx-region-status');
 function leaflet(){
  if(window.L)return Promise.resolve();
  return new Promise((resolve,reject)=>{
   if(!document.getElementById('cx-region-leaflet-css')){const css=document.createElement('link');css.id='cx-region-leaflet-css';css.rel='stylesheet';css.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';document.head.append(css);}
   const script=document.createElement('script');script.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';script.onload=resolve;script.onerror=()=>{script.remove();reject(Error('Mapa indisponível'))};document.head.append(script);
  });
 }
 async function carregar(){
  if(busy)return; if(complete){map.invalidateSize();return;}busy=true;
  try{
   await leaflet();
   if(!map){map=L.map('cx-region-map',{scrollWheelZoom:false}).setView([-5.85,-36.6],8);L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}).addTo(map);}
   map.invalidateSize();
   await Promise.allSettled(cities.filter(c=>!layers.has(c[1])).map(async ([name,id])=>{
    const response=await fetch('https://servicodados.ibge.gov.br/api/v3/malhas/estados/'+id+'?formato=application%2Fvnd.geo%2Bjson&qualidade=minima');
    if(!response.ok)throw Error('Limite indisponível');
    const geo=await response.json();
    const layer=L.geoJSON(geo,{style:{color:'#075ac5',weight:2,fillColor:'#2585ed',fillOpacity:.29},onEachFeature:(f,l)=>l.bindTooltip(name,{sticky:true})}).addTo(map);
    if(!layer.getBounds().isValid()){map.removeLayer(layer);throw Error('Geometria inválida');}
    layers.set(id,layer);
    L.circleMarker([-5.7945,-35.211],{radius:6,color:'#fff',weight:2,fillColor:'#073dba',fillOpacity:1}).addTo(map).bindTooltip('Natal · ponto de referência',{permanent:true,direction:'right'});
   }));
   if(layers.size){const bounds=L.featureGroup([...layers.values()]).getBounds();map.fitBounds(bounds,{padding:[16,16]});}
   complete=layers.size===cities.length;
   out.textContent=complete?'Cobertura em todo o Rio Grande do Norte. Até 200 km de Natal: operação habitual. Distâncias maiores: consulte condições.':'Limite estadual indisponível. Reabra o mapa para tentar novamente.';
  }catch(e){out.textContent='Não foi possível carregar os limites agora. Reabra o mapa para tentar novamente.';}
  finally{busy=false;}
 }
 document.querySelectorAll('[data-contact-dialog="cx-contact-region"]').forEach(b => b.addEventListener('click', () => requestAnimationFrame(carregar)));
})();

// Cenário sazonal do SomosCoop.

(()=>{const header=document.querySelector('.site-footer'),wrap=header?.querySelector('a.somos-wrap');if(!wrap||!header)return;
const month=Number(new Intl.DateTimeFormat('en-US',{month:'numeric',timeZone:'America/Fortaleza'}).format(new Date()));
const svg=(body,view='0 0 100 100')=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+view+'" width="100%" height="100%" aria-hidden="true"><defs><linearGradient id="sg" x2=".7" y2="1"><stop stop-color="#ffe291"/><stop offset="1" stop-color="#bd7815"/></linearGradient><linearGradient id="sr" x2="1" y2="1"><stop stop-color="#ff7562"/><stop offset=".55" stop-color="#da223b"/><stop offset="1" stop-color="#841329"/></linearGradient><linearGradient id="st" x2="1" y2="1"><stop stop-color="#4d9d56"/><stop offset="1" stop-color="#104b31"/></linearGradient><radialGradient id="orn" cx="28%" cy="20%" r="80%"><stop stop-color="#fff4d2"/><stop offset=".23" stop-color="#ed7469"/><stop offset=".62" stop-color="#b71b2d"/><stop offset="1" stop-color="#590a18"/></radialGradient><radialGradient id="gold" cx="28%" cy="20%" r="85%"><stop stop-color="#fffce2"/><stop offset=".32" stop-color="#ffe18a"/><stop offset=".7" stop-color="#c68a22"/><stop offset="1" stop-color="#805018"/></radialGradient><radialGradient id="flame" cx="50%" cy="85%" r="85%"><stop stop-color="#fffbd1"/><stop offset=".3" stop-color="#ffd04b"/><stop offset=".65" stop-color="#f77818"/><stop offset="1" stop-color="#9d2a0b"/></radialGradient><linearGradient id="pine" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#719252"/><stop offset=".35" stop-color="#365b2d"/><stop offset=".7" stop-color="#173d2a"/><stop offset="1" stop-color="#09251c"/></linearGradient><linearGradient id="wood"><stop stop-color="#43291b"/><stop offset=".35" stop-color="#b07842"/><stop offset=".65" stop-color="#754526"/><stop offset="1" stop-color="#3b2318"/></linearGradient><filter id="soft"><feDropShadow dx="0" dy="1.5" stdDeviation="1.4" flood-color="#172b3a" flood-opacity=".28"/></filter><filter id="glow"><feGaussianBlur stdDeviation="1.5"/></filter></defs>'+body+'</svg>';
const star=(x,y,r=8)=>'<path transform="translate('+x+' '+y+') scale('+r/10+')" d="M0 -10L3 -3 10 -3 5 2 6 9 0 5 -6 9 -5 2 -10 -3 -3 -3Z" fill="url(#gold)" stroke="#d89c28" stroke-width=".6"/>';
const gift=(x,y,c)=>'<g transform="translate('+x+' '+y+')"><rect width="24" height="22" rx="3" fill="'+c+'"/><rect x="-2" y="-2" width="28" height="6" rx="2" fill="'+c+'"/><path d="M10 0h5v22h-5z" fill="url(#gold)"/><path d="M12 0Q-1 -15 3 -5Q5 -1 12 0Q25 -15 23 -5Q20 -1 12 0" fill="url(#gold)"/></g>';
const flower=(x,y,c)=>'<g transform="translate('+x+' '+y+')"><path d="M0 0Q-5 20 0 32" stroke="#39834d" stroke-width="3" fill="none"/><ellipse cx="-4" cy="17" rx="8" ry="3" fill="#5caa64" transform="rotate(30 -4 17)"/>'+Array.from({length:5},(_,i)=>'<ellipse rx="5" ry="9" cy="-7" transform="rotate('+i*72+')" fill="'+c+'"/>').join('')+'<circle r="5" fill="#ffcb58"/></g>';
const fireworks=(x,y,c)=>'<g transform="translate('+x+' '+y+')" stroke="'+c+'" stroke-width="2.5" stroke-linecap="round">'+Array.from({length:12},(_,i)=>'<path d="M0 -7V-24" transform="rotate('+i*30+')"/>').join('')+'</g>';
const flags='<path d="M3 9Q50 28 97 9" fill="none" stroke="#795f42" stroke-width="2"/>'+Array.from({length:5},(_,i)=>'<path d="M'+(7+i*18)+' '+(12+Math.min(i,4-i)*5)+'l14 3-7 16Z" fill="'+['#ea4455','#ffd046','#4388cf','#53a965','#e28c38'][i]+'"/>').join('');
const rand=(n)=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const needles=(x,y,dx,dy,n=15)=>Array.from({length:n},(_,j)=>{const t=j/n,px=x+dx*t,py=y+dy*t,w=3+rand(j+x+y)*5;return '<path d="M'+px+' '+py+'l'+(-dy*.14-w)+' '+(dx*.12-w)+'M'+px+' '+py+'l'+(dy*.14+w)+' '+(-dx*.12+w)+'" stroke="'+['#789951','#416f39','#244c30','#123d29'][j%4]+'" stroke-width=".8" stroke-linecap="round"/>'}).join('');
const tree='<g filter="url(#soft)"><rect x="44" y="73" width="10" height="19" rx="3" fill="url(#wood)"/>'+Array.from({length:8},(_,i)=>{const y=13+i*9,w=7+i*4.8;return '<path d="M49 '+(y-8)+'Q'+(49-w*.5)+' '+y+' '+(49-w)+' '+(y+12)+'Q49 '+(y+7)+' '+(49+w)+' '+(y+12)+'Q'+(49+w*.5)+' '+y+' 49 '+(y-8)+'Z" fill="url(#pine)"/>'+needles(49,y-3,-w,14,12)+needles(49,y-3,w,14,12)}).join('')+star(49,7,10)+[[40,37],[59,48],[30,61],[63,70],[48,79],[49,55],[21,78],[71,79]].map(([x,y],i)=>'<circle cx="'+x+'" cy="'+y+'" r="4" fill="url(#'+(i%2?'gold':'orn')+')"/><circle cx="'+(x-1)+'" cy="'+(y-1.5)+'" r=".8" fill="#fff" opacity=".85"/>').join('')+Array.from({length:18},(_,i)=>{let y=24+rand(i+70)*54,x=49+(rand(i+100)-.5)*(y*.9);return '<circle cx="'+x+'" cy="'+y+'" r="2.5" fill="#ffd778" opacity=".65" filter="url(#glow)"/><circle cx="'+x+'" cy="'+y+'" r=".9" fill="#fff4bb"/>'}).join('')+'</g>';
const heart=(x,y,c)=>'<path transform="translate('+x+' '+y+')" d="M0 8C-22 -5 -12 -22 0 -12C12 -22 22 -5 0 8Z" fill="'+c+'"/>';
const ribbon=c=>'<path d="M42 83L63 49Q79 16 52 9Q23 2 26 35Q28 49 59 86L72 75Q43 41 41 29Q40 17 51 21Q63 25 49 46L28 75Z" fill="'+c+'"/>';
const scenes=[
fireworks(48,35,'#d8a52a')+fireworks(75,60,'#438bd7')+star(20,65,12)+star(48,85,8),
'<path d="M12 33Q32 17 50 33Q70 17 90 33L79 58Q62 67 50 47Q38 67 21 58Z" fill="#8a48bb" stroke="#e6b849" stroke-width="3"/><ellipse cx="32" cy="43" rx="10" ry="6" fill="#fff"/><ellipse cx="68" cy="43" rx="10" ry="6" fill="#fff"/>'+star(23,78)+star(79,80),
flower(29,45,'#e78db0')+flower(52,33,'#ad77d1')+flower(75,48,'#f0b1bc'),
'<ellipse cx="34" cy="66" rx="19" ry="27" fill="#b6d8f5"/><ellipse cx="70" cy="74" rx="18" ry="23" fill="#f2b7d0"/><path d="M17 62Q34 79 51 62M54 72Q70 88 86 72" stroke="#fff" stroke-width="5" fill="none"/><ellipse cx="58" cy="22" rx="7" ry="20" fill="#f4ece1" transform="rotate(-16 58 22)"/><ellipse cx="76" cy="22" rx="7" ry="20" fill="#f4ece1" transform="rotate(16 76 22)"/><circle cx="67" cy="45" r="18" fill="#fff7ee"/><circle cx="61" cy="42" r="2"/><circle cx="73" cy="42" r="2"/>',
flower(31,56,'#f3a4bc')+flower(54,43,'#d94a73')+heart(73,38,'#ed5275'),
flags+'<path d="M24 89L75 72M24 72L75 89" stroke="url(#wood)" stroke-width="9" stroke-linecap="round"/><path d="M50 83Q14 72 34 47Q38 62 47 32Q71 52 65 62Q75 55 79 70Q76 87 50 83Z" fill="url(#flame)"/><path d="M50 79Q35 70 51 49Q66 69 60 77Z" fill="#fff1a0"/>',
'<circle cx="35" cy="50" r="23" fill="none" stroke="#168c78" stroke-width="10"/><circle cx="65" cy="50" r="23" fill="none" stroke="#357dd0" stroke-width="10"/>'+star(50,18,8),
'<path d="M36 13H64L60 30H40Z" fill="#3975b5"/><path d="M41 31H59L67 77L50 92L33 77Z" fill="#3975b5"/><path d="M40 48L62 58M37 63L65 73" stroke="#c3e2f9" stroke-width="5"/>'+heart(78,25,'#f2c354'),
'<rect x="9" y="20" width="82" height="55" rx="3" fill="#168b4c"/><path d="M50 25L83 48L50 70L17 48Z" fill="#f4d447"/><circle cx="50" cy="48" r="13" fill="#2253a5"/><path d="M38 45Q50 44 62 51" stroke="white" stroke-width="3" fill="none"/>',
'<g stroke="#7789ad" fill="none"><path d="M24 44Q50 65 32 94M54 34Q38 64 59 94M78 49Q65 67 76 94"/></g><ellipse cx="24" cy="27" rx="15" ry="21" fill="#ef6c91"/><ellipse cx="54" cy="20" rx="15" ry="20" fill="#51a9dc"/><ellipse cx="78" cy="36" rx="14" ry="19" fill="#f2c347"/>',
ribbon('#2983d0')+star(78,28,7),
tree+gift(8,77,'#286ec7')+gift(67,77,'#d72c38')
];
// season-realistic-v2: shaded materials and light, original mascot untouched
const palette={ '#8a48bb':['#edc9ff','#9d53c1','#4b246d'], '#b6d8f5':['#f5fcff','#91c7ee','#4977a5'], '#f2b7d0':['#fff3f7','#e89abb','#a74977'], '#ef6c91':['#ffe4eb','#ed7197','#a82f5c'], '#51a9dc':['#e7faff','#55a9df','#1b568f'], '#f2c347':['#fff7bd','#f4c64f','#a66d13'], '#2983d0':['#c6e8ff','#3185ce','#174c8a'], '#d94a73':['#ffd2e1','#df507b','#8c2549'], '#e78db0':['#ffe5ef','#e78db0','#a84a75'], '#ad77d1':['#f0d9ff','#ad77d1','#67368d'], '#f0b1bc':['#fff0f2','#f0b1bc','#b75d70'], '#f3a4bc':['#ffeaf2','#f3a4bc','#b35b7b'], '#3975b5':['#c4e3ff','#3975b5','#173d72'], '#286ec7':['#b6d9ff','#286ec7','#133b7d'], '#d72c38':['#ffb1a0','#d72c38','#7c1024'], '#168b4c':['#79c77b','#168b4c','#07502d'], '#168c78':['#9be6d0','#168c78','#07554b'], '#357dd0':['#b0dcff','#357dd0','#164780']};
const shaded=(body)=>{let d='';for(const [c,p] of Object.entries(palette)){const id='mat'+c.slice(1);d+='<radialGradient id="'+id+'" cx="26%" cy="18%" r="90%"><stop stop-color="'+p[0]+'"/><stop offset=".42" stop-color="'+p[1]+'"/><stop offset="1" stop-color="'+p[2]+'"/></radialGradient>';body=body.split('fill="'+c+'"').join('fill="url(#'+id+')"').split('stroke="'+c+'"').join('stroke="url(#'+id+')"')}return '<defs>'+d+'</defs><g filter="url(#soft)">'+body+'</g>'};
const prop=document.createElement('span');prop.className='season-prop';prop.innerHTML=svg(shaded(scenes[month-1]));wrap.append(prop);
let corners='';
if(month===12){corners=Array.from({length:10},(_,i)=>{const x=i*10;return '<path d="M'+x+' -2Q'+(x-3)+' 8 '+(x-12)+' '+(25-i*1.8)+'" stroke="#35512b" stroke-width="1.8" fill="none"/>'+needles(x,-2,-12,25-i*1.8,12)+needles(x,-2,10,13-i*.6,9)}).join('')+'<path d="M0 6Q45 22 98 1" stroke="#b99143" fill="none" stroke-width="1"/>'+Array.from({length:7},(_,i)=>{const x=5+i*15,y=7+Math.sin(i/6*Math.PI)*9;return '<circle cx="'+x+'" cy="'+y+'" r="4" fill="#ffd56a" opacity=".7" filter="url(#glow)"/><circle cx="'+x+'" cy="'+y+'" r="1.7" fill="#fff8d3"/>'}).join('')+'<path d="M16 10C-2 -2 -1 21 16 14C34 -2 35 21 16 14L10 31 16 25 23 31Z" fill="url(#orn)" stroke="#9b1829" stroke-width=".4"/><circle cx="16" cy="13" r="3" fill="url(#gold)"/><path d="M38 12v7" stroke="#b78d42"/><circle cx="38" cy="24" r="5" fill="url(#orn)"/><path d="M61 7v5" stroke="#b78d42"/><circle cx="61" cy="16" r="4" fill="url(#gold)"/>'}
else if(month===6)corners=flags;
else if(month===1)corners=star(15,12,9)+star(43,8,6)+star(70,4,4);
else if(month===2)corners=star(12,12,6)+star(46,7,5)+'<path d="M3 1Q35 25 62 3" stroke="#9951ba" stroke-width="3" fill="none"/>';
else corners='<path d="M0 0Q34 22 83 0" fill="none" stroke="'+(month===11?'#398cd2':month===9?'#329052':'#d79bac')+'" stroke-width="2"/>'+star(12,10,4)+star(38,7,3);
for(const side of ['left','right']){const el=document.createElement('span');el.className='season-corner '+side;el.innerHTML=svg(corners,'0 0 100 42');header.append(el)}
// Um só calendário usa o horário de Natal. O conteúdo e a navegação são permanentes.
const calendar = [
  ['Ano Novo', '#fcd47b'], ['Carnaval', '#dfb4ff'], ['Mês da Mulher', '#ffb6ce'],
  ['Páscoa', '#eed1ff'], ['Mês das Mães', '#ffb9c2'], ['São João', '#ffcb74'],
  ['Mês do Cooperativismo', '#80e3c1'], ['Mês dos Pais', '#adcdff'], ['Independência do Brasil', '#90e4b3'],
  ['Mês das Crianças', '#ffca87'], ['Novembro Azul', '#88caff'], ['Feliz Natal', '#f4d38b']
];
const [occasion, accent] = calendar[month-1];
header.style.setProperty('--season', accent);
const greeting = document.createElement('span');
greeting.className = 'season-label';
greeting.textContent = occasion;
wrap.querySelector('.coop-caption').append(greeting);
wrap.setAttribute('aria-label', occasion + ' · Visitar o site SomosCoop');
const hero = document.querySelector('.hero');
const scene = hero?.querySelector('.hero-scene');
// Cenas do banner. Todas as coordenadas do entregador são relativas à fotografia
// institucional 21 (1916 × 821). A posição da imagem acompanha o object-fit:cover.
function photoAnimation() {
  const photo=scene.querySelector('img.hero-bg');
  if (!photo || !window.Path2D || (month===12 && new URL(photo.src).pathname!=='/arquivo/21')) return;
  const canvas=document.createElement('canvas');
  canvas.className='photo-action';
  canvas.setAttribute('aria-hidden','true');
  const c=canvas.getContext('2d');
  if(!c) return;
  scene.append(canvas);
  const PI=Math.PI, {sin,cos,abs,min,max,pow}=Math;
  const limit=v=>max(0,min(1,v));
  const blend=(a,b,u)=>a+(b-a)*u;
  const ease=(a,b,t)=>{const x=limit((t-a)/(b-a));return x*x*(3-2*x);};
  const segment=(keys,t)=>{
    let n=1;
    while (n<keys.length-1 && t>keys[n][0]) n++;
    const a=keys[n-1], b=keys[n];
    return a.slice(1).map((val,k)=>blend(val,b[k+1],ease(a[0],b[0],t)));
  };
  let w=0,h=0,ratio=1,zoom=1,dx=0,dy=0,left=0,mark=850,ready=false;
  let active=false, id=0, wait=0, before=0, seconds=0;
  function prepare() {
    if (!photo.complete || !photo.naturalWidth || !scene.clientWidth || !scene.clientHeight) return;
    if(month===12 && (photo.naturalWidth!==1916||photo.naturalHeight!==821))return;
    w=scene.clientWidth;h=scene.clientHeight;
    ratio=min(devicePixelRatio||1,2,Math.sqrt(1800000/(w*h)));
    canvas.width=Math.round(ratio*w);
    canvas.height=Math.round(ratio*h);
    zoom=max(w/1916,h/821);
    const pos=getComputedStyle(photo).objectPosition.split(' ').map(p=>parseFloat(p)/100);
    dx=(w-1916*zoom)*(Number.isFinite(pos[0])?pos[0]:.5);
    dy=(h-821*zoom)*(Number.isFinite(pos[1])?pos[1]:.5);
    const buttons=Array.from(hero.querySelectorAll('.actions a'),el=>el.getBoundingClientRect().right);
    const stacked=matchMedia('(max-width:740px)').matches;
    const edge=matchMedia('(max-width:1050px)').matches ? .397 : .35;
    const usable=stacked?0:max(edge*w,max(...buttons)-scene.getBoundingClientRect().left+10);
    left=(usable-dx)/zoom;
    mark=min(1090,max(850,left+151));
    ready=true;
    resumeAnimation();
  }
  const circle=(x,y,r,color,ry=r,angle=0)=>{
    c.beginPath();c.ellipse(x,y,r,ry,angle,0,PI*2);c.fillStyle=color;c.fill();
  };
  function path(d,fill,line,width=1) {
    const p=new Path2D(d);
    if(fill){c.fillStyle=fill;c.fill(p);}
    if(line){c.strokeStyle=line;c.lineWidth=width;c.stroke(p);}
  }
  const line=(x,y,u,v,color,size)=>{
    c.strokeStyle=color;c.lineWidth=size;c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.stroke();
  };
  function gradient(g,palette) {
    palette.forEach((color,i)=>g.addColorStop(i/(palette.length-1),color));
    return g;
  }
  const linear=(x,y,u,v,...palette)=>gradient(c.createLinearGradient(x,y,u,v),palette);
  const round=(x,y,r,...palette)=>gradient(c.createRadialGradient(x-r*.44,y-r*.53,0,x,y,r*1.06),palette);
  function snow(x,y,r) {
    circle(x,y,r,round(x,y,r,'#fffef6','#fff','#edf8ff','#bbd6f1'));
  }
  function mitten(x,y,angle){
    c.save();c.translate(x,y);c.rotate(angle);
    circle(0,0,18,round(0,0,19,'#ff9672','#f53c34','#b30e28','#790d1b'),20);
    circle(14,2,7,'#df2533',11,.5);
    path('M-15 11Q0 15 15 11L17 20Q0 26 -16 20Z',linear(-14,12,15,22,'#fffcef','#e5f4ff','#b3cde4'));
    c.restore();
  }
  function boot(x,y,a){
    c.save();c.translate(x,y);c.rotate(a);
    path('M-18 -12Q-14 -23 7 -20L12 -12Q39 -10 32 6Q14 15 -19 7Z',linear(-4,-19,2,11,'#4d92e8','#143c82','#0a1e42'));
    path('M-17 -14Q-6 -10 11 -16',null,'#f1fbfe',6);
    path('M-18 6Q12 12 31 5',null,'#071635',6);
    c.restore();
  }
  function kidHead(t,blink,laugh){
    c.save();c.translate(2,-184);c.rotate(-.18-.09*laugh+.035*sin(5*t));
    // Neve granulada, bochechas e olhos com reflexo do pôr do sol.
    circle(0,0,70,round(-3,-4,74,'#fffcf2','#fff','#e0f3ff','#98b9df'),65);
    for(let i=1;i<=48;i++){
      const a=i*2.399,d=58*Math.sqrt(i/48);
      circle(d*cos(a),d*sin(a),.7+rand(i),i%2?'#ffffffbf':'#87abd138');
    }
    for(const x of [-16,53]){
      circle(x,12,13,gradient(c.createRadialGradient(x,12,1,x,12,14),['#f77a67a0','#ff836200']));
    }
    for(const x of [3,45]){
      const y=x===3?-6:-8;
      path('M'+(x-9)+' '+(y-14)+'q7 -7 15 -3',null,'#503533',3.8);
      if(blink || laugh>.6) path('M'+(x-7)+' '+y+'q6 -9 13 -1',null,'#132541',4.3);
      else {
        circle(x,y,x===3?7.9:6.2,round(x,y,9,'#355377','#172743','#04122b'),10);
        circle(x+2,y-4,2.6,'#fff');circle(x-2,y+3,1.4,'#bddfff');
      }
    }
    path('M1 22Q23 35 42 18Q28 51 1 22Z','#44212d');
    path('M14 30Q23 26 32 29Q25 37 14 30Z','#ff7c83');
    path('M2 22Q23 35 42 18',null,'#3d2d34',3.2);
    path('M21 0Q27 -6 71 1Q76 2 71 5L28 15Q15 16 21 0Z',linear(22,-3,27,15,'#ffcd63','#ff801e','#d84700'));
    path('M34 0l-1 5M45 1l-1 3',null,'#ce4a1077',2);
    // Gorro de tricô com dobra e pompom.
    c.rotate(.12);
    path('M-70 -37Q-79 -90 -115 -77Q-67 -136 0 -109Q47 -104 62 -47L56 -33Z',linear(-78,-90,61,-67,'#ac1021','#ff5348','#de1529','#9c0c23'));
    for(let i=-6;i<=5;i++){
      path('M'+(i*10)+' -44 q0 -40 '+(-18-i*4)+' -53',null,'#fff1cd26',2);
    }
    const pomY=-72+sin(t*12)*4;
    snow(-101,pomY,23);
    for(let i=0;i<20;i++) circle(-101+cos(i*PI*.1)*19,pomY+sin(i*PI*.1)*18,4,i<10?'#c9e0f3':'#fff');
    path('M-71 -59Q-15 -72 57 -60Q72 -55 70 -34L65 -28Q-7 -39 -65 -24Q-79 -25 -71 -59Z',linear(-57,-65,-52,-23,'#fffdf4','#fafcff','#bbd4ed'));
    for(let i=-6;i<=6;i++){
      const x=i*10,y=-65+Math.abs(x)*.11;
      line(x,y+5,x+1,y+23,'#acbed244',2.2);
    }
    c.restore();
  }
  // Antecipação, lançamento e corrida com apoio alternado dos pés.
  function snowKid(t) {
    const entry=ease(.45,1.86,t), exit=pow(limit((t-5.55)/1.5),1.44);
    const x=blend(left-147,mark,1-pow(1-entry,1.35)) - (mark-left+200)*exit;
    const running=(1-ease(1.46,1.94,t))+ease(5.52,5.93,t);
    const turn=ease(5.32,5.83,t);
    const dir=1-2*turn;
    const laugh=ease(3.63,4.14,t)-ease(5.05,5.42,t);
    const wave=sin(16*t)*running;
    const hop=abs(cos(16*t))*24*running+abs(sin(10*t))*laugh*9;
    const wind=ease(1.95,2.38,t)-ease(2.38,2.73,t);
    const follow=ease(2.4,2.73,t)-ease(2.73,3.26,t);
    const ground=746, y=ground-hop+12*wind;
    if(t<.45||t>7.2)return [mark+106,535];
    c.save();
    c.globalAlpha*=ease(left-94,left+75,x);
    const shadow=c.createRadialGradient(0,0,0,0,0,113);
    shadow.addColorStop(0,'#24171ac4');shadow.addColorStop(1,'#291e1800');
    c.save();c.translate(x,ground-1);c.scale(1,.19);circle(0,0,113,shadow);c.restore();
    c.translate(x,y);c.scale(dir < 0?-1:1,1);
    const shoulderY=-126;
    const hand=segment([[.45,74,-138],[1.93,84,-140],[2.13,26,-101],[2.35,-106,-155],[2.48,-54,-97],[2.57,53,-112],[2.69,90,-219],[2.94,111,-123],[3.5,77,-106],[4.15,65,-143],[5.15,75,-136],[5.6,77,-99]],t);
    const hx=hand[0]+wave*39,hy=hand[1]-abs(wave)*31;
    const trail=4*sin(9*t);
    const far=wave*33;
    boot(28+far,-11-abs(wave)*8,.42*wave);
    boot(-29-far,-10+wave*11,-.50*wave);
    c.save();
    c.translate(0,-90);
    c.rotate(-wind*.21+follow*.12+running*.16+.06*sin(t*4));
    c.scale(.84+.16*abs(dir),1);
    c.translate(0,90);
    path('M-47 -128Q-96 -122 -111 '+(-99+trail)+'L-131 '+(-64+trail)+'Q-95 -56 -64 -108Z',linear(-102,-128,-100,-70,'#122c7d','#006bf6','#1246bd'));
    line(-115,-94+trail,-88,-79+trail,'#f4d467',6);
    const backY=-112+wave*46-laugh*(60+sin(t*14)*16);
    line(-51,-113,-86,-115,'#6a401e',9);
    line(-86,-115,-100,backY,'#462913',8);
    mitten(-100,backY,-.72);
    c.save();c.translate(0,-83);c.scale(1,.97);
    snow(0,0,78);
    c.restore();
    for(let i=0;i<3;i++) circle(22,-97+26*i,6.8,round(22,-97+26*i,7,'#627a91','#102037','#04132a'));
    path('M-55 -132Q-65 -94 -51 -65Q-37 -60 -22 -71Q-38 -105 -23 -129Z',linear(-60,-84,-24,-89,'#07358a','#1a82ff','#094595'));
    path('M-56 -80Q-40 -76 -28 -85',null,'#ffdb77',5);
    path('M-63 -146Q-11 -134 56 -150Q78 -131 55 -119Q-12 -100 -64 -119Q-75 -129 -63 -146Z',linear(0,-149,0,-110,'#00286b','#097deb','#1863d5','#0c3781'));
    kidHead(t,abs(t-1.88)<.06||abs(t-3.37)<.095,laugh);
    c.restore();
    const ex=blend(40,hx,.48)+15,ey=blend(shoulderY,hy,.43)+23;
    line(40,shoulderY,ex,ey,'#462c1f',11);
    line(ex,ey,hx,hy,'#694127',10);
    line(ex,ey-3,hx,hy-3,'#a8753b',2);
    mitten(hx,hy,.62);
    if(t<2.69)snow(hx+4,hy-26,24);
    c.restore();
    return [x+hx+4,y+hy-26];
  }
  // O rosto e a parte de cima do uniforme vêm da foto visível do próprio site.
  // Os movimentos usam as articulações do pescoço, ombro, cotovelo e pulso.
  const head='M1316 169Q1335 131 1375 147Q1404 155 1396 190L1391 209L1381 222L1358 229L1330 233Q1300 228 1308 207L1311 188L1316 181Z';
  function photoPatch(outline,sx,sy,sw,sh,x,y,tw,th){
    c.save();c.clip(new Path2D(outline));c.drawImage(photo,sx,sy,sw,sh,x,y,tw,th);c.restore();
  }
  function lookAtKid(time) {
    const nod=ease(.61,1.45,time)-ease(3.08,3.95,time);
    const smile=ease(.73,1.27,time)-ease(3.18,3.84,time);
    const recoil=ease(0,.115,time)-ease(.115,.6,time);
    const close=ease(-.08,.04,time)-ease(.55,.87,time);
    if(time<-.08||time>4.0)return;
    c.save();
    const factor=limit((nod+recoil)*8);
    c.globalAlpha=factor;
    photoPatch(head,1398,139,17,96,1304,139,97,96);
    path('M1331 217L1375 204L1381 232L1340 256Z',linear(1334,217,1380,233,'#301d19','#754832','#cf7940'));
    c.globalAlpha=1;
    c.translate(1350+5*recoil,222+3*nod);
    c.rotate(-nod*.33+recoil*.1);
    c.translate(-1350,-222);
    // Silhueta rígida, sem distorcer a foto durante a inclinação.
    photoPatch('M1318 174C1327 152 1345 140 1369 147Q1398 154 1394 179L1389 205Q1387 214 1380 221Q1363 227 1354 229Q1329 239 1310 220Q1307 215 1314 193L1315 190L1321 182Z',1300,140,105,100,1300,140,105,100);
    c.globalAlpha=limit(close+smile*.79);
    path('M1331 178Q1339 174 1349 180Q1343 186 1332 183Z','#955c47');
    path('M1333 179q6 2 12 0',null,'#3d2620',1.45);
    line(1319,179,1323,179,'#532f1c',1.3);
    if(smile>.2){
      circle(1336,180,1.68,'#211818');
      circle(1335,179,.55,'#ffefce');
    }
    c.globalAlpha=smile*.9;
    path('M1314 198Q1325 203 1336 197Q1330 209 1319 206Z','#4d201b');
    path('M1317 199Q1324 202 1333 198Q1328 204 1319 202Z','#ffebd6');
    path('M1319 207Q1326 210 1332 204',null,'#a96248',1.4);
    path('M1334 194Q1338 195 1338 199',null,'#6a3727',1.1);
    c.restore();
  }
  function hand(x,y,rotation) {
    c.save();c.translate(x,y);c.rotate(rotation);
    const skin=linear(-18,-8,14,-24,'#63372a','#a76449','#b57656','#854733');
    path('M-14 4L-17 -27Q-17 -38 -9 -39L12 -39Q18 -36 16 -19L14 5Z',skin);
    for(let j=0;j<4;j++){
      const xx=-13+j*8.3,yy=[-55,-63,-60,-52][j];
      line(xx,-32,xx-2,yy+8,'#764231',8.7);
      line(xx,-32,xx-2,yy+8,linear(xx-5,0,xx+4,0,'#754331','#b37252','#94583b'),7.8);
      line(xx-2,yy+8,xx-3,yy,'#a5684c',7.4);
      line(xx-3,yy+2,xx-3,yy,'#cd8e69',4.5);
      line(xx-2,-37,xx+1,-37,'#d28a614d',1.2);
    }
    path('M-7 -9Q-22 -15 -25 -34Q-24 -41 -18 -34L-9 -22Z',skin);
    line(-14,-17,-8,-29,'#e8a97b44',2);
    c.restore();
  }
  function sleeve(a,b,base,tip,dark) {
    const x=b[0]-a[0], y=b[1]-a[1], len=Math.hypot(x,y);
    c.save();c.translate(...a);c.rotate(Math.atan2(y,x));
    const shade=linear(0,-base,0,base,...(dark?['#4771b4','#1d4e91','#114082','#052452','#031632']:['#061737','#04356e','#0d4698','#21599e','#5574ae']));
    path('M0 '+(-base)+'Q'+len*.48+' '+(-base-2)+' '+len+' '+(-tip)+'L'+len+' '+tip+'Q'+len*.45+' '+base+' 0 '+base+'A'+base+' '+base+' 0 0 1 0 '+(-base),shade);
    for (const [f,yf] of [[.08,.7],[.19,-.75],[.36,-.6],[.84,.74],[.92,-.9]]) {
      const t=len*f;
      path('M'+t+' '+(base*yf)+'q-9 '+(-base*yf*.7)+' 1 '+(-base*yf*1.32),null,'#00194470',3);
      path('M'+(t+3)+' '+(base*yf)+'q-9 '+(-base*yf*.7)+' 0 '+(-base*yf*1.32),null,'#4a72a957',1.5);
    }
    c.restore();
  }
  function cleanCheek(t){
    if (t<.14||t>2.43) return;
    const lift=ease(.14,.78,t)-ease(1.56,2.43,t);
    const [ex,ey,wx,wy,theta]=segment([
      [.14,1447,358,1424,433,-2.44],[.36,1455,349,1378,397,-1.59],
      [.62,1446,320,1354,290,-.77],[.85,1422,307,1355,213,-.44],
      [1.07,1419,309,1342,231,-.63],[1.32,1412,319,1319,263,-.77],
      [1.62,1434,335,1332,307,-1.32],[2.18,1450,358,1385,392,-1.86],
      [2.43,1447,358,1424,433,-2.44]
    ],t);
    c.save();c.globalAlpha=min(1,lift*5);
    // Reconstituir a parte do bolso, banco e margem que o antebraço ocultava.
    photoPatch('M1420 249Q1448 258 1458 274Q1471 325 1482 351L1477 389Q1458 435 1440 448L1425 453L1411 422L1423 406L1420 371L1418 347L1419 311Q1423 279 1420 249Z',1478,252,41,197,1410,249,73,204);
    photoPatch('M1365 429Q1382 422 1408 422L1427 452L1421 489L1372 484Z',1302,448,60,68,1363,420,67,74);
    path('M1376 430L1407 424L1424 453L1408 473L1399 438Z',linear(1379,424,1418,468,'#101011','#252021','#100f11'));
    path('M1391 433L1408 474',null,'#3c3030',1.8);
    photoPatch('M1424 450Q1437 437 1485 436L1485 458L1423 465Z',1481,437,41,28,1422,437,64,28);
    c.globalAlpha=limit(lift*4);
    const e=[ex,ey],wr=[wx,wy];
    photoPatch('M1403 246Q1442 247 1452 275L1444 290L1420 296L1402 282Z',1401,242,53,57,1401,242,53,57);
    sleeve([1424,280],e,23,23,false);
    hand(wx,wy,theta);
    sleeve(e,wr,22,17,true);
    const u=Math.atan2(wy-ey,wx-ex);
    c.save();c.translate(wx,wy);c.rotate(u);
    path('M-18 -18Q-24 -2 -18 18L4 16Q-2 0 4 -16Z',linear(0,-18,0,18,'#25304b','#101114','#060912'));
    c.restore();c.restore();
  }
  function burst(t,x,y,count,scale){
    if(t<0||t>1.15)return;
    for(let i=0;i<count;i++){
      const a=rand(4*i+2)*PI*2;
      const speed=(80+273*rand(i+4))*scale;
      const life=.35+rand(i+33)*.8;
      c.globalAlpha=limit(1-t/life);
      circle(x+cos(a)*t*speed-45*t,y+sin(a)*t*speed+420*t*t,1.1+5.4*rand(i+5),'#fff');
    }
    c.globalAlpha=1;
  }
  function winter(t) {
    const impact=t-3.39;
    const loose=ease(.88,1.32,impact);
    snowKid(t);
    if(t>=2.69 && impact<0){
      const k=(t-2.69)/.70;
      const ball=u=>[blend(mark+94,1328,u),blend(501,190,u)-525*u*(1-u)];
      for(let i=1;i<=9;i++) {
        c.globalAlpha=(10-i)*.07;
        circle(...ball(max(0,k-i*.01)),19-i*1.35,'white');
      }
      c.globalAlpha=1;
      snow(...ball(k),24-6*k);
    }
    lookAtKid(impact);
    if(impact>=0 && loose<1){
      const x=1327-17*loose, y=191+34*loose;
      c.globalAlpha=1-loose;
      circle(x,y,23,round(x,y,25,'#fff','#eff7ff','#c6d9ec'),25);
      for(let i=0;i<21;i++){
        const a=i*PI*2/21, r=19+rand(i+8)*4;
        circle(x+r*cos(a),y+r*sin(a),4+rand(i)*6,i<10?'#d9ebfb':'#ffffff');
      }
      c.globalAlpha=1;
    }
    cleanCheek(impact);
    burst(impact,1325,188,54,1);
    burst(impact-1.11,1314,211,32,.43);
  }
  // Luzes de réveillon sobre o céu, com trilhas progressivas e queda das faíscas.
  function newYear(t) {
    // A curva do painel azul também limita o espaço livre no céu.
    const sky=matchMedia('(max-width:740px)').matches ? 920 : min(1150,max(1035,(.465*w-dx)/zoom+105));
    const shows=[
      [0,sky,133,113,'#ffbf4a','#fff4c5'],
      [1.42,1195,94,88,'#208aff','#c9f7ff'],
      [2.28,1474,78,74,'#f39532','#fffce0'],
      [4.5,sky+35,119,119,'#e28238','#fff1aa'],
      [5.02,sky-58,113,72,'#2075eb','#c7faff'],
      [6.5,1540,100,99,'#277af2','#fefbff']
    ];
    c.save();
    c.beginPath();c.rect(0,0,1916,322);c.clip();
    for(const [start,x,y,r,color,core] of shows){
      const u=(t-start+9)%9;
      if(u>2.64)continue;
      const k=u-.72;
      const px=x+max(0,-k*36);
      const py=y+max(0,-k)**2*287;
      if(k<0){
        c.globalAlpha=ease(0,.16,u);
        line(px+8,py+39,px,py,linear(px+8,py+39,px,py,'#ffffff00',core),3);
        circle(px,py,3.4,core);
        continue;
      }
      const glow=gradient(c.createRadialGradient(x,y,1,x,y,r*1.18),[color+'80',color+'30',color+'00']);
      c.globalAlpha=.65*limit(1-k*.67);
      circle(x,y,r*1.18,glow);
      for(let j=0;j<76;j++) {
        const a=(j+rand(j+7)*.42)*2.39996;
        const len=r*(.4+.7*rand(j+start));
        const life=.82+.94*rand(j*1.6);
        if(k>life)continue;
        const tip=q=>{
          const d=len*(1-Math.exp(-2.8*q));
          return [x+d*cos(a)+q*q*7,y+d*sin(a)+44*q*q];
        };
        const v=tip(k), back=tip(max(0,k-.17*(1-k/life)));
        c.globalAlpha=limit((life-k)*1.45)*(.77+.23*sin(21*k+j));
        line(...back,...v,color,4);
        line(...back,...v,core,1.75);
        circle(...v,1.8+rand(j)*1.7,core);
      }
    }
    c.restore();
  }
  function draw(time) {
    c.setTransform(1,0,0,1,0,0);
    c.clearRect(0,0,canvas.width,canvas.height);
    c.setTransform(ratio*zoom,0,0,ratio*zoom,ratio*dx,ratio*dy);
    c.lineCap=c.lineJoin='round';
    if(month===12)winter(time);
    else newYear(time);
  }
  function frame(now) {
    if(!active||!ready)return;
    if (!before || now-before>=1000/38) {
      seconds+=before?min(.06,(now-before)/1000):0;
      before=now;
      if (month===12 && seconds>7.65) {
        draw(7.65);
        seconds=0;
        before=0;
        wait=setTimeout(resumeAnimation,33000);
        return;
      }
      draw(seconds%90);
    }
    id=requestAnimationFrame(frame);
  }
  function resumeAnimation(){
    if (!ready || !active) return;
    cancelAnimationFrame(id);clearTimeout(wait);
    before=0;
    id=requestAnimationFrame(frame);
  }
  function play(next,paused) {
    if (paused) {
      c.clearRect(-2048,-2048,8192,8192);
      canvas.hidden=true;seconds=0;
    } else canvas.hidden=false;
    if(next===active)return;
    active=next;
    if(next)resumeAnimation();
    else {cancelAnimationFrame(id);clearTimeout(wait);}
  }
  new ResizeObserver(prepare).observe(scene);
  photo.addEventListener('load',prepare);
  prepare();
  return {play};
}
const winterScene=scene && (month===1||month===12)?photoAnimation():null;
if (scene && month===1 && winterScene) {
  const control=document.createElement('button');
  control.type='button';
  control.className='snow-toggle new-year';
  hero.append(control);
  let enabled=!motion.matches, seen=false;
  try{enabled=enabled && localStorage.getItem('coopex:fireworks')!=='off';}catch{}
  function refresh(){
    const label=enabled?'Pausar fogos':'Ativar fogos';
    control.title=label;control.setAttribute('aria-label',label);
    control.innerHTML='<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v5m0 10v5M2 12h5m10 0h5M5 5l3 3m8 8 3 3M5 19l3-3m8-8 3-3"/></svg><span>'+label+'</span>';
    winterScene.play(seen&&enabled&&!document.hidden&&!document.querySelector('dialog[open]'),!enabled);
  }
  control.addEventListener('click',()=>{
    enabled=!enabled;
    try{localStorage.setItem('coopex:fireworks',enabled?'on':'off');}catch{}
    refresh();
  });
  motion.addEventListener('change',e=>{if(e.matches)enabled=false;refresh();});
  document.addEventListener('visibilitychange',refresh);
  document.querySelectorAll('dialog').forEach(d=>new MutationObserver(refresh).observe(d,{attributes:true,attributeFilter:['open']}));
  new IntersectionObserver(rows=>{seen=rows[0].isIntersecting;refresh();}).observe(scene);
  refresh();
}

if (month !== 12 || !scene) return;

// Adornos vetoriais discretos. Não interceptam toques nem modificam a fotografia.
const holiday = document.createElement('div');
holiday.className = 'holiday';
holiday.setAttribute('aria-hidden','true');
holiday.innerHTML = `<svg viewBox="0 0 124 146" class="ornaments">
  <defs>
    <radialGradient id="bauble" cx=".29" cy=".25" r=".81">
      <stop stop-color="#fffde8"/><stop offset=".26" stop-color="#edcf88"/><stop offset=".63" stop-color="#c18831"/><stop offset=".88" stop-color="#926125"/><stop offset="1" stop-color="#efc975"/>
    </radialGradient>
    <path id="glint" d="M0 -10 Q1 -1 7 0 Q1 1 0 10 Q-1 1 -7 0 Q-1 -1 0 -10Z" fill="#fff9e7"/>
  </defs>
  <path d="M14 0v26M53 0v59M94 0v90" stroke="#fff5d5" stroke-width="1.2"/>
  <use href="#glint" x="14" y="31"/>
  <path d="M53 53l5 11 13 2-9 9 2 13-11-6-12 6 3-13-10-9 13-2Z" fill="url(#bauble)" stroke="#ffebae"/>
  <path d="M90 87h8v8h-8z" fill="url(#bauble)"/>
  <circle cx="94" cy="111" r="19" fill="url(#bauble)" stroke="#ffeabe"/>
  <path d="M76 108q17 13 36 0M76 113q17 13 36 0" fill="none" stroke="#fff6d4" stroke-width="1.3"/>
  <use href="#glint" x="85" y="101"/>
</svg>`;
scene.append(holiday);
if (!Element.prototype.animate) return;
const toggle = document.createElement('button');
toggle.type = 'button';
toggle.className = 'snow-toggle';
toggle.innerHTML = `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">
  <path d="M12 2v20M9 4l3 3 3-3M9 20l3-3 3 3M3 7l18 10M4 11l4-1-1-4M17 18l-1-4 4-1M3 17L21 7M7 18l1-4-4-1M20 11l-4-1 1-4"/>
</svg><span></span>`;
hero.append(toggle);
let paused = motion.matches;
try { paused = paused || localStorage.getItem('coopex:snow') === 'off'; } catch {}
let inView = false;
let flakes = [];
function syncSnow() {
  const active = !paused && inView && !document.hidden && !document.querySelector('dialog[open]');
  for (const item of flakes) active ? item.play() : item.pause();
  holiday.classList.toggle('still', paused);
  winterScene?.play(active,paused);
  const label = paused ? 'Ativar neve' : 'Pausar neve';
  toggle.title = label;
  toggle.setAttribute('aria-label', label);
  toggle.querySelector('span').textContent = label;
}
function placeSnow() {
  const w = scene.clientWidth, h = scene.clientHeight;
  if (!w || !h) return;
  for (const a of flakes) a.cancel();
  holiday.querySelectorAll('.flake').forEach(el => el.remove());
  flakes = [];
  const mobile = matchMedia('(max-width:740px)').matches;
  const start = mobile ? 0 : .39;
  const count = Math.min(76, Math.max(26, Math.round(w * h / 7300)));
  for (let i = 0; i < count; i++) {
    const flake = document.createElement('i');
    flake.className = 'flake';
    const depth = Math.random(), size = 1.6 + depth * depth * 4;
    const x = w * (start + Math.random() * (1-start));
    const drift = (Math.random()-.35) * Math.min(w*.13,110);
    const duration = (h+30)/(22+depth*44)*1000;
    flake.style.cssText = 'left:'+x+'px;width:'+size+'px;height:'+size+'px;opacity:'+(.47+depth*.45);
    holiday.append(flake);
    const frames = Array.from({length:7}, (_,j) => {
      const t = j/6;
      const dx = t*drift + Math.sin(t*7+i)*12;
      return {transform:'translate('+dx+'px,'+(t*(h+24)-12)+'px)'};
    });
    flakes.push(flake.animate(frames, {duration,delay:-Math.random()*duration,iterations:Infinity}));
  }
  syncSnow();
}
toggle.addEventListener('click', () => {
  paused = !paused;
  try {localStorage.setItem('coopex:snow', paused ? 'off' : 'on');} catch {}
  syncSnow();
});
motion.addEventListener('change', e => {if(e.matches){paused=true;syncSnow();}});
document.addEventListener('visibilitychange', syncSnow);
document.querySelectorAll('dialog').forEach(d => new MutationObserver(syncSnow).observe(d, {attributes:true,attributeFilter:['open']}));
new IntersectionObserver(entries => {inView = entries[0].isIntersecting;syncSnow();}).observe(scene);
new ResizeObserver(placeSnow).observe(scene);
syncSnow();
})();
'''

VERSION = hashlib.sha256((CSS + SCRIPT).encode()).hexdigest()[:12]
