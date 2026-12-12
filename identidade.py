"""Recursos públicos independentes dos estilos e scripts da administração."""
import hashlib

CSS = r'''@font-face{
  font-family:Jakarta;
  src:url(/static/fonts/jakarta-latin.woff2) format("woff2");
  font-style:normal;font-weight:200 800;font-display:swap;
}
:root{
  --ink:#0c2345;--body:#455972;--muted:#5b6d85;--blue:#065edb;--deep:#044cb9;
  --paper:#fff;--mist:#eaf4ff;--ice:#e9f2ff;--line:#dce5f0;--gold:#efa918;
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
.hero{position:relative;isolation:isolate;--ocean:#075ddd;background:var(--ocean);display:grid;align-items:center;min-height:clamp(430px,34.6vw,580px)}
.hero-scene{position:absolute;inset:0 0 0 auto;width:min(81%,1390px);z-index:-2}
.hero-bg{width:100%;height:100%;object-fit:cover;object-position:76% 54%}
.hero-scene:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#075ddd 0%,#075ddd 13%,#075dddf2 23%,#0863e198 35%,#0863e11c 47%,transparent 58%)}
.hero-copy{width:53%;padding-block:clamp(46px,4.2vw,82px)}
.hero h1{font-size:clamp(48px,4.55vw,68px);line-height:1.105;letter-spacing:-.05em;word-spacing:.045em;margin-block:19px 21px}
.hero h1.custom-title{font-size:clamp(36px,3.1vw,50px);overflow-wrap:anywhere}
.hero p{font-size:clamp(16px,1.25vw,19px);line-height:1.65;max-width:27em;letter-spacing:-.008em;color:#fff}
.hero .actions{margin-top:29px}
.hero:before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse 48% 135% at -4% 115%,#00aaff8c,transparent 88%),radial-gradient(ellipse 45% 119% at 2% -5%,#023fad8f,transparent 96%);pointer-events:none}
.hero .eyebrow{color:#e0f4ff}
.hero .eyebrow:before{background:#7addff}
.hero h1{color:white}
.hero h1 em{color:#dcf5ff}
.hero .primary{background:white;box-shadow:0 5px 14px #04398622;color:#0455c6;gap:18px}
.hero .primary:hover{background:#e5f4ff}
.hero .secondary{color:white;border-color:#ffffffad;background:#0053bf61}
.hero .secondary .icon{color:inherit}
.hero .secondary:hover{background:#ffffff29;border-color:white}
.hero.no-photo{background:linear-gradient(120deg,#085bd4,#0780ef)}
.no-photo .hero-copy{width:min(100%,860px)}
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
.home-reviews{background:linear-gradient(110deg,#deefff,#eaf5ff);padding-block:34px}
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
.site-footer{background:linear-gradient(108deg,#084fc7 0%,#0663dc 62%,#0875e5);color:white;position:relative;overflow:hidden}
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
@media(min-width:1710px){
 .hero-scene{inset-inline:calc(50% - 475px) 0;width:auto}
 .hero-bg{object-position:75% 65%}
}
@media(min-width:1970px){
 .hero-scene{width:1410px;inset-inline:calc(50% - 455px) auto}
 .hero-scene:after{background:linear-gradient(90deg,#075ddd 0%,#075ddd 14%,#075ddde6 25%,#0863e166 38%,transparent 56%,transparent 92%,#075ddd 99.8%)}
}
@media(max-width:1200px){
 :root{--gap:4vw;--header:76px}
 .hero h1{font-size:4.7vw}
 .hero p{max-width:26em}
 .btn{padding-inline:17px;font-size:14px}
 .hero-copy{padding-block:40px}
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
 .hero{min-height:395px}
 .hero-scene{width:80%}
 .hero-bg{object-position:73% center}
 .hero-scene:after{background:linear-gradient(90deg,#075ddd 0%,#075ddd 18%,#075dddf5 26%,#075dddaf 36%,#075ddd00 56%)}
 .hero p{max-width:min(93%,25em)}
 .hero-copy{width:55%}
 .hero .actions{gap:10px}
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
 .hero h1{font-size:4.9vw}
 .hero .btn{padding-inline:12px;gap:8px;font-size:13px}
 .hero p{font-size:15px}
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
 .hero:before{background:radial-gradient(ellipse 95% 50% at 0 8%,#0e80f6,transparent)}
 .hero-scene{order:2;position:relative;width:100%;height:clamp(210px,59vw,320px);margin-top:0;overflow:hidden}
 .hero-bg{object-position:81% 55%}
 .hero-scene:after{background:linear-gradient(180deg,#075ddd,#075dddbb 5%,#075ddd00 24%)}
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
 .review{min-height:153px}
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
@media(min-width:741px){.hero-scene:after{left:-2px}}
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
