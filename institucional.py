"""Páginas públicas da COOPEX. Os dados de conteúdo continuam no painel do site."""

INDEX = r'''<!doctype html>
<html lang="pt-BR" translate="no">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#ffffff">
  <link rel="canonical" href="https://www.coopexentregas.com.br{{ canonical_path|default('/') }}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{{ seo_title }}">
  <meta property="og:description" content="{{ seo_description }}">
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","logo":"https://www.coopexentregas.com.br/static/img/coopex-logo-nova.png","sameAs":["https://www.instagram.com/coopex.entregas/"],"name":"COOPEX Entregas","url":"https://www.coopexentregas.com.br/","foundingDate":"2002","areaServed":{"@type":"City","name":"Natal"}}</script>
  <title>{{ seo_title }}</title>
  <meta name="description" content="{{ seo_description }}">
<meta property="og:image" content="https://www.coopexentregas.com.br/static/img/coopex-logo-nova.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon.png?v=20261201-simbolo">
  <link rel="shortcut icon" href="/favicon.ico?v=20261201-simbolo">
  <link rel="apple-touch-icon" href="/static/img/coopex-favicon-novo.png">
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"COOPEX Entregas","alternateName":"COOPEX","url":"https://www.coopexentregas.com.br/"}</script>
  <meta property="og:site_name" content="COOPEX Entregas">
  <meta name="google" content="notranslate">
  <meta property="og:url" content="https://www.coopexentregas.com.br{{ canonical_path }}">
  <script id="page-schema" type="application/ld+json">{{ seo_webpage|tojson }}</script>
  <script id="coopex-page-meta" type="application/json">{{ seo_pages|tojson }}</script>
  <link rel="preload" href="/static/fonts/jakarta-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/static/institucional.css?v={{ design_version }}">
  <script defer src="/static/institucional.js?v={{ design_version }}"></script>
  <noscript><style>@media(max-width:1050px){.mast{position:static}.mast .nav{height:auto;flex-wrap:wrap;padding-block:10px}.mast #mainNavigation{position:static;display:flex;flex-flow:row wrap;order:5;width:100%;gap:12px;box-shadow:none;padding:0}.mast .menu-btn{display:none}}.review p{display:block}.track{scrollbar-width:auto}.arrows{display:none}</style></noscript>
</head>
{% macro icon(name) -%}<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-{{ name }}"></use></svg>{%- endmacro %}
{% macro page(name) -%}id="{{ name }}" class="page-section{% if pagina == name %} active{% endif %}"{% if pagina != name %} hidden{% endif %} tabindex="-1"{%- endmacro %}
{% macro arrows(id, label) -%}
  <div class="arrows">
    <button type="button" aria-label="{{ label }} anterior" aria-controls="{{ id }}" data-step="-1">{{ icon('ChevronLeft') }}</button>
    <button type="button" aria-label="{{ label }} seguinte" aria-controls="{{ id }}" data-step="1">{{ icon('ChevronRight') }}</button>
  </div>
{%- endmacro %}
{% macro partner(p, named=false) -%}
  <a class="home-partner" href="{{ url_for('parceiro_ir', partner_id=p.id) }}" target="_blank" rel="noopener" title="{{ p.nome }}" aria-label="{{ p.nome }}">
    {% if p.logo %}<img src="{{ arquivo_url(p.logo) }}" alt="{{ p.nome }}" loading="lazy" decoding="async" fetchpriority="low">{% endif %}
    {% if named or not p.logo %}<span>{{ p.nome }}</span>{% endif %}
  </a>
{%- endmacro %}
{% macro photo(file, pos, alt) -%}
  {% if file %}<figure class="institutional-photo"><img src="{{ arquivo_url(file) }}" style="object-position:{{ pos }}" alt="{{ alt }}" loading="lazy" decoding="async"></figure>{% endif %}
{%- endmacro %}
{% set total_cooperados = count_members(cfg.quadro_social) %}
{% set client = 'https://www.financeiro.coopexentregas.com.br/cliente/' %}
{% set phone = cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '')|replace('+','') %}
{% set wa = 'https://wa.me/' ~ ('55' if phone|length in [10,11] else '') ~ phone %}
{% set instagram = 'https://instagram.com/' ~ cfg.instagram|replace('@','') %}
{% set menu = [('inicio','Início'),('sobre','Sobre'),('servicos','Serviços'),('anuncie','Divulgue sua marca'),('trabalhe','Trabalhe conosco'),('contato','Contato')] %}
<body class="institucional">
  <svg aria-hidden="true" width="0" height="0" style="position:absolute" xmlns="http://www.w3.org/2000/svg">
  <symbol id="i-UserRound" viewBox="0 0 24 24"><circle cx="12" cy="8" r="5"></circle><path d="M20 21a8 8 0 0 0-16 0"></path></symbol>
  <symbol id="i-Menu" viewBox="0 0 24 24"><path d="M4 5h16"></path><path d="M4 12h16"></path><path d="M4 19h16"></path></symbol>
  <symbol id="i-X" viewBox="0 0 24 24"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></symbol>
  <symbol id="i-ArrowRight" viewBox="0 0 24 24"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></symbol>
  <symbol id="i-ArrowLeft" viewBox="0 0 24 24"><path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path></symbol>
  <symbol id="i-ArrowUpRight" viewBox="0 0 24 24"><path d="M7 7h10v10"></path><path d="M7 17 17 7"></path></symbol>
  <symbol id="i-ChevronLeft" viewBox="0 0 24 24"><path d="m15 18-6-6 6-6"></path></symbol>
  <symbol id="i-ChevronRight" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"></path></symbol>
  <symbol id="i-ChevronDown" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"></path></symbol>
  <symbol id="i-UsersRound" viewBox="0 0 24 24"><path d="M18 21a8 8 0 0 0-16 0"></path><circle cx="10" cy="8" r="5"></circle><path d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3"></path></symbol>
  <symbol id="i-Clock3" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><path d="M12 6v6h4"></path></symbol>
  <symbol id="i-MapPin" viewBox="0 0 24 24"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"></path><circle cx="12" cy="10" r="3"></circle></symbol>
  <symbol id="i-Route" viewBox="0 0 24 24"><circle cx="6" cy="19" r="3"></circle><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"></path><circle cx="18" cy="5" r="3"></circle></symbol>
  <symbol id="i-PackageCheck" viewBox="0 0 24 24"><path d="M12 22V12"></path><path d="m16 17 2 2 4-4"></path><path d="M21 11.127V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l1.32-.753"></path><path d="M3.29 7 12 12l8.71-5"></path><path d="m7.5 4.27 8.997 5.148"></path></symbol>
  <symbol id="i-ShieldCheck" viewBox="0 0 24 24"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path><path d="m9 12 2 2 4-4"></path></symbol>
  <symbol id="i-Mail" viewBox="0 0 24 24"><path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"></path><rect x="2" y="4" width="20" height="16" rx="2"></rect></symbol>
  <symbol id="i-Store" viewBox="0 0 24 24"><path d="M15 21v-5a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v5"></path><path d="M17.774 10.31a1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.451 0 1.12 1.12 0 0 0-1.548 0 2.5 2.5 0 0 1-3.452 0 1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.77-3.248l2.889-4.184A2 2 0 0 1 7 2h10a2 2 0 0 1 1.653.873l2.895 4.192a2.5 2.5 0 0 1-3.774 3.244"></path><path d="M4 10.95V19a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8.05"></path></symbol>
  <symbol id="i-FileText" viewBox="0 0 24 24"><path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"></path><path d="M14 2v5a1 1 0 0 0 1 1h5"></path><path d="M10 9H8"></path><path d="M16 13H8"></path><path d="M16 17H8"></path></symbol>
  <symbol id="i-Hospital" viewBox="0 0 24 24"><path d="M12 7v4"></path><path d="M14 21v-3a2 2 0 0 0-4 0v3"></path><path d="M14 9h-4"></path><path d="M18 11h2a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2h2"></path><path d="M18 21V5a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16"></path></symbol>
  <symbol id="i-Shirt" viewBox="0 0 24 24"><path d="M20.38 3.46 16 2a4 4 0 0 1-8 0L3.62 3.46a2 2 0 0 0-1.34 2.23l.58 3.47a1 1 0 0 0 .99.84H6v10c0 1.1.9 2 2 2h8a2 2 0 0 0 2-2V10h2.15a1 1 0 0 0 .99-.84l.58-3.47a2 2 0 0 0-1.34-2.23z"></path></symbol>
  <symbol id="i-Ruler" viewBox="0 0 24 24"><path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"></path><path d="m14.5 12.5 2-2"></path><path d="m11.5 9.5 2-2"></path><path d="m8.5 6.5 2-2"></path><path d="m17.5 15.5 2-2"></path></symbol>
  <symbol id="i-Eye" viewBox="0 0 24 24"><path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"></path><circle cx="12" cy="12" r="3"></circle></symbol>
  <symbol id="i-Send" viewBox="0 0 24 24"><path d="M14.536 21.686a.5.5 0 0 0 .937-.024l6.5-19a.496.496 0 0 0-.635-.635l-19 6.5a.5.5 0 0 0-.024.937l7.93 3.18a2 2 0 0 1 1.112 1.11z"></path><path d="m21.854 2.147-10.94 10.939"></path></symbol>
  <symbol id="i-CircleHelp" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><path d="M12 17h.01"></path></symbol>
  <symbol id="i-CircleCheck" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><path d="m9 12 2 2 4-4"></path></symbol>
  <symbol id="i-MapPinned" viewBox="0 0 24 24"><path d="M18 8c0 3.613-3.869 7.429-5.393 8.795a1 1 0 0 1-1.214 0C9.87 15.429 6 11.613 6 8a6 6 0 0 1 12 0"></path><circle cx="12" cy="8" r="2"></circle><path d="M8.714 14h-3.71a1 1 0 0 0-.948.683l-2.004 6A1 1 0 0 0 3 22h18a1 1 0 0 0 .948-1.316l-2-6a1 1 0 0 0-.949-.684h-3.712"></path></symbol>
  <symbol id="i-CalendarDays" viewBox="0 0 24 24"><path d="M8 2v3"></path><path d="M16 2v3"></path><rect x="3" y="3" width="18" height="18" rx="2"></rect><path d="M3 9h18"></path><path d="M8 13h.01"></path><path d="M12 13h.01"></path><path d="M16 13h.01"></path><path d="M8 17h.01"></path><path d="M12 17h.01"></path><path d="M16 17h.01"></path></symbol>
  <symbol id="i-Package" viewBox="0 0 24 24"><path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"></path><path d="M12 22V12"></path><polyline points="3.29 7 12 12 20.71 7"></polyline><path d="m7.5 4.27 9 5.15"></path></symbol>
  <symbol id="i-ExternalLink" viewBox="0 0 24 24"><path d="M15 3h6v6"></path><path d="M10 14 21 3"></path><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path></symbol>
  <symbol id="i-Instagram" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor" stroke="none"/></symbol>
  <symbol id="i-WhatsApp" viewBox="0 0 24 24"><path d="M4 16.8A9.6 9.6 0 1 1 7.4 20L2.5 21.5Z"/><path fill="currentColor" stroke="none" d="M8.25 6.85c.27-.08.8-.08 1.06.01.25.09.37.32.47.56l1.03 2.41c.12.29.05.49-.17.76l-.81.94c-.15.18-.12.37-.01.56.9 1.49 1.99 2.48 3.51 3.08.18.08.36.06.49-.1l1.11-1.36c.21-.26.37-.29.65-.16l2.42 1.13c.26.13.36.23.34.51-.04.99-.52 1.83-1.39 2.26-.9.45-1.79.51-3.29-.02-3.21-1.15-5.46-3.55-6.6-5.95-.94-1.97-.22-3.75 1.19-4.63Z"/></symbol>
  </svg>
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
  <header class="mast">
    <div class="container nav">
      <a class="brand" href="/" data-page="inicio" aria-label="COOPEX Entregas · Início">
        <img src="/static/img/coopex-logo-320.png" width="320" height="103" alt="COOPEX Entregas" fetchpriority="high">
      </a>
      <nav id="mainNavigation" aria-label="Menu principal">
        {% for key, label in menu %}
        <a href="/{{ '' if key == 'inicio' else key }}" data-page="{{ key }}"{% if pagina == key %} aria-current="page"{% endif %}>{{ label }}</a>
        {% endfor %}
      </nav>
      <a class="customer-access btn" href="{{ client }}" data-customer>{{ icon('UserRound') }}Área do Cliente</a>
      <div class="client-tools">
        <button type="button" class="text-link" id="back-to-site">{{ icon('ArrowLeft') }}Voltar ao site</button>
        <a class="text-link" href="{{ client }}" target="_blank" rel="noopener" aria-label="Abrir Área do Cliente em nova aba" title="Abrir em nova aba"><span>Abrir em nova aba</span> {{ icon('ExternalLink') }}</a>
      </div>
      <button type="button" class="menu-btn" aria-controls="mainNavigation" aria-expanded="false" aria-label="Abrir menu">{{ icon('Menu') }}{{ icon('X') }}</button>
    </div>
  </header>
  <main id="conteudo" tabindex="-1">
    {% with messages = get_flashed_messages(with_categories=true) %}
      {% if messages %}<div class="container site-flashes" role="status">
        {% for cat, msg in messages %}<div class="flash {{ cat }}">{{ msg }}</div>{% endfor %}
      </div>{% endif %}
    {% endwith %}

    <section {{ page('inicio') }}>
      <div class="hero{% if not cfg.imagem_destaque %} no-photo{% endif %}">
        {% if cfg.imagem_destaque %}
        <div class="hero-scene">
          <img class="hero-bg" src="{{ arquivo_url(cfg.imagem_destaque) }}" alt="COOPEX Entregas em Natal, RN"
               {% if cfg.imagem_destaque_pos and cfg.imagem_destaque_pos != 'center' %}style="object-position:{{ cfg.imagem_destaque_pos }}"{% endif %}
               {% if pagina == 'inicio' %}fetchpriority="high"{% else %}loading="lazy"{% endif %} decoding="async">
        </div>
        {% endif %}
        <div class="container">
          <div class="hero-copy">
            <span class="eyebrow">Cooperativa desde 2002</span>
            {% if cfg.titulo_principal|trim == 'COOPEX – Cooperativa de Entregas, Motoboy e Delivery em Natal/RN' or not cfg.titulo_principal %}
              <h1>Entregas rápidas<br><em>em Natal e região.</em></h1>
            {% else %}<h1 class="custom-title">{{ cfg.titulo_principal }}</h1>{% endif %}
            {% if cfg.subtitulo_principal|trim == 'Desde 2002, a COOPEX oferece soluções de motofrete, entregas rápidas, delivery, coletas e logística empresarial em Natal e Grande Natal. Atendimento a empresas e pessoas físicas com cooperados profissionais, fardados e suporte operacional.' %}
            <p>Da coleta de documentos ao delivery do seu negócio, conte com os motofretistas da COOPEX.</p>
            {% else %}<p>{{ cfg.subtitulo_principal }}</p>{% endif %}
            <div class="actions">
              <a class="btn primary" href="{{ client }}" data-customer>Solicitar entrega {{ icon('ArrowRight') }}</a>
              <a class="btn secondary" target="_blank" rel="noopener" href="{{ wa }}">{{ icon('WhatsApp') }}<span><span class="wa-intro">Falar no </span>WhatsApp</span></a>
            </div>
          </div>
        </div>
      </div>
      <div class="trust">
        <div class="container trust-row">
          <a href="/sobre" data-page="sobre">
            <img src="/static/selo.png" width="54" height="54" alt="Selo de Utilidade Pública de Natal">
            <div><strong>Utilidade Pública</strong><span>Primeira cooperativa de motofretistas com o título em Natal.</span></div>
          </a>
          <a href="/sobre" data-page="sobre">
            {{ icon('UsersRound') }}
            <div><strong>{{ total_cooperados or "Nossos" }} cooperados</strong><span>Profissionais uniformizados e identificados em cada entrega.</span></div>
          </a>
          <button type="button" data-contact-dialog="cx-contact-region" aria-haspopup="dialog">
            {{ icon('MapPinned') }}
            <span class="region-text"><strong>Todo o Rio Grande do Norte {{ icon('ArrowUpRight') }}</strong><span>Consulte a área de atendimento e as condições para sua rota.</span></span>
          </button>
        </div>
      </div>
      <section id="avaliacoesGoogle" class="home-reviews" aria-label="Avaliações dos clientes no Google">
        <div class="container review-layout">
          <div class="review-heading">
            <h2><svg viewBox="0 0 48 48" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path fill="#4285F4" d="M43.61 24.46c0-1.38-.12-2.7-.35-3.98H24v7.54h11.02a9.42 9.42 0 0 1-4.08 6.18v5.14h6.61c3.87-3.57 6.06-8.83 6.06-14.88Z"/><path fill="#34A853" d="M24 44c5.51 0 10.13-1.83 13.51-4.96l-6.61-5.14c-1.83 1.23-4.17 1.97-6.9 1.97-5.33 0-9.85-3.6-11.47-8.45H5.71v5.3A20.4 20.4 0 0 0 24 44Z"/><path fill="#FBBC05" d="M12.53 27.42a12.16 12.16 0 0 1 0-7.84v-5.3H5.71a20 20 0 0 0 0 18.44l6.82-5.3Z"/><path fill="#EA4335" d="M24 11.13c3 0 5.69 1.03 7.81 3.06l5.86-5.86C34.11 5.02 29.49 3 24 3A20.4 20.4 0 0 0 5.71 14.28l6.82 5.3C14.15 14.73 18.67 11.13 24 11.13Z"/></svg> Avaliações no Google</h2>
            {% if google_average %}
              <div class="score-line">
                <b>{{ ("%.1f"|format(google_average|float)).replace('.', ',') }}</b>
                <div>
                  <div class="stars" role="img" aria-label="{{ google_average }} de 5 estrelas"><span>★★★★★</span><span style="width:{{ [100,[0,google_average|float * 20]|max]|min }}%">★★★★★</span></div>
                  <small>{{ google_total }} avaliações</small>
                </div>
              </div>
            {% endif %}
            <a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener noreferrer">Ver no Google {{ icon('ArrowUpRight') }}</a>
          </div>
          {% if avaliacoes %}
          <div class="review-track track" id="reviews" role="region" tabindex="0" aria-label="Depoimentos, deslize para ver mais">
            {% for a in avaliacoes[:6] %}
            <article class="review">
              <header>
                <span class="avatar"><span aria-hidden="true">{{ a.nome[:1].upper() }}</span>{% if a.foto and a.foto.startswith('https://') %}<img src="{{ a.foto }}" alt="" referrerpolicy="no-referrer" loading="lazy" decoding="async" onerror="this.remove()">{% endif %}</span>
                <div><strong title="{{ a.nome }}">{{ a.nome }}</strong><small>{{ a.data_avaliacao or 'Avaliação do Google' }}</small></div>
                <svg viewBox="0 0 48 48" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path fill="#4285F4" d="M43.61 24.46c0-1.38-.12-2.7-.35-3.98H24v7.54h11.02a9.42 9.42 0 0 1-4.08 6.18v5.14h6.61c3.87-3.57 6.06-8.83 6.06-14.88Z"/><path fill="#34A853" d="M24 44c5.51 0 10.13-1.83 13.51-4.96l-6.61-5.14c-1.83 1.23-4.17 1.97-6.9 1.97-5.33 0-9.85-3.6-11.47-8.45H5.71v5.3A20.4 20.4 0 0 0 24 44Z"/><path fill="#FBBC05" d="M12.53 27.42a12.16 12.16 0 0 1 0-7.84v-5.3H5.71a20 20 0 0 0 0 18.44l6.82-5.3Z"/><path fill="#EA4335" d="M24 11.13c3 0 5.69 1.03 7.81 3.06l5.86-5.86C34.11 5.02 29.49 3 24 3A20.4 20.4 0 0 0 5.71 14.28l6.82 5.3C14.15 14.73 18.67 11.13 24 11.13Z"/></svg>
              </header>
              <div class="stars" role="img" aria-label="{{ a.nota }} de 5 estrelas"><span>★★★★★</span><span style="width:{{ a.nota * 20 }}%">★★★★★</span></div>
              {% set original = (a.comentario or '').split('(Translated by Google)',1)[0].split('(Traduzido pelo Google)',1)[0].strip() %}
              <p>{{ original or 'Avaliação sem comentário.' }}</p>
              <button class="more text-link" type="button" hidden aria-haspopup="dialog">Ler mais</button>
            </article>
            {% endfor %}
          </div>
          {{ arrows('reviews','Avaliação') }}
          {% endif %}
        </div>
      </section>
      {% if parceiros %}
      <section class="home-partners container" aria-labelledby="partners-title">
        <div class="heading-row">
          <h2 id="partners-title">Empresas parceiras</h2>
          <button type="button" class="text-link" data-open="allPartners" aria-haspopup="dialog">Todos os parceiros {{ icon('ArrowUpRight') }}</button>
          {{ arrows('partners','Parceiro') }}
        </div>
        <div class="partner-track track" id="partners" tabindex="0" role="region" aria-label="Empresas parceiras, deslize para ver mais">
          {% for p in parceiros %}{{ partner(p) }}{% endfor %}
        </div>
      </section>
      {% endif %}
    </section>

    <section {{ page('sobre') }}>
      <div class="container inner">
        <div class="story">
          <div>
            <span class="eyebrow">Sobre a COOPEX</span>
            <h1>Uma cooperativa que <em>nasceu em Natal.</em></h1>
            {% set paragraphs = cfg.texto_sobre.splitlines()|map('trim')|select|list %}
            {% set intro = paragraphs[1:3] if paragraphs and paragraphs[0].startswith('COOPEX – Cooperativa') else paragraphs[:2] %}
            {% for text in intro %}<p>{{ text }}</p>{% endfor %}
            {% if paragraphs %}<button type="button" class="text-link" data-open="historiaCompleta" aria-haspopup="dialog">Ler história completa {{ icon('ArrowRight') }}</button>{% endif %}
          </div>
          {{ photo(cfg.imagem_equipe or cfg.imagem_destaque, cfg.imagem_equipe_pos if cfg.imagem_equipe else '87% center', 'COOPEX Entregas em Natal') }}
        </div>
        <aside class="milestones">
          <div><strong>2002</strong><span>Ano de fundação</span></div>
          <div><strong>{{ total_cooperados or "Equipe" }}</strong><span>Motofretistas cooperados</span></div>
          <div><img src="/static/selo.png" alt=""><div><strong>Utilidade Pública</strong><span>Reconhecimento em Natal, RN</span></div></div>
        </aside>
        <div class="columns">
          {% for symbol, heading, text in [('Shirt','Fardamento',cfg.fardamento_info),('Clock3','Horário de atendimento',cfg.horario_atendimento),('UsersRound','Quadro social',cfg.quadro_social)] %}
          <article>{{ icon(symbol) }}<h2>{{ heading }}</h2>
            {% for line in text.splitlines() if line.strip() %}<p>{{ line }}</p>{% endfor %}
          </article>
          {% endfor %}
        </div>
      </div>
    </section>

    <section {{ page('servicos') }}>
      <div class="container inner">
        <div class="intro">
          <div><span class="eyebrow">Nossos serviços</span><h1>Entregas e coletas <em>sob medida.</em></h1></div>
          <p>Peça uma entrega avulsa ou monte uma operação para o seu negócio em Natal e no Rio Grande do Norte.</p>
        </div>
        {{ photo(cfg.imagem_servicos, cfg.imagem_servicos_pos, 'Serviços de entrega da COOPEX') }}
        <div class="services">
          <article>
            {{ icon('Store') }}
            <h2>Delivery para estabelecimentos</h2>
            <p>Restaurantes, pizzarias, hamburguerias e farmácias. Apoio aos pedidos próprios, horários de pico e operação recorrente.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Entregas de refeições, lanches, medicamentos e pedidos do comércio.</li><li>Apoio em horários de maior movimento, conforme a escala contratada.</li></ul>
            </details>
          </article>
          <article>
            {{ icon('CalendarDays') }}
            <h2>Entregador fixo</h2>
            <p>Profissionais escalados conforme a demanda do estabelecimento. Turnos, horários e dimensionamento definidos em proposta comercial.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Atendimento por turnos ou horário comercial.</li><li>Organização de escalas e suporte da Supervisão, conforme o contrato.</li></ul>
            </details>
          </article>
          <article>
            {{ icon('PackageCheck') }}
            <h2>Coletas e entregas avulsas</h2>
            <p>Documentos, pequenas encomendas e compras para empresas e pessoas físicas. Informe os endereços e consulte o valor antes de solicitar.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Retirada e entrega de pequenos volumes sob demanda.</li><li>Consulta de preço, pagamento e acompanhamento pela Área do Cliente.</li></ul>
            </details>
          </article>
          <article>
            {{ icon('FileText') }}
            <h2>Serviço Office</h2>
            <p>Escritórios, cartórios, bancos e empresas. Malotes, documentos, protocolos e deslocamentos entre unidades.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Documentos, malotes, cartórios e serviços externos.</li><li>Coletas e entregas entre empresas, clientes e fornecedores.</li></ul>
            </details>
          </article>
          <article>
            {{ icon('Hospital') }}
            <h2>Hospitais e laboratórios</h2>
            <p>Coletas programadas e apoio à logística de saúde. Atendimento conforme requisitos técnicos, legais e condições do contrato.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Atendimento a hospitais, clínicas e laboratórios.</li><li>Rotas de coleta conforme os requisitos de acondicionamento e transporte.</li></ul>
            </details>
          </article>
          <article>
            {{ icon('Route') }}
            <h2>Rotas e logística empresarial</h2>
            <p>Coletas e distribuição entre unidades, clientes e fornecedores. Planejamento de rotas, horários e volumes compatíveis com a motocicleta.</p>
            <details><summary>Detalhes do serviço {{ icon('ChevronDown') }}</summary>
              <ul><li>Coletas recorrentes e distribuição entre unidades.</li><li>Planejamento de horários e itinerários conforme a demanda.</li></ul>
            </details>
          </article>
        </div>
        <div class="callout">
          <div><h2>Solicite, confirme e acompanhe.</h2><p>Consulte o valor da entrega ou fale com a equipe sobre entregadores fixos.</p></div>
          <div class="actions">
            <a class="btn primary" href="{{ client }}" data-customer>Solicitar entrega {{ icon('ArrowRight') }}</a>
            <a class="btn secondary" href="/contato" data-page="contato">Proposta comercial</a>
          </div>
        </div>
      </div>
    </section>

    <section {{ page('anuncie') }}>
      <div class="container inner">
        <div class="intro">
          <div><span class="eyebrow">Publicidade nos baús</span><h1>{{ cfg.anuncio_titulo }}</h1></div>
          <p>{{ cfg.anuncio_texto }}</p>
        </div>
        <div class="ad-photos">
          {% for image, label in [(cfg.anuncio_bau_frente,'Lateral esquerda do baú'), (cfg.anuncio_bau_lado,'Traseira do baú'), (cfg.anuncio_bau_traseira,'Lateral direita do baú')] %}
          <figure>
            {% if image %}<img src="{{ arquivo_url(image) }}" loading="lazy" alt="{{ label }}">{% else %}{{ icon('Package') }}{% endif %}
            <figcaption>{{ label }}</figcaption>
          </figure>
          {% endfor %}
        </div>
        <div class="columns">
          {% for symbol, heading, text in [('Ruler','Dimensões do adesivo',cfg.anuncio_dimensoes),('Eye','Pontos de contato mensais',cfg.anuncio_pontos_mensais),('Route','Área de circulação',cfg.anuncio_abrangencia)] %}
          <article>{{ icon(symbol) }}<h2>{{ heading }}</h2>
            {% for line in text.splitlines() if line.strip() %}<p>{{ line }}</p>{% endfor %}
          </article>
          {% endfor %}
        </div>
        <div class="callout">
          <div><h2>Coloque sua marca em movimento.</h2><p>Consulte os espaços disponíveis nos baús dos cooperados.</p></div>
          <a class="btn primary" href="/anunciar-marca" target="_blank" rel="noopener">{{ icon('WhatsApp') }}Quero anunciar minha marca</a>
        </div>
      </div>
    </section>

    <section {{ page('trabalhe') }}>
      <div class="container inner split">
        <div class="work-info">
          <span class="eyebrow">Trabalhe conosco</span>
          <h1>Faça parte <em>da COOPEX.</em></h1>
          <p>Para enviar seu currículo, confira os requisitos de cadastro.</p>
          <ul class="requirements">
            <li>{{ icon('CircleCheck') }}Ter 21 anos ou mais.</li>
            <li>{{ icon('CircleCheck') }}Ter CNH definitiva há pelo menos dois anos. Permissões para dirigir não são aceitas.</li>
            <li>{{ icon('CircleCheck') }}Ter a observação de atividade remunerada (EAR) na CNH.</li>
          </ul>
          <div class="box-info">
            {% if cfg.foto_bau %}<img src="{{ arquivo_url(cfg.foto_bau) }}" loading="lazy" alt="Baú recomendado pela COOPEX">{% endif %}
            <div><h2>Baú recomendado</h2>
              <p>Fibra branca de 95 litros, conforme o padrão da COOPEX.</p>
              <p>{{ cfg.bau_dimensoes }}</p><p>{{ cfg.bau_cor }}</p>
            </div>
          </div>
          <details class="docs" open>
            <summary>Documentos para a entrevista {{ icon('ChevronDown') }}</summary>
            <ul>
              {% for doc in cfg.documentos_entrevista.replace(';', '\n').splitlines() if doc.strip() %}
              <li>{{ doc.strip()|replace('apartir','a partir')|replace('125CC','125 cc')|replace('( não','(não') }}</li>
              {% endfor %}
            </ul>
          </details>
        </div>
        <form class="work-form" method="post" enctype="multipart/form-data" action="{{ url_for('enviar_curriculo') }}">
        <h2>Cadastro do candidato</h2>
        <label>Nome completo
        <input name="nome_completo" required autocomplete="name">
        </label>
        <div class="candidate-identity"><label>CPF<input name="cpf" required inputmode="numeric" autocomplete="off" maxlength="14" placeholder="000.000.000-00"></label>
        <label>Telefone / WhatsApp<input name="telefone" type="tel" required autocomplete="tel" maxlength="20" placeholder="(84) 99999-9999"></label></div>
        <div class="candidate-identity"><label>Data de nascimento
        <input name="data_nascimento" type="date" required>
        </label>
        <label>Grau de escolaridade
        <select name="escolaridade" required>
        <option value="">Selecione</option>
        <option>Ensino fundamental incompleto</option>
        <option>Ensino fundamental completo</option>
        <option>Ensino médio incompleto</option>
        <option>Ensino médio completo</option>
        <option>Ensino superior incompleto</option>
        <option>Ensino superior completo</option>
        </select>
        </label></div>
        <label>E-mail
        <input name="email" type="email" required autocomplete="email">
        </label>
        <label>Currículo (até 4 MB)
        <input name="curriculo" type="file" accept=".pdf,.doc,.docx,image/*" required>
        </label>
        <label class="check-line">
        <input name="atividade_remunerada" type="checkbox" required>
        <span>Confirmo que possuo atividade remunerada na CNH.</span>
        </label>
        <button class="btn primary full" type="submit">Enviar currículo {{ icon('ArrowRight') }}</button>
        <small class="form-note">Arquivo de até 4 MB. Envie uma única vez. Você poderá renovar sua candidatura após seis meses.</small>
        </form>
      </div>
    </section>

    <section {{ page('contato') }}>
      <div class="container inner">
        <div class="split">
          <div class="contact-info">
            <span class="eyebrow">Contato</span>
            <h1>Fale com a <em>COOPEX.</em></h1>
            <div class="contact-list">
              <a href="{{ wa }}" target="_blank" rel="noopener">{{ icon('WhatsApp') }}<div><strong>WhatsApp</strong>{{ cfg.telefone }}</div>{{ icon('ArrowUpRight') }}</a>
              <a href="{{ instagram }}" target="_blank" rel="noopener">{{ icon('Instagram') }}<div><strong>Instagram</strong>@{{ cfg.instagram|replace('@','') }}</div>{{ icon('ArrowUpRight') }}</a>
              <a href="mailto:{{ cfg.email }}">{{ icon('Mail') }}<div><strong>E-mail</strong>{{ cfg.email }}</div>{{ icon('ArrowUpRight') }}</a>
              <a href="https://www.google.com/maps/search/?api=1&amp;query={{ cfg.endereco|urlencode }}" target="_blank" rel="noopener">{{ icon('MapPin') }}<div><strong>Endereço</strong>{{ cfg.endereco }}</div>{{ icon('ArrowUpRight') }}</a>
            </div>
            <div class="commercial">
              <h2>Atendimento comercial</h2>
              <p>Solicite uma proposta para entregadores fixos, coletas e operações personalizadas.</p>
              <a class="btn primary" href="{{ wa }}?text=Ol%C3%A1%2C%20gostaria%20de%20solicitar%20uma%20proposta%20comercial%20da%20COOPEX." target="_blank" rel="noopener">{{ icon('WhatsApp') }}Solicitar proposta comercial</a>
            </div>
          </div>
        <form id="site-contact-form" class="contato-card contact-message" action="/contato/enviar" method="post">
        <h2>Envie uma mensagem</h2>
        <div class="contact-fields">
        <label class="contact-full">Nome completo<input name="nome" required maxlength="120" autocomplete="name"></label>
        <label>E-mail<input name="email" type="email" required maxlength="250" autocomplete="email"></label>
        <label>Telefone / WhatsApp<input name="telefone" type="tel" maxlength="30" placeholder="Opcional" autocomplete="tel"></label>
        <fieldset class="contact-topics contact-full"><legend>Qual o motivo do contato?</legend><div class="topic-options"><label><input type="radio" name="assunto" value="Elogio" required><span>Elogio</span></label><label><input type="radio" name="assunto" value="Reclamação"><span>Reclamação</span></label><label><input type="radio" name="assunto" value="Sugestão"><span>Sugestão</span></label><label><input type="radio" name="assunto" value="Dúvida"><span>Dúvida</span></label><label><input type="radio" name="assunto" value="Outros assuntos"><span>Outros assuntos</span></label></div></fieldset>
        <label class="contact-full">Mensagem<textarea name="mensagem" required minlength="5" maxlength="4000" rows="3"></textarea></label>
        </div><div hidden aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"><input name="cx_inicio" type="hidden" value=""></div>
        <button class="btn primary full" type="submit">Enviar mensagem {{ icon('Send') }}</button>
        <p id="site-contact-feedback" role="status" aria-live="polite"></p>
        </form>
        </div>
        <div class="support">
          {% for sym, name, dialog in [('Clock3','Horários de atendimento','cx-contact-hours'),('CircleHelp','Central de ajuda','cx-contact-help'),('MapPinned','Região de atendimento','cx-contact-region'),('PackageCheck','Acompanhe sua entrega','')] %}
          <button type="button" {% if dialog %}data-contact-dialog="{{ dialog }}" aria-haspopup="dialog"{% else %}id="cx-contact-track" data-customer{% endif %}>
            {{ icon(sym) }}{{ name }}{{ icon('ChevronRight') }}
          </button>
          {% endfor %}
        </div>
        <div class="location">
          {{ photo(cfg.imagem_sede, cfg.imagem_sede_pos, 'Sede da COOPEX') }}
          <iframe title="Mapa da COOPEX" src="{{ cfg.mapa_embed_url }}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>
      </div>
    </section>
    <section id="cliente-integrado" class="page-section customer-page" hidden aria-label="Área do Cliente">
      <iframe id="customer-embed-frame" title="Área do Cliente COOPEX — cadastro, login e pedidos" data-src="{{ client }}" allow="geolocation; clipboard-write" referrerpolicy="strict-origin-when-cross-origin"></iframe>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-row">
        <div class="footer-company">
          <a data-page="inicio" href="/" class="footer-name">COOPEX <span>Entregas</span></a>
          <p>Cooperativa de motofretistas<br> de Natal e região desde 2002.</p>
        </div>
        <nav class="footer-nav" aria-label="Links do rodapé">
          <a href="/servicos" data-page="servicos">Serviços</a>
          <a href="/trabalhe" data-page="trabalhe">Trabalhe conosco</a>
          <a href="/contato" data-page="contato">Contato</a>
        </nav>
        <div class="footer-contact">
          <a href="{{ wa }}" target="_blank" rel="noopener">{{ icon('WhatsApp') }}{{ cfg.telefone }}</a>
          <a href="{{ instagram }}" target="_blank" rel="noopener">{{ icon('Instagram') }}@{{ cfg.instagram|replace('@','') }}</a>
          <a href="mailto:{{ cfg.email }}">{{ icon('Mail') }}{{ cfg.email }}</a>
        </div>
        <a class="somos-wrap" href="https://www.somos.coop.br/" target="_blank" rel="noopener noreferrer" aria-label="Visitar o site SomosCoop">
          <span class="coop-caption"><strong>SomosCoop</strong></span>
          <img class="seasonal-mascot" src="/static/img/somos-coop-3d.png" alt="" decoding="async" loading="lazy">
        </a>
      </div>
      <div class="footer-app" aria-label="Aplicativo COOPEX Clientes">
        <div class="fa-txt"><strong>Peça pelo app</strong>
        <span>Já disponível para Android. Para iPhone, em breve.</span></div>
        <div class="fa-acoes">
          <a class="fa-loja" href="https://play.google.com/store/apps/details?id=com.coopex.cliente" target="_blank" rel="noopener" aria-label="Baixar o aplicativo COOPEX Clientes na Google Play">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#00d2ff" d="M3.6 2.3 13.7 12 3.6 21.7c-.4-.3-.6-.9-.6-1.7V4c0-.8.2-1.4.6-1.7z"/><path fill="#ffe900" d="m17.4 8.3-3.7 3.7L3.6 2.3c.3-.3.9-.3 1.6.1l12.2 5.9z"/><path fill="#ff3a44" d="M17.4 15.7 5.2 21.6c-.7.4-1.3.4-1.6.1l10.1-9.7 3.7 3.7z"/><path fill="#00f076" d="m21.2 10.6-3.8-2.3-3.7 3.7 3.7 3.7 3.8-2.3c1.1-.7 1.1-2.1 0-2.8z"/></svg>
            <span><small>Baixar agora na</small><b>Google Play</b></span></a>
          <button type="button" class="fa-loja" data-cfa-apple aria-label="Aplicativo para iPhone em breve na App Store">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M17.05 12.54c0-2.4 1.96-3.55 2.05-3.6-1.12-1.64-2.86-1.86-3.48-1.89-1.48-.15-2.89.87-3.64.87-.75 0-1.9-.85-3.13-.83-1.61.02-3.1.94-3.93 2.38-1.68 2.9-.43 7.2 1.2 9.57.8 1.15 1.75 2.45 3 2.4 1.2-.05 1.66-.78 3.12-.78s1.87.78 3.14.76c1.3-.02 2.12-1.18 2.91-2.35.92-1.34 1.3-2.64 1.32-2.7-.03-.02-2.53-.98-2.56-3.83zM14.65 5.4c.66-.8 1.1-1.91.98-3.02-.95.04-2.1.63-2.78 1.43-.61.7-1.14 1.83-1-2.91 1.06.08 2.14-.68 2.8-1.5z"/></svg>
            <span><small>Em breve na</small><b>App Store</b></span></button>
          <button type="button" class="fa-avisar" data-cfa-avisar>Quero ser avisado</button>
        </div>
      </div>
      <div class="footer-legal">
        <span>© {{ ano }} COOPEX Entregas · Todos os direitos reservados</span>
        <a href="{{ url_for('politica_privacidade') }}">{{ icon('ShieldCheck') }}Política de Privacidade e Segurança</a>
      </div>
    </div>
  </footer>


  <dialog id="historiaCompleta" aria-label="História completa da COOPEX">
    <div class="dialog-head"><h2>História da COOPEX</h2><button type="button" data-close aria-label="Fechar">{{ icon('X') }}</button></div>
    {% for line in paragraphs %}<p>{{ line }}</p>{% endfor %}
  </dialog>
  <dialog id="allPartners" aria-label="Empresas parceiras">
    <div class="dialog-head"><h2>Empresas parceiras</h2><button type="button" data-close aria-label="Fechar">{{ icon('X') }}</button></div>
    <div class="partner-grid">{% for p in parceiros %}{{ partner(p, true) }}{% endfor %}</div>
  </dialog>
  <dialog id="cxg-review-dialog" aria-labelledby="review-name">
    <div class="dialog-head"><h2 id="review-name"></h2><button type="button" data-close aria-label="Fechar">{{ icon('X') }}</button></div>
    <div class="review-stars"></div><p></p><small></small>
  </dialog>
  <dialog id="modalSolicitacao" aria-label="Solicitação de entrega">
    <div class="dialog-head">
      <a class="text-link" href="{{ cfg.link_solicitar_entrega }}" target="_blank" rel="noopener">Abrir em nova aba {{ icon('ArrowUpRight') }}</a>
      <button type="button" data-close aria-label="Fechar">{{ icon('X') }}</button>
    </div>
    <iframe id="iframeSolicitacao" data-src="{{ cfg.link_solicitar_entrega }}" title="Solicitar entrega COOPEX"></iframe>
  </dialog>
<dialog id="cx-contact-hours" class="cx-contact-dialog" aria-labelledby="cx-hours-title"><div class="cx-contact-dialog-head"><h2 id="cx-hours-title">Horários de atendimento</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">{{ icon('X') }}</button></div><p>{{ cfg.horario_atendimento }}</p><p>Para confirmar atendimento aos domingos e feriados, fale com nossa equipe pelo WhatsApp.</p><a class="btn primary full" href="{{ wa }}" target="_blank" rel="noopener">Consultar atendimento</a></dialog>
<dialog id="cx-contact-help" class="cx-contact-dialog" aria-labelledby="cx-help-title"><div class="cx-contact-dialog-head"><h2 id="cx-help-title">Central de ajuda</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">{{ icon('X') }}</button></div>
  <details><summary>Como solicitar uma entrega?</summary><p>Entre na Área do Cliente, informe os endereços de coleta e entrega e consulte o valor antes de confirmar.</p></details>
  <details><summary>Como acompanhar meu pedido?</summary><p>Acesse a Área do Cliente e consulte o histórico de pedidos e o acompanhamento disponível.</p></details>
  <details><summary>Como pagar pela entrega?</summary><p>As opções de pagamento disponíveis são apresentadas na solicitação do pedido.</p></details>
  <details><summary>Como contratar um entregador fixo?</summary><p>Use o botão Solicitar proposta comercial na página de contato para conversar com nossa equipe.</p></details><button type="button" class="btn primary full cx-go-customer">Acessar Área do Cliente</button></dialog>
<dialog id="cx-contact-region" class="cx-contact-dialog" aria-labelledby="cx-region-title"><div class="cx-contact-dialog-head"><h2 id="cx-region-title">Região de atendimento</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">{{ icon('X') }}</button></div><p>Atendemos todo o Rio Grande do Norte. As entregas em Natal, Grande Natal e destinos a até 200 km de Natal fazem parte da nossa operação habitual. Para distâncias maiores, consulte nossa equipe e solicite uma cotação.</p><div id="cx-region-map" role="region" aria-label="Limite estadual da região atendida"></div><p id="cx-region-status" role="status">Carregando limite estadual…</p><div class="cx-region-legend"><span></span> Todo o RN atendido · limite estadual IBGE</div><button type="button" class="btn primary full cx-go-customer">Consultar valor da entrega</button></dialog>
</body>
</html>
'''

CLIENT_HEADER = '''<header class="mast client-header"><div class="container nav">
  <a href="/" class="brand"><img src="/static/img/coopex-logo-320.png" width="320" height="103" alt="COOPEX Entregas"></a>
  <strong>Área do Cliente</strong>
  <a class="text-link" href="/">← Voltar ao site</a>
<a class="text-link" href="https://www.financeiro.coopexentregas.com.br/cliente/" target="_blank" rel="noopener">Abrir em nova aba ↗</a></div></header>'''


def count_members(text):
    import re
    match = re.search(r"(?<![0-9])([0-9]+) +cooperados?\b", text or "", re.IGNORECASE)
    return match.group(1) if match else ""


def privacy_page(original):
    # A versão oficial dos termos permanece no template do Worker.
    header = '''<header class="mast"><div class="container nav">
  <a href="/" class="brand"><img src="/static/img/coopex-logo-320.png" width="320" height="103" alt="COOPEX Entregas"></a>
  <a class="text-link" href="/">← Voltar ao site</a>
</div></header>'''
    head, body = original.split('</head>', 1)
    head = '\n'.join(line for line in head.splitlines() if '<link rel="stylesheet"' not in line)
    head += '''
  <link rel="preload" href="/static/fonts/jakarta-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/static/institucional.css?v={{ design_version }}">
</head>'''
    body = body.replace("{{ url_for('index') }}", "/")
    return head + body.replace('<body>', '<body>' + header, 1)
