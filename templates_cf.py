# Templates embutidos no Worker para processamento pelo Flask/Jinja.
TEMPLATES = {'admin_card.html': '<!doctype html>\n'
                    '<html lang="pt-BR">\n'
                    '<head>\n'
                    '  <meta charset="utf-8">\n'
                    '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
                    '  <title>Configuração do Card Instagram - COOPEX</title>\n'
                    '  <link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}?v=20261123b">\n'
                    '\n'
                    '  <style>\n'
                    '    :root{\n'
                    '      --royal:#0047b8;\n'
                    '      --blue:#063f99;\n'
                    '      --light:#f5f9ff;\n'
                    '      --border:#dbeafe;\n'
                    '      --text:#0f172a;\n'
                    '      --muted:#64748b;\n'
                    '      --danger:#dc2626;\n'
                    '    }\n'
                    '\n'
                    '    *{box-sizing:border-box}\n'
                    '\n'
                    '    body.admin-page{\n'
                    '      margin:0;\n'
                    '      background:linear-gradient(180deg,#eef6ff,#fff);\n'
                    '      font-family:Arial,Helvetica,sans-serif;\n'
                    '      color:var(--text);\n'
                    '    }\n'
                    '\n'
                    '    .admin-top{\n'
                    '      position:sticky;\n'
                    '      top:0;\n'
                    '      z-index:10;\n'
                    '      background:#fff;\n'
                    '      border-bottom:1px solid var(--border);\n'
                    '      padding:14px 22px;\n'
                    '      display:flex;\n'
                    '      align-items:center;\n'
                    '      justify-content:space-between;\n'
                    '      gap:16px;\n'
                    '      box-shadow:0 8px 24px rgba(15,23,42,.06);\n'
                    '    }\n'
                    '\n'
                    '    .admin-top strong{\n'
                    '      display:block;\n'
                    '      color:var(--royal);\n'
                    '      font-size:20px;\n'
                    '    }\n'
                    '\n'
                    '    .admin-top span{\n'
                    '      display:block;\n'
                    '      color:var(--muted);\n'
                    '      font-size:13px;\n'
                    '      margin-top:3px;\n'
                    '    }\n'
                    '\n'
                    '    .admin-actions{\n'
                    '      display:flex;\n'
                    '      gap:8px;\n'
                    '      flex-wrap:wrap;\n'
                    '    }\n'
                    '\n'
                    '    .admin-container{\n'
                    '      max-width:1220px;\n'
                    '      margin:0 auto;\n'
                    '      padding:22px;\n'
                    '    }\n'
                    '\n'
                    '    .admin-box{\n'
                    '      background:#fff;\n'
                    '      border:1px solid var(--border);\n'
                    '      border-radius:22px;\n'
                    '      padding:20px;\n'
                    '      margin-bottom:18px;\n'
                    '      box-shadow:0 12px 35px rgba(15,23,42,.07);\n'
                    '    }\n'
                    '\n'
                    '    .admin-box h2{\n'
                    '      margin:0 0 12px;\n'
                    '      color:var(--royal);\n'
                    '    }\n'
                    '\n'
                    '    .form-grid{\n'
                    '      display:grid;\n'
                    '      grid-template-columns:repeat(2,minmax(0,1fr));\n'
                    '      gap:14px;\n'
                    '    }\n'
                    '\n'
                    '    .form-grid label,\n'
                    '    .link-form label{\n'
                    '      display:flex;\n'
                    '      flex-direction:column;\n'
                    '      gap:7px;\n'
                    '      font-weight:800;\n'
                    '      font-size:13px;\n'
                    '      color:#334155;\n'
                    '    }\n'
                    '\n'
                    '    .form-grid input,\n'
                    '    .form-grid textarea,\n'
                    '    .form-grid select,\n'
                    '    .link-form input,\n'
                    '    .link-form textarea{\n'
                    '      width:100%;\n'
                    '      border:1px solid #cbd5e1;\n'
                    '      border-radius:14px;\n'
                    '      padding:11px 12px;\n'
                    '      font-size:14px;\n'
                    '      background:#fff;\n'
                    '    }\n'
                    '\n'
                    '    .form-grid textarea{\n'
                    '      min-height:92px;\n'
                    '      resize:vertical;\n'
                    '    }\n'
                    '\n'
                    '    .full{\n'
                    '      grid-column:1/-1;\n'
                    '    }\n'
                    '\n'
                    '    .help{\n'
                    '      font-size:12px;\n'
                    '      color:var(--muted);\n'
                    '      font-weight:600;\n'
                    '      line-height:1.45;\n'
                    '    }\n'
                    '\n'
                    '    .btn{\n'
                    '      border:none;\n'
                    '      border-radius:999px;\n'
                    '      padding:10px 16px;\n'
                    '      text-decoration:none;\n'
                    '      font-weight:900;\n'
                    '      cursor:pointer;\n'
                    '      display:inline-flex;\n'
                    '      align-items:center;\n'
                    '      justify-content:center;\n'
                    '      gap:6px;\n'
                    '    }\n'
                    '\n'
                    '    .btn.primary{\n'
                    '      background:var(--royal);\n'
                    '      color:#fff;\n'
                    '    }\n'
                    '\n'
                    '    .btn.secondary{\n'
                    '      background:#eaf2ff;\n'
                    '      color:var(--royal);\n'
                    '      border:1px solid #bfdbfe;\n'
                    '    }\n'
                    '\n'
                    '    .btn.danger{\n'
                    '      background:#fee2e2;\n'
                    '      color:#991b1b;\n'
                    '    }\n'
                    '\n'
                    '    .btn.small{\n'
                    '      padding:8px 12px;\n'
                    '      font-size:13px;\n'
                    '    }\n'
                    '\n'
                    '    .flash{\n'
                    '      padding:12px 14px;\n'
                    '      border-radius:14px;\n'
                    '      margin-bottom:12px;\n'
                    '      font-weight:800;\n'
                    '    }\n'
                    '\n'
                    '    .flash.ok{\n'
                    '      background:#dcfce7;\n'
                    '      color:#166534;\n'
                    '    }\n'
                    '\n'
                    '    .flash.erro{\n'
                    '      background:#fee2e2;\n'
                    '      color:#991b1b;\n'
                    '    }\n'
                    '\n'
                    '    .preview-wrap{\n'
                    '      display:grid;\n'
                    '      grid-template-columns:390px 1fr;\n'
                    '      gap:20px;\n'
                    '      align-items:start;\n'
                    '    }\n'
                    '\n'
                    '    .phone-preview{\n'
                    '      width:360px;\n'
                    '      max-width:100%;\n'
                    '      border-radius:34px;\n'
                    '      padding:10px;\n'
                    '      background:#0f172a;\n'
                    '      box-shadow:0 24px 55px rgba(15,23,42,.25);\n'
                    '      margin:auto;\n'
                    '    }\n'
                    '\n'
                    '    .phone-screen{\n'
                    '      height:700px;\n'
                    '      border-radius:26px;\n'
                    '      overflow:hidden;\n'
                    '      background:#fff;\n'
                    '      border:4px solid #111827;\n'
                    '    }\n'
                    '\n'
                    '    .phone-screen iframe{\n'
                    '      width:100%;\n'
                    '      height:100%;\n'
                    '      border:0;\n'
                    '    }\n'
                    '\n'
                    '    .color-row{\n'
                    '      display:grid;\n'
                    '      grid-template-columns:repeat(5,minmax(0,1fr));\n'
                    '      gap:10px;\n'
                    '    }\n'
                    '\n'
                    '    .color-row input[type=color]{\n'
                    '      height:44px;\n'
                    '      padding:4px;\n'
                    '    }\n'
                    '\n'
                    '    .link-card{\n'
                    '      display:grid;\n'
                    '      grid-template-columns:70px 1fr auto;\n'
                    '      gap:12px;\n'
                    '      align-items:center;\n'
                    '      border:1px solid var(--border);\n'
                    '      border-radius:18px;\n'
                    '      padding:12px;\n'
                    '      margin-top:12px;\n'
                    '      background:#f8fbff;\n'
                    '    }\n'
                    '\n'
                    '    .thumb{\n'
                    '      width:60px;\n'
                    '      height:60px;\n'
                    '      border-radius:18px;\n'
                    '      background:#eaf2ff;\n'
                    '      display:flex;\n'
                    '      align-items:center;\n'
                    '      justify-content:center;\n'
                    '      overflow:hidden;\n'
                    '      color:var(--royal);\n'
                    '      font-weight:900;\n'
                    '    }\n'
                    '\n'
                    '    .thumb img{\n'
                    '      width:100%;\n'
                    '      height:100%;\n'
                    '      object-fit:cover;\n'
                    '    }\n'
                    '\n'
                    '    .link-form{\n'
                    '      display:grid;\n'
                    '      grid-template-columns:1.1fr 1fr 1.7fr .45fr .7fr;\n'
                    '      gap:10px;\n'
                    '      align-items:end;\n'
                    '    }\n'
                    '\n'
                    '    .check{\n'
                    '      flex-direction:row!important;\n'
                    '      align-items:center!important;\n'
                    '      gap:8px!important;\n'
                    '    }\n'
                    '\n'
                    '    .check input{\n'
                    '      width:auto!important;\n'
                    '    }\n'
                    '\n'
                    '    .admin-subtitle{\n'
                    '      grid-column:1/-1;\n'
                    '      margin-top:6px;\n'
                    '      padding:12px 14px;\n'
                    '      border-radius:16px;\n'
                    '      background:#f1f7ff;\n'
                    '      color:var(--royal);\n'
                    '      font-weight:900;\n'
                    '    }\n'
                    '\n'
                    '    .current{\n'
                    '      font-size:12px;\n'
                    '      color:#166534;\n'
                    '      font-weight:800;\n'
                    '    }\n'
                    '\n'
                    '    @media(max-width:900px){\n'
                    '      .preview-wrap{\n'
                    '        grid-template-columns:1fr;\n'
                    '      }\n'
                    '\n'
                    '      .form-grid,\n'
                    '      .link-form,\n'
                    '      .color-row{\n'
                    '        grid-template-columns:1fr;\n'
                    '      }\n'
                    '\n'
                    '      .admin-top{\n'
                    '        align-items:flex-start;\n'
                    '        flex-direction:column;\n'
                    '      }\n'
                    '\n'
                    '      .phone-screen{\n'
                    '        height:640px;\n'
                    '      }\n'
                    '    }\n'
                    '  </style>\n'
                    '</head>\n'
                    '\n'
                    '<body class="admin-page">\n'
                    '  <header class="admin-top">\n'
                    '    <div>\n'
                    '      <strong>Configuração do Card Instagram</strong>\n'
                    '      <span>Página separada do site: foto, logo, cores, links, ícones, localização e vídeo de '
                    'apresentação.</span>\n'
                    '    </div>\n'
                    '\n'
                    '    <div class="admin-actions">\n'
                    '      <a class="btn secondary small" href="{{ url_for(\'admin_dashboard\') }}">Voltar para '
                    'configurar o site</a>\n'
                    '      <a class="btn secondary small" href="{{ url_for(\'card_instagram\') }}" target="_blank">Ver '
                    'card</a>\n'
                    '    </div>\n'
                    '  </header>\n'
                    '\n'
                    '  <main class="admin-container">\n'
                    '    {% with messages = get_flashed_messages(with_categories=true) %}\n'
                    '      {% for cat, msg in messages %}\n'
                    '        <div class="flash {{ cat }}">{{ msg }}</div>\n'
                    '      {% endfor %}\n'
                    '    {% endwith %}\n'
                    '\n'
                    '    <section class="admin-box preview-wrap">\n'
                    '      <div>\n'
                    '        <h2>Prévia do card</h2>\n'
                    '\n'
                    '        <p class="help">\n'
                    '          Use este link na bio do Instagram:\n'
                    "          <strong>{{ request.url_root.rstrip('/') }}{{ url_for('card_instagram') }}</strong>\n"
                    '        </p>\n'
                    '\n'
                    '        <div class="phone-preview">\n'
                    '          <div class="phone-screen">\n'
                    '            <iframe src="{{ url_for(\'card_instagram\') }}"></iframe>\n'
                    '          </div>\n'
                    '        </div>\n'
                    '      </div>\n'
                    '\n'
                    '      <div>\n'
                    '        <h2>Dados principais</h2>\n'
                    '\n'
                    '        <form method="post" enctype="multipart/form-data" action="{{ '
                    'url_for(\'salvar_card_configuracoes\') }}" class="form-grid">\n'
                    '          <label>Nome principal\n'
                    '            <input name="card_nome" value="{{ card.card_nome }}" placeholder="Ex: COOPEX '
                    'Entregas">\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Descrição curta\n'
                    '            <input name="card_descricao" value="{{ card.card_descricao }}" placeholder="Ex: '
                    'Cooperativa de Motofretistas">\n'
                    '          </label>\n'
                    '\n'
                    '          <label class="full">Bio / apresentação\n'
                    '            <textarea name="card_bio" placeholder="Texto curto que aparece abaixo do nome">{{ '
                    'card.card_bio }}</textarea>\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Localização da cooperativa\n'
                    '            <input name="card_localizacao" value="{{ card.card_localizacao }}" placeholder="Ex: '
                    'Natal/RN">\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Link da localização no Google Maps\n'
                    '            <input name="card_mapa_link" value="{{ card.card_mapa_link }}" placeholder="Cole aqui '
                    'o link do mapa">\n'
                    '          </label>\n'
                    '\n'
                    '          <div class="admin-subtitle">Cores e estilo</div>\n'
                    '\n'
                    '          <div class="color-row full">\n'
                    '            <label>Cor principal\n'
                    '              <input type="color" name="card_cor_primaria" value="{{ card.card_cor_primaria or '
                    '\'#0047B8\' }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Cor secundária\n'
                    '              <input type="color" name="card_cor_secundaria" value="{{ card.card_cor_secundaria '
                    'or \'#FFFFFF\' }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Cor dos textos\n'
                    '              <input type="color" name="card_cor_texto" value="{{ card.card_cor_texto or '
                    '\'#FFFFFF\' }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Cor dos botões\n'
                    '              <input type="color" name="card_cor_botao" value="{{ card.card_cor_botao or '
                    '\'#FFFFFF\' }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Texto do botão\n'
                    '              <input type="color" name="card_cor_texto_botao" value="{{ card.card_cor_texto_botao '
                    'or \'#0047B8\' }}">\n'
                    '            </label>\n'
                    '          </div>\n'
                    '\n'
                    '          <label>Estilo visual\n'
                    '            <select name="card_estilo">\n'
                    '              <option value="ondas" {% if card.card_estilo == \'ondas\' %}selected{% endif '
                    '%}>Ondas moderno</option>\n'
                    '              <option value="limpo" {% if card.card_estilo == \'limpo\' %}selected{% endif '
                    '%}>Limpo institucional</option>\n'
                    '              <option value="vidro" {% if card.card_estilo == \'vidro\' %}selected{% endif '
                    '%}>Vidro / glass</option>\n'
                    '            </select>\n'
                    '          </label>\n'
                    '\n'
                    '          <div class="admin-subtitle">Imagens, logo e vídeo</div>\n'
                    '\n'
                    '          <label>Foto principal/perfil\n'
                    '            <input type="file" name="card_foto" accept="image/*">\n'
                    '            {% if card.card_foto %}\n'
                    '              <span class="current">Foto atual cadastrada</span>\n'
                    '            {% endif %}\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Logo\n'
                    '            <input type="file" name="card_logo" accept="image/*">\n'
                    '            {% if card.card_logo %}\n'
                    '              <span class="current">Logo atual cadastrada</span>\n'
                    '            {% endif %}\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Imagem de fundo opcional\n'
                    '            <input type="file" name="card_fundo_imagem" accept="image/*">\n'
                    '            {% if card.card_fundo_imagem %}\n'
                    '              <span class="current">Fundo atual cadastrado</span>\n'
                    '            {% endif %}\n'
                    '          </label>\n'
                    '\n'
                    '          <label>Vídeo de apresentação opcional\n'
                    '            <input type="file" name="card_video" accept="video/mp4,video/webm,video/quicktime">\n'
                    '            {% if card.card_video %}\n'
                    '              <span class="current">Vídeo atual cadastrado</span>\n'
                    '            {% endif %}\n'
                    '          </label>\n'
                    '\n'
                    '          <label class="check full">\n'
                    '            <input type="checkbox" name="card_mostrar_video" {% if card.card_mostrar_video == '
                    "'1' %}checked{% endif %}>\n"
                    '            Mostrar vídeo de apresentação no card\n'
                    '          </label>\n'
                    '\n'
                    '          <div class="full">\n'
                    '            <button class="btn primary" type="submit">Salvar configuração do card</button>\n'
                    '          </div>\n'
                    '        </form>\n'
                    '      </div>\n'
                    '    </section>\n'
                    '\n'
                    '    <section class="admin-box">\n'
                    '      <h2>Cadastrar novo botão/link</h2>\n'
                    '\n'
                    '      <form method="post" enctype="multipart/form-data" action="{{ url_for(\'card_link_novo\') '
                    '}}" class="link-form">\n'
                    '        <label>Título\n'
                    '          <input name="titulo" placeholder="Ex: WhatsApp" required>\n'
                    '        </label>\n'
                    '\n'
                    '        <label>Subtítulo\n'
                    '          <input name="subtitulo" placeholder="Ex: Atendimento COOPEX">\n'
                    '        </label>\n'
                    '\n'
                    '        <label>Link/URL\n'
                    '          <input name="url" placeholder="https://wa.me/5584981110706">\n'
                    '        </label>\n'
                    '\n'
                    '        <label>Ordem\n'
                    '          <input name="ordem" type="number" value="0">\n'
                    '        </label>\n'
                    '\n'
                    '        <label class="check">\n'
                    '          <input type="checkbox" name="ativo" checked>\n'
                    '          Ativo\n'
                    '        </label>\n'
                    '\n'
                    '        <label class="full">Ícone ou logo do botão\n'
                    '          <input name="icone" type="file" accept="image/*">\n'
                    '        </label>\n'
                    '\n'
                    '        <div class="full">\n'
                    '          <button class="btn primary" type="submit">Cadastrar botão</button>\n'
                    '        </div>\n'
                    '      </form>\n'
                    '    </section>\n'
                    '\n'
                    '    <section class="admin-box">\n'
                    '      <h2>Botões/links cadastrados</h2>\n'
                    '\n'
                    "      {% for l in links|sort(attribute='ordem') %}\n"
                    '        <div class="link-card">\n'
                    '          <div class="thumb">\n'
                    '            {% if l.icone %}\n'
                    '              <img src="{{ arquivo_url(l.icone) }}" alt="{{ l.titulo }}">\n'
                    '            {% else %}\n'
                    '              ↗\n'
                    '            {% endif %}\n'
                    '          </div>\n'
                    '\n'
                    '          <form method="post" enctype="multipart/form-data" action="{{ '
                    'url_for(\'card_link_editar\', link_id=l.id) }}" class="link-form">\n'
                    '            <label>Título\n'
                    '              <input name="titulo" value="{{ l.titulo }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Subtítulo\n'
                    '              <input name="subtitulo" value="{{ l.subtitulo or \'\' }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Link\n'
                    '              <input name="url" value="{{ l.url }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label>Ordem\n'
                    '              <input name="ordem" type="number" value="{{ l.ordem }}">\n'
                    '            </label>\n'
                    '\n'
                    '            <label class="check">\n'
                    '              <input type="checkbox" name="ativo" {% if l.ativo %}checked{% endif %}>\n'
                    '              Ativo\n'
                    '            </label>\n'
                    '\n'
                    '            <label class="full">Trocar ícone/logo\n'
                    '              <input name="icone" type="file" accept="image/*">\n'
                    '              <span class="help">Cliques: {{ l.cliques or 0 }}</span>\n'
                    '            </label>\n'
                    '\n'
                    '            <div class="full">\n'
                    '              <button class="btn secondary small" type="submit">Salvar este botão</button>\n'
                    '            </div>\n'
                    '          </form>\n'
                    '\n'
                    '          <form method="post" action="{{ url_for(\'card_link_excluir\', link_id=l.id) }}" '
                    'onsubmit="return confirm(\'Excluir este botão do card?\')">\n'
                    '            <button class="btn danger small" type="submit">Excluir</button>\n'
                    '          </form>\n'
                    '        </div>\n'
                    '      {% else %}\n'
                    '        <p class="help">Nenhum botão cadastrado ainda.</p>\n'
                    '      {% endfor %}\n'
                    '    </section>\n'
                    '  </main>\n'
                    '</body>\n'
                    '</html>\n',
 'admin_dashboard.html': '<!doctype html>\n'
                         '<html lang="pt-BR">\n'
                         '<head>\n'
                         '  <meta charset="utf-8">\n'
                         '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
                         '  <title>Painel do Site - COOPEX</title>\n'
                         '  <link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}?v=20261123b">\n'
                         '  <style>\n'
                         '    .admin-stats-site{\n'
                         '      display:grid;\n'
                         '      grid-template-columns:repeat(auto-fit,minmax(180px,1fr));\n'
                         '      gap:14px;\n'
                         '    }\n'
                         '    .admin-stats-site div{\n'
                         '      background:#f7fbff;\n'
                         '      border:1px solid #dbeafe;\n'
                         '      border-radius:18px;\n'
                         '      padding:18px;\n'
                         '    }\n'
                         '    .admin-stats-site strong{\n'
                         '      display:block;\n'
                         '      font-size:34px;\n'
                         '      color:#0047b8;\n'
                         '    }\n'
                         '    .admin-stats-site span,\n'
                         '    .admin-clicks-info small{\n'
                         '      color:#64748b;\n'
                         '      font-weight:800;\n'
                         '    }\n'
                         '    .admin-clicks-info{\n'
                         '      align-self:center;\n'
                         '      min-width:130px;\n'
                         '    }\n'
                         '\n'
                         '    .candidate-actions{\n'
                         '      display:flex;\n'
                         '      gap:8px;\n'
                         '      flex-wrap:wrap;\n'
                         '      align-items:center;\n'
                         '      justify-content:flex-end;\n'
                         '    }\n'
                         '    .candidate-row{\n'
                         '      align-items:center;\n'
                         '    }\n'
                         '  </style>\n'
                         '</head>\n'
                         '<body class="admin-page">\n'
                         '  <header class="admin-top">\n'
                         '    <div>\n'
                         '      <strong>Painel do Site COOPEX</strong>\n'
                         '      <span>Edite site, imagem principal, baú, documentos, contatos e parceiros</span>\n'
                         '    </div>\n'
                         '    <div class="admin-actions">\n'
                         '      <a class="btn secondary small" href="{{ url_for(\'index\') }}" target="_blank">Ver '
                         'site</a>\n'
                         '      <a class="btn primary small" href="{{ url_for(\'admin_card\') }}">Configurar card '
                         'Instagram</a>\n'
                         '    </div>\n'
                         '  </header>\n'
                         '\n'
                         '  <main class="admin-container">\n'
                         '    {% with messages = get_flashed_messages(with_categories=true) %}\n'
                         '      {% for cat, msg in messages %}<div class="flash {{ cat }}">{{ msg }}</div>{% endfor '
                         '%}\n'
                         '    {% endwith %}\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Estatísticas do site</h2>\n'
                         "<div class=\"admin-stats-site\">\n{% for nome, valor, icone in [('Acessos ao site',total_acessos_site,'bi-globe'),('Cliques nas propagandas',total_anuncios,'bi-cursor'),('Currículos cadastrados',total_curriculos,'bi-file-earmark-person'),('Cliques para anunciar',total_interesse,'bi-megaphone')] %}\n<div class=\"site-stat\"><i class=\"stat-icon bi {{ icone }}\" aria-hidden=\"true\"></i><strong>{{ '{:,}'.format(valor or 0).replace(',', '.') }}</strong><span>{{ nome }}</span></div>\n{% endfor %}\n</div><p class=\"site-stat-note\">Acessos por sessão · propagandas: logos de parceiros cadastrados · currículos atualmente cadastrados · cliques para anunciar registrados a partir da implantação.</p>\n<link rel=\"stylesheet\" href=\"https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css\"><style>.admin-page .admin-stats-site{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:12px!important}.admin-page .admin-stats-site .site-stat{display:flex!important;flex-direction:column;justify-content:center;position:relative;min-width:0;min-height:100px;padding:14px 62px 14px 16px!important;background:linear-gradient(135deg,#ffffff,#e6f3ff 58%,#c6e2ff)!important;border:1.6px solid #fff!important;border-radius:18px!important;box-shadow:0 12px 25px #1157994d,inset 0 3px 3px #fff,inset 0 -3px 5px #4c90cc36!important}.admin-page .admin-stats-site .site-stat strong{font-size:28px!important;line-height:1.1;color:#104a99!important;font-weight:900!important}.admin-page .admin-stats-site .site-stat span{font-size:13px!important;font-weight:850!important;color:#194d86!important}.site-stat .stat-icon{position:absolute;right:13px;top:50%;transform:translateY(-50%);display:grid;place-items:center;width:40px;height:40px;border:1px solid white;border-radius:12px;background:linear-gradient(140deg,#fff,#b7dcff);box-shadow:0 5px 12px #11579936,inset 0 2px 2px white;color:#145ab0;font-size:20px}.site-stat-note{margin:12px 0 0;color:#42658a;font-size:12px}@media(max-width:1050px){.admin-page .admin-stats-site{grid-template-columns:repeat(2,minmax(0,1fr))!important}}@media(max-width:480px){.admin-page .admin-stats-site{grid-template-columns:1fr!important}}</style>\n"
                         '    </section>\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Informações principais</h2>\n'
                         '      <form method="post" enctype="multipart/form-data" action="{{ '
                         'url_for(\'salvar_configuracoes\') }}" class="form-grid">\n'
                         '        <label>Nome da cooperativa\n'
                         '          <input name="nome_cooperativa" value="{{ configs.nome_cooperativa }}">\n'
                         '        </label>\n'
                         '        <label>WhatsApp somente números com DDD\n'
                         '          <input name="whatsapp" value="{{ configs.whatsapp }}">\n'
                         '        </label>\n'
                         '        <label>Título principal\n'
                         '          <input name="titulo_principal" value="{{ configs.titulo_principal }}">\n'
                         '        </label>\n'
                         '        <label>Subtítulo principal\n'
                         '          <textarea name="subtitulo_principal">{{ configs.subtitulo_principal }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Texto sobre a cooperativa\n'
                         '          <textarea name="texto_sobre">{{ configs.texto_sobre }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Informações sobre fardamento\n'
                         '          <textarea name="fardamento_info">{{ configs.fardamento_info }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Horário de atendimento\n'
                         '          <textarea name="horario_atendimento">{{ configs.horario_atendimento }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Informações sobre o quadro social\n'
                         '          <textarea name="quadro_social">{{ configs.quadro_social }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Telefone\n'
                         '          <input name="telefone" value="{{ configs.telefone }}">\n'
                         '        </label>\n'
                         '        <label>E-mail\n'
                         '          <input name="email" value="{{ configs.email }}">\n'
                         '        </label>\n'
                         '        <label>Endereço\n'
                         '          <input name="endereco" value="{{ configs.endereco }}">\n'
                         '        </label>\n'
                         '        <label>Link do mapa incorporado\n'
                         '          <input name="mapa_embed_url" value="{{ configs.mapa_embed_url }}">\n'
                         '          <small>Use o link do Google Maps com final output=embed.</small>\n'
                         '        </label>\n'
                         '        <label>Instagram\n'
                         '          <input name="instagram" value="{{ configs.instagram }}">\n'
                         '        </label>\n'
                         '        <label>Link do sistema de solicitar entrega\n'
                         '          <input name="link_solicitar_entrega" value="{{ configs.link_solicitar_entrega '
                         '}}">\n'
                         '        </label>\n'
                         '        <label>Imagem grande da página inicial (horizontal, recomendada 1600x900 ou maior)\n'
                         '          <input name="imagem_destaque" type="file" accept="image/*">\n'
                         '          {% if configs.imagem_destaque %}<small>Imagem atual cadastrada.</small>{% endif '
                         '%}\n'
                         '        </label>\n'
                         '        <button class="btn primary" type="submit">Salvar informações</button>\n'
                         '\n'
                         '        <div class="admin-subtitle">Anuncie aqui sua marca</div>\n'
                         '        <label>Título da aba de anúncio\n'
                         '          <input name="anuncio_titulo" value="{{ configs.anuncio_titulo }}">\n'
                         '        </label>\n'
                         '        <label>Texto de apresentação da propaganda\n'
                         '          <textarea name="anuncio_texto">{{ configs.anuncio_texto }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Foto do baú - frente\n'
                         '          <input name="anuncio_bau_frente" type="file" accept="image/*">\n'
                         '          {% if configs.anuncio_bau_frente %}<small>Imagem atual cadastrada.</small>{% endif '
                         '%}\n'
                         '        </label>\n'
                         '        <label>Foto do baú - lateral\n'
                         '          <input name="anuncio_bau_lado" type="file" accept="image/*">\n'
                         '          {% if configs.anuncio_bau_lado %}<small>Imagem atual cadastrada.</small>{% endif '
                         '%}\n'
                         '        </label>\n'
                         '        <label>Foto do baú - traseira\n'
                         '          <input name="anuncio_bau_traseira" type="file" accept="image/*">\n'
                         '          {% if configs.anuncio_bau_traseira %}<small>Imagem atual cadastrada.</small>{% '
                         'endif %}\n'
                         '        </label>\n'
                         '        <label>Dimensões do adesivo\n'
                         '          <textarea name="anuncio_dimensoes">{{ configs.anuncio_dimensoes }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Pontos mensais\n'
                         '          <textarea name="anuncio_pontos_mensais">{{ configs.anuncio_pontos_mensais '
                         '}}</textarea>\n'
                         '        </label>\n'
                         '        <label>Abrangência da propaganda\n'
                         '          <textarea name="anuncio_abrangencia">{{ configs.anuncio_abrangencia }}</textarea>\n'
                         '        </label>\n'
                         '\n'
                         '        <div class="admin-subtitle">Trabalhe conosco</div>\n'
                         '        <label>Foto do baú\n'
                         '          <input name="foto_bau" type="file" accept="image/*">\n'
                         '          {% if configs.foto_bau %}<small>Foto atual cadastrada.</small>{% endif %}\n'
                         '        </label>\n'
                         '        <label>Dimensões do baú\n'
                         '          <textarea name="bau_dimensoes">{{ configs.bau_dimensoes }}</textarea>\n'
                         '        </label>\n'
                         '        <label>Cor do baú\n'
                         '          <input name="bau_cor" value="{{ configs.bau_cor }}">\n'
                         '        </label>\n'
                         '        <label>Documentos necessários para entrevista\n'
                         '          <textarea name="documentos_entrevista">{{ configs.documentos_entrevista '
                         '}}</textarea>\n'
                         '        </label>\n'
                         '      </form>\n'
                         '    </section>\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Cadastrar novo parceiro</h2>\n'
                         '      <form method="post" enctype="multipart/form-data" action="{{ '
                         'url_for(\'parceiro_novo\') }}" class="partner-form">\n'
                         '        <input name="nome" placeholder="Nome do parceiro" required>\n'
                         '        <input name="link" placeholder="Link de destino ao clicar na logo">\n'
                         '        <input name="ordem" type="number" placeholder="Ordem" value="0">\n'
                         '        <label class="check"><input type="checkbox" name="ativo" checked> Ativo no '
                         'site</label>\n'
                         '        <input name="logo" type="file" accept="image/*">\n'
                         '        <button class="btn primary" type="submit">Cadastrar parceiro</button>\n'
                         '      </form>\n'
                         '    </section>\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Parceiros cadastrados</h2>\n'
                         "<div class=\"admin-list partner-admin-grid\">\n{% for p in parceiros %}\n<article class=\"admin-partner partner-compact\">\n  <div class=\"partner-heading\">\n    <div class=\"admin-thumb\">{% if p.logo %}<img src=\"{{ arquivo_url(p.logo) }}\" alt=\"{{ p.nome }}\" loading=\"lazy\">{% else %}<span>{{ p.nome[:2].upper() }}</span>{% endif %}</div>\n    <div class=\"partner-name\"><strong title=\"{{ p.nome }}\">{{ p.nome }}</strong><small>Cliques na logo: {{ p.cliques or 0 }}</small></div>\n  </div>\n  <form method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('parceiro_editar', partner_id=p.id) }}\" class=\"edit-row\">\n    <label class=\"partner-field wide\">Nome do parceiro<input name=\"nome\" value=\"{{ p.nome }}\" required></label>\n    <label class=\"partner-field wide\">Link da propaganda<input name=\"link\" value=\"{{ p.link or '' }}\"></label>\n    <label class=\"partner-field\">Ordem no site<input name=\"ordem\" type=\"number\" value=\"{{ p.ordem }}\"></label>\n    <label class=\"check\"><input type=\"checkbox\" name=\"ativo\" {% if p.ativo %}checked{% endif %}> Ativo</label>\n    <label class=\"partner-field wide\">Alterar logo<input name=\"logo\" type=\"file\" accept=\"image/*\"></label>\n    <div class=\"partner-actions\"><button class=\"btn primary small partner-save\" type=\"submit\">Salvar</button><button class=\"btn danger small\" type=\"submit\" form=\"partner-delete-{{ p.id }}\">Excluir</button></div>\n  </form>\n  <form id=\"partner-delete-{{ p.id }}\" class=\"partner-delete-form\" method=\"post\" action=\"{{ url_for('parceiro_excluir', partner_id=p.id) }}\" onsubmit=\"return confirm('Excluir este parceiro?')\"></form>\n</article>\n{% else %}\n<p>Nenhum parceiro cadastrado.</p>\n{% endfor %}\n</div>\n<style>\nbody.admin-page .partner-admin-grid{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px!important;align-items:start}\nbody.admin-page .partner-admin-grid .partner-compact{position:relative;display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:9px;padding:13px!important;min-width:0;border:1.6px solid #fff!important;border-radius:18px!important;background:linear-gradient(135deg,#ffffff,#e6f3ff 58%,#c6e2ff)!important;box-shadow:0 12px 25px #11579935,inset 0 3px 3px #fff,inset 0 -3px 5px #4c90cc36!important}\nbody.admin-page .partner-compact .partner-heading{grid-column:1/-1;display:flex;align-items:center;gap:10px;min-width:0}\nbody.admin-page .partner-compact .admin-thumb{width:49px!important;height:49px!important;flex:0 0 49px!important;border-radius:11px;background:#ffffffa0;overflow:hidden;display:grid;place-items:center}\nbody.admin-page .partner-compact .admin-thumb img{width:100%;height:100%;object-fit:contain}\nbody.admin-page .partner-compact .partner-name{min-width:0;flex:1}\nbody.admin-page .partner-compact .partner-name strong{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:15px;color:#104a99}\nbody.admin-page .partner-compact .partner-name small{display:block;font-size:12px;color:#42658a;font-weight:800}\nbody.admin-page .partner-compact .edit-row{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-column:1/-1;gap:7px!important;min-width:0;margin:0}\nbody.admin-page .partner-compact .partner-field{display:grid;gap:3px;min-width:0;font-size:11px;font-weight:800;color:#194d86}\nbody.admin-page .partner-compact .partner-field.wide{grid-column:1/-1}\nbody.admin-page .partner-compact input:not([type=checkbox]){box-sizing:border-box;width:100%!important;min-width:0!important;max-width:100%;height:32px!important;padding:6px 8px!important;font-size:12px!important;border-radius:9px!important}\nbody.admin-page .partner-compact input[type=file]{height:auto!important;min-height:32px;font-size:11px!important}\nbody.admin-page .partner-compact .check{display:flex!important;align-items:center;justify-content:flex-end;gap:5px;font-size:12px;margin:0;align-self:end;min-height:32px}\nbody.admin-page .partner-compact .partner-actions{grid-column:1/-1;display:flex;gap:7px;align-items:center}\nbody.admin-page .partner-compact .partner-actions .btn{min-height:32px!important;padding:6px 12px!important;font-size:12px!important;border-radius:9px!important;box-shadow:0 4px 9px #11579930,inset 0 1px 2px #fff8!important}\nbody.admin-page .partner-compact .partner-actions .partner-save{flex:1;background:linear-gradient(135deg,#51b7f7,#0753b7)!important;color:white!important;border:1px solid #fff!important}\nbody.admin-page .partner-compact .partner-delete-form{display:none}\n@media(max-width:1100px){body.admin-page .partner-admin-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:650px){body.admin-page .partner-admin-grid{grid-template-columns:minmax(0,1fr)}}\n</style>\n"
                         '    </section>\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Avaliações estilo Google</h2>\n'
                         '      <p class="admin-help">Cadastre aqui os depoimentos que aparecerão na aba Início. O '
                         'visual fica parecido com avaliação do Google, mas é controlado por você no painel.</p>\n'
                         '\n'
                         '      <form method="post" enctype="multipart/form-data" action="{{ '
                         'url_for(\'avaliacao_nova\') }}" class="review-form-admin">\n'
                         '        <input name="nome" placeholder="Nome do cliente" required>\n'
                         '        <input name="empresa" placeholder="Empresa / estabelecimento">\n'
                         '        <input name="nota" type="number" min="1" max="5" value="5" placeholder="Nota">\n'
                         '        <input name="data_avaliacao" placeholder="Ex: há 2 semanas">\n'
                         '        <input name="link" placeholder="Link da avaliação no Google, se tiver">\n'
                         '        <input name="ordem" type="number" value="0" placeholder="Ordem">\n'
                         '        <input name="foto" type="file" accept="image/*" title="Foto da pessoa">\n'
                         '        <label class="check"><input type="checkbox" name="ativo" checked> Ativo</label>\n'
                         '        <textarea name="comentario" placeholder="Comentário da avaliação" '
                         'required></textarea>\n'
                         '        <button class="btn primary" type="submit">Cadastrar avaliação</button>\n'
                         '      </form>\n'
                         '\n'
                         '      <div class="admin-list">\n'
                         '        {% for a in avaliacoes %}\n'
                         '        <div class="admin-review">\n'
                         '          <form method="post" enctype="multipart/form-data" action="{{ '
                         'url_for(\'avaliacao_editar\', review_id=a.id) }}" class="review-edit-row">\n'
                         '            <input name="nome" value="{{ a.nome }}">\n'
                         '            <input name="empresa" value="{{ a.empresa or \'\' }}">\n'
                         '            <input name="nota" type="number" min="1" max="5" value="{{ a.nota }}">\n'
                         '            <input name="data_avaliacao" value="{{ a.data_avaliacao or \'\' }}">\n'
                         '            <input name="link" value="{{ a.link or \'\' }}">\n'
                         '            <input name="ordem" type="number" value="{{ a.ordem }}">\n'
                         '            <input name="foto" type="file" accept="image/*" title="Trocar foto da pessoa">\n'
                         '            <label class="check"><input type="checkbox" name="ativo" {% if a.ativo '
                         '%}checked{% endif %}> Ativo</label>\n'
                         '            {% if a.foto %}\n'
                         '            <div class="foto-atual-avaliacao">\n'
                         '              <img src="{{ arquivo_url(a.foto) }}" alt="{{ a.nome }}">\n'
                         '              <span>Foto atual</span>\n'
                         '            </div>\n'
                         '            {% endif %}\n'
                         '            <textarea name="comentario">{{ a.comentario }}</textarea>\n'
                         '            <button class="btn secondary small" type="submit">Salvar</button>\n'
                         '          </form>\n'
                         '          <form method="post" action="{{ url_for(\'avaliacao_excluir\', review_id=a.id) }}" '
                         'onsubmit="return confirm(\'Excluir esta avaliação?\')">\n'
                         '            <button class="btn danger small" type="submit">Excluir</button>\n'
                         '          </form>\n'
                         '        </div>\n'
                         '        {% else %}\n'
                         '        <p>Nenhuma avaliação cadastrada.</p>\n'
                         '        {% endfor %}\n'
                         '      </div>\n'
                         '    </section>\n'
                         '\n'
                         '    <section class="admin-box">\n'
                         '      <h2>Currículos recebidos</h2>\n'
                         '      <p class="admin-help">\n'
                         '        Aqui ficam os currículos enviados pelo site. Após analisar ou baixar, você pode '
                         'excluir para não acumular arquivos no banco de dados.\n'
                         '      </p>\n'
                         '\n'
                         '      <div class="admin-list">\n'
                         '        {% for c in candidatos %}\n'
                         '        <div class="candidate-row">\n'
                         '          <div>\n'
                         '            <strong>{{ c.nome_completo }}</strong>\n'
                         '            <span>{{ c.idade }} anos • {{ c.escolaridade }} • {{ c.email }}</span>\n'
                         '            <small>Enviado em {{ formatar_data_hora_br(c.criado_em) }}</small>\n'
                         '          </div>\n'
                         '\n'
                         '          <div class="candidate-actions">\n'
                         '            {% if c.curriculo %}\n'
                         '            <a class="btn secondary small" target="_blank" href="{{ arquivo_url(c.curriculo) '
                         '}}">Abrir currículo</a>\n'
                         '            {% endif %}\n'
                         '\n'
                         '            <form method="post" action="{{ url_for(\'candidato_excluir\', candidato_id=c.id) '
                         '}}" onsubmit="return confirm(\'Tem certeza que deseja excluir este currículo? Esta ação '
                         'removerá o candidato e o arquivo enviado.\');">\n'
                         '              <button class="btn danger small" type="submit">Excluir</button>\n'
                         '            </form>\n'
                         '          </div>\n'
                         '        </div>\n'
                         '        {% else %}\n'
                         '        <p>Nenhum currículo recebido ainda.</p>\n'
                         '        {% endfor %}\n'
                         '      </div>\n'
                         '    </section>\n'
                         '  </main>\n'
                         '</body>\n'
                         '</html>\n',
 'admin_login.html': '<!doctype html>\n'
                     '<html lang="pt-BR">\n'
                     '<head>\n'
                     '  <meta charset="utf-8">\n'
                     '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
                     '  <title>Admin COOPEX</title>\n'
                     '  <link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}?v=20261123b">\n'
                     '</head>\n'
                     '<body class="admin-bg">\n'
                     '  <main class="login-wrap">\n'
                     '    <form class="login-card" method="post">\n'
                     '      <img src="{{ url_for(\'static\', filename=\'img/coopex-transparente.png\') }}" '
                     'alt="COOPEX">\n'
                     '      <h1>Admin COOPEX</h1>\n'
                     '      <p>Acesso administrativo para alterar as informações do site.</p>\n'
                     '      {% with messages = get_flashed_messages(with_categories=true) %}\n'
                     '        {% for cat, msg in messages %}<div class="flash {{ cat }}">{{ msg }}</div>{% endfor %}\n'
                     '      {% endwith %}\n'
                     '      <label>Usuário</label>\n'
                     '      <input name="usuario" required autocomplete="off">\n'
                     '      <label>Senha</label>\n'
                     '      <input name="senha" type="password" required autocomplete="off">\n'
                     '      <button class="btn primary full" type="submit">Entrar</button>\n'
                     '      <a class="voltar" href="{{ url_for(\'index\') }}">Voltar para o site</a>\n'
                     '    </form>\n'
                     '  </main>\n'
                     '</body>\n'
                     '</html>\n',
 'index.html': '<!doctype html>\n'
               '<html lang="pt-BR">\n'
               '<head>\n'
               '  <meta charset="utf-8">\n'
               '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
               '  <title>{{ cfg.nome_cooperativa }} Entregas</title>\n'
               '  <meta name="description" content="Site institucional da COOPEX Entregas. Soluções de entrega para '
               'empresas, restaurantes, farmácias e estabelecimentos.">\n'
               '  <link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}?v=20261123b">\n'
               '</head>\n'
               '<body>\n'
               '  <header class="topo">\n'
               '    <div class="container nav">\n'
               '      <button class="brand tab-link active" type="button" data-page="inicio" aria-label="COOPEX '
               'Entregas">\n'
               '        <img src="{{ url_for(\'static\', filename=\'img/coopex-nome-entregas.png\') }}" alt="COOPEX '
               'Entregas">\n'
               '      </button>\n'
               '\n'
               '      <div class="somos-wrap">\n'
               '        <img src="{{ url_for(\'static\', filename=\'img/somos-coop.png\') }}" alt="Somos Coop">\n'
               '      </div>\n'
               '\n'
               '      <button class="menu-btn" type="button" onclick="document.body.classList.toggle(\'menu-open\')" '
               'aria-label="Abrir menu">☰</button>\n'
               '\n'
               '      <nav class="links" aria-label="Menu principal">\n'
               '        <button class="tab-link active" type="button" data-page="inicio">Início</button>\n'
               '        <button class="tab-link" type="button" data-page="sobre">Sobre</button>\n'
               '        <button class="tab-link" type="button" data-page="servicos">Serviços</button>\n'
               '        <button class="tab-link" type="button" data-page="parceiros">Parceiros</button>\n'
               '        <button class="tab-link" type="button" data-page="anuncie">Divulgue sua marca</button>\n'
               '        <button class="tab-link" type="button" data-page="trabalhe">Trabalhe conosco</button>\n'
               '        <button class="tab-link" type="button" data-page="contato">Contato</button>\n'
               '      </nav>\n'
               '    </div>\n'
               '  </header>\n'
               '\n'
               '  <main>\n'
               '    {% with messages = get_flashed_messages(with_categories=true) %}\n'
               '      {% if messages %}\n'
               '      <div class="container site-flashes">\n'
               '        {% for cat, msg in messages %}<div class="flash {{ cat }}">{{ msg }}</div>{% endfor %}\n'
               '      </div>\n'
               '      {% endif %}\n'
               '    {% endwith %}\n'
               '\n'
               '    <section id="inicio" class="page-section active">\n'
               '      <div class="hero">\n'
               '        <div class="container hero-container">\n'
               '          <div class="hero-banner">\n'
               '            {% if cfg.imagem_destaque %}\n'
               '              <img class="hero-bg" src="{{ arquivo_url(cfg.imagem_destaque) }}" alt="Imagem principal '
               'COOPEX">\n'
               '            {% else %}\n'
               '              <div class="hero-bg hero-placeholder-bg">\n'
               '                <strong>Espaço para imagem principal grande</strong>\n'
               '                <span>Use no painel uma imagem horizontal de boa qualidade, de preferência 1600x900 ou '
               'maior.</span>\n'
               '              </div>\n'
               '            {% endif %}\n'
               '\n'
               '            <div class="hero-shade"></div>\n'
               '\n'
               '            <div class="hero-copy">\n'
               '              <span class="tag">Cooperativa desde 2002 • Natal/RN</span>\n'
               '              <h1>{{ cfg.titulo_principal }}</h1>\n'
               '              <p>{{ cfg.subtitulo_principal }}</p>\n'
               '              <div class="actions">\n'
               '                <button class="btn primary" type="button" onclick="abrirSolicitacao()">Solicitar '
               'entrega</button>\n'
               '                <a class="btn secondary" target="_blank" rel="noopener" href="https://wa.me/55{{ '
               "cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') "
               '}}">Falar no WhatsApp</a>\n'
               '              </div>\n'
               '\n'
               '              <div class="selo-utilidade-box">\n'
               '                <img src="{{ url_for(\'static\', filename=\'selo.png\') }}" alt="Selo de Utilidade '
               'Pública Natal RN">\n'
               '                <div>\n'
               '                  <strong>Utilidade Pública</strong>\n'
               '                  <p>A primeira cooperativa de motofretistas de Natal a obter o título de Utilidade '
               'Pública.</p>\n'
               '                </div>\n'
               '              </div>\n'
               '            </div>\n'
               '          </div>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="avaliacoesGoogle" class="home-reviews" aria-label="Avaliações dos clientes">\n'
               '      <div class="container reviews-grid">\n'
               '        <div class="reviews-title">\n'
               '          <span class="google-pill"><strong>G</strong> Avaliações no Google</span>\n'
               '          <h2>O que os clientes dizem</h2>\n'
               '          <p>Depoimentos cadastrados pela administração com aparência organizada para destacar a '
               'confiança dos clientes.</p>\n'
               '        </div>\n'
               '\n'
               '        <div class="reviews-cards">\n'
               '          {% if avaliacoes %}\n'
               '            {% for a in avaliacoes[:3] %}\n'
               '            <a class="review-card" {% if a.link and a.link != \'#\' %}href="{{ a.link }}" '
               'target="_blank" rel="noopener"{% else %}href="javascript:void(0)"{% endif %}>\n'
               '              <div class="review-top">\n'
               '                {% if a.foto %}\n'
               '                <img class="avatar-google-img" src="{{ arquivo_url(a.foto) }}" alt="{{ a.nome }}">\n'
               '                {% else %}\n'
               '                <div class="avatar-google">{{ a.nome[:1].upper() }}</div>\n'
               '                {% endif %}\n'
               '                <div>\n'
               '                  <strong>{{ a.nome }}</strong>\n'
               '                  {% if a.empresa %}<small>{{ a.empresa }}</small>{% endif %}\n'
               '                </div>\n'
               '                <span class="g-mark">G</span>\n'
               '              </div>\n'
               '              <div class="stars">\n'
               '                {% for i in range(a.nota) %}★{% endfor %}{% for i in range(5 - a.nota) %}☆{% endfor '
               '%}\n'
               '              </div>\n'
               '              <p>{{ a.comentario }}</p>\n'
               '              {% if a.data_avaliacao %}<small class="review-date">{{ a.data_avaliacao }}</small>{% '
               'endif %}\n'
               '            </a>\n'
               '            {% endfor %}\n'
               '          {% else %}\n'
               '            <div class="review-card">\n'
               '              <div class="review-top">\n'
               '                <div class="avatar-google">C</div>\n'
               '                <div><strong>Cliente COOPEX</strong><small>Avaliação</small></div>\n'
               '                <span class="g-mark">G</span>\n'
               '              </div>\n'
               '              <div class="stars">★★★★★</div>\n'
               '              <p>Cadastre avaliações no painel administrativo para exibir aqui.</p>\n'
               '            </div>\n'
               '          {% endif %}\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="sobre" class="page-section">\n'
               '      <div class="secao">\n'
               '        <div class="container two-col">\n'
               '          <div>\n'
               '            <span class="tag azul">Quem somos</span>\n'
               '            <h2>Mais de 20 anos atuando com entregas</h2>\n'
               '            <div class="texto-sobre-admin">{{ cfg.texto_sobre }}</div>\n'
               '          </div>\n'
               '          <div class="stats stats-modern">\n'
               '            <div class="stat-card">\n'
               '              <span class="stat-icon">🏛️</span>\n'
               '              <strong>Desde 2002</strong>\n'
               '              <small>Mais de 20 anos de atuação em Natal/RN</small>\n'
               '            </div>\n'
               '            <div class="stat-card">\n'
               '              <span class="stat-icon">🛵</span>\n'
               '              <strong>100 cooperados</strong>\n'
               '              <small>Quadro social formado por motofretistas cooperados</small>\n'
               '            </div>\n'
               '            <div class="stat-card">\n'
               '              <span class="stat-icon">⭐</span>\n'
               '              <strong>Utilidade Pública</strong>\n'
               '              <small>Reconhecimento institucional em Natal/RN</small>\n'
               '            </div>\n'
               '          </div>\n'
               '        </div>\n'
               '\n'
               '        <div class="info-grid-site">\n'
               '          <article>\n'
               '            <h3>Fardamento</h3>\n'
               '            <p>{{ cfg.fardamento_info }}</p>\n'
               '          </article>\n'
               '          <article>\n'
               '            <h3>Horário de atendimento</h3>\n'
               '            <p>{{ cfg.horario_atendimento }}</p>\n'
               '          </article>\n'
               '          <article>\n'
               '            <h3>Quadro social</h3>\n'
               '            <p>{{ cfg.quadro_social }}</p>\n'
               '          </article>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="servicos" class="page-section">\n'
               '      <div class="secao soft">\n'
               '        <div class="container">\n'
               '          <div class="center">\n'
               '            <span class="tag verde">Soluções</span>\n'
               '            <h2>Serviços profissionais</h2>\n'
               '            <p>Escolha a aba de serviços para entender como a COOPEX atende empresas, restaurantes, '
               'farmácias e escritórios.</p>\n'
               '          </div>\n'
               '          <div class="cards">\n'
               '            <article class="card">\n'
               '              <div class="card-icon">🏢</div>\n'
               '              <h3>Serviço Office</h3>\n'
               '              <ul>\n'
               '                <li>Bancários, cartórios e escritórios</li>\n'
               '                <li>Coleta de malotes e documentos</li>\n'
               '                <li>Serviços empresariais</li>\n'
               '                <li>Serviços avulsos em geral</li>\n'
               '              </ul>\n'
               '            </article>\n'
               '            <article class="card">\n'
               '              <div class="card-icon">🛵</div>\n'
               '              <h3>Serviço Delivery</h3>\n'
               '              <ul>\n'
               '                <li>Pizzarias e hamburguerias</li>\n'
               '                <li>Restaurantes e farmácias</li>\n'
               '                <li>Mercados e bancos de sangue</li>\n'
               '                <li>Distribuidoras e empresas</li>\n'
               '              </ul>\n'
               '            </article>\n'
               '            <article class="card destaque">\n'
               '              <div class="card-icon">✅</div>\n'
               '              <h3>Por que contratar?</h3>\n'
               '              <ul>\n'
               '                <li>Cooperados fardados</li>\n'
               '                <li>Suporte operacional</li>\n'
               '                <li>Substituição em caso de ausência</li>\n'
               '                <li>Entregador fixo ou entrega avulsa</li>\n'
               '              </ul>\n'
               '            </article>\n'
               '          </div>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="parceiros" class="page-section">\n'
               '      <div class="secao soft">\n'
               '        <div class="container">\n'
               '          <div class="center">\n'
               '            <span class="tag verde">Clientes e parceiros</span>\n'
               '            <h2>Parceiros COOPEX</h2>\n'
               '            <p>Conheça também os parceiros que confiam na COOPEX. Clique nas logos para acessar a '
               'página de cada empresa, conhecer seus produtos, serviços e fortalecer quem caminha junto com a nossa '
               'cooperativa.</p>\n'
               '          </div>\n'
               '\n'
               '          {% if parceiros %}\n'
               '          <div class="partner-carousel-area" aria-label="Parceiros COOPEX">\n'
               '            <button class="partner-arrow partner-arrow-left" type="button" aria-label="Voltar '
               'parceiros">‹</button>\n'
               '\n'
               '            <div class="carousel-shell partner-carousel" id="partnerCarousel">\n'
               '              <div class="partner-track" id="partnerTrack">\n'
               '                {% for i in range(2) %}\n'
               '                  {% for p in parceiros %}\n'
               '                  <a class="partner" href="{{ url_for(\'parceiro_ir\', partner_id=p.id) }}" '
               'target="_blank" rel="noopener" title="{{ p.nome }}">\n'
               '                    {% if p.logo %}\n'
               '                    <img src="{{ arquivo_url(p.logo) }}" alt="{{ p.nome }}">\n'
               '                    {% else %}\n'
               '                    <div class="partner-placeholder">{{ p.nome[:2].upper() }}</div>\n'
               '                    {% endif %}\n'
               '                    <span>{{ p.nome }}</span>\n'
               '                  </a>\n'
               '                  {% endfor %}\n'
               '                {% endfor %}\n'
               '              </div>\n'
               '            </div>\n'
               '\n'
               '            <button class="partner-arrow partner-arrow-right" type="button" aria-label="Avançar '
               'parceiros">›</button>\n'
               '          </div>\n'
               '          {% else %}\n'
               '          <p class="empty">Nenhum parceiro cadastrado ainda.</p>\n'
               '          {% endif %}\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '\n'
               '    <section id="anuncie" class="page-section">\n'
               '      <div class="secao soft anuncie-section">\n'
               '        <div class="container">\n'
               '          <div class="center">\n'
               '            <span class="tag verde">Publicidade nos baús</span>\n'
               '            <h2>{{ cfg.anuncio_titulo }}</h2>\n'
               '            <p>{{ cfg.anuncio_texto }}</p>\n'
               '          </div>\n'
               '\n'
               '          <div class="bau-ads-grid">\n'
               '            <article class="bau-ad-card">\n'
               '              {% if cfg.anuncio_bau_frente %}\n'
               '                <img src="{{ arquivo_url(cfg.anuncio_bau_frente) }}" alt="Baú frente">\n'
               '              {% else %}\n'
               '                <div class="bau-ad-placeholder">Foto do baú - Esquerda</div>\n'
               '              {% endif %}\n'
               '              <strong>Lateral esquerda do baú</strong>\n'
               '            </article>\n'
               '\n'
               '            <article class="bau-ad-card">\n'
               '              {% if cfg.anuncio_bau_lado %}\n'
               '                <img src="{{ arquivo_url(cfg.anuncio_bau_lado) }}" alt="Baú lateral">\n'
               '              {% else %}\n'
               '                <div class="bau-ad-placeholder">Foto do baú - Traseira</div>\n'
               '              {% endif %}\n'
               '              <strong>Traseira do baú</strong>\n'
               '            </article>\n'
               '\n'
               '            <article class="bau-ad-card">\n'
               '              {% if cfg.anuncio_bau_traseira %}\n'
               '                <img src="{{ arquivo_url(cfg.anuncio_bau_traseira) }}" alt="Baú traseira">\n'
               '              {% else %}\n'
               '                <div class="bau-ad-placeholder">Foto do baú - Direita</div>\n'
               '              {% endif %}\n'
               '              <strong>Lateral direita do baú</strong>\n'
               '            </article>\n'
               '          </div>\n'
               '\n'
               '          <div class="anuncio-info-grid">\n'
               '            <article>\n'
               '              <h3>Dimensões do adesivo</h3>\n'
               '              <p>{{ cfg.anuncio_dimensoes }}</p>\n'
               '            </article>\n'
               '            <article>\n'
               '              <h3>Pontos mensais</h3>\n'
               '              <p>{{ cfg.anuncio_pontos_mensais }}</p>\n'
               '            </article>\n'
               '            <article>\n'
               '              <h3>Abrangência da propaganda</h3>\n'
               '              <p>{{ cfg.anuncio_abrangencia }}</p>\n'
               '            </article>\n'
               '          </div>\n'
               '\n'
               '          <div class="anuncio-cta">\n'
               '            <h3>Coloque sua marca em movimento</h3>\n'
               '            <p>A COOPEX pode divulgar sua empresa nos baús dos cooperados, aumentando a exposição da '
               'sua marca nas rotas de entrega.</p>\n'
               "            <a class=\"btn primary\" target=\"_blank\" rel=\"noopener\" href=\"{{ url_for('anunciar_marca') }}\">Quero anunciar minha marca</a>\n"
               '          </div>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="trabalhe" class="page-section">\n'
               '      <div class="secao">\n'
               '        <div class="container trabalhe-grid">\n'
               '          <div class="work-info">\n'
               '            <span class="tag azul">Trabalhe conosco</span>\n'
               '            <h2>Envie seu currículo para a COOPEX</h2>\n'
               '            <p>Para realizar o cadastro, o candidato deve ter <strong>21 anos ou mais</strong> e '
               'possuir <strong>CNH definitiva há, no mínimo, 2 anos</strong>, com observação de <strong>atividade '
               'remunerada (EAR)</strong>. <strong>Não serão aceitas permissões para dirigir.</strong></p>\n'
               '\n'
               '            <div class="bau-box">\n'
               '              <h3>Baú recomendado</h3>\n'
               '              {% if cfg.foto_bau %}\n'
               '                <img class="bau-img" src="{{ arquivo_url(cfg.foto_bau) }}" alt="Foto do baú '
               'recomendado">\n'
               '              {% else %}\n'
               '                <div class="bau-placeholder">Espaço para foto do baú</div>\n'
               '              {% endif %}\n'
               '              <div class="bau-details">\n'
               '                <p><strong>Dimensões:</strong> {{ cfg.bau_dimensoes }}</p>\n'
               '                <p><strong>Cor:</strong> {{ cfg.bau_cor }}</p>\n'
               '              </div>\n'
               '            </div>\n'
               '\n'
               '            <div class="docs-box">\n'
               '              <h3>Documentos necessários para entrevista</h3>\n'
               '              <ul class="docs-list">\n'
               "                {% set docs = cfg.documentos_entrevista.replace(';', '\\n') %}\n"
               "                {% for doc in docs.split('\\n') if doc.strip() %}\n"
               '                  <li>{{ doc.strip() }}</li>\n'
               '                {% endfor %}\n'
               '              </ul>\n'
               '            </div>\n'
               '          </div>\n'
               '\n'
               '          <form class="work-form" method="post" enctype="multipart/form-data" action="{{ '
               'url_for(\'enviar_curriculo\') }}">\n'
               '            <h3>Cadastro do candidato</h3>\n'
               '\n'
               '            <label>Nome completo\n'
               '              <input name="nome_completo" required autocomplete="name">\n'
               '            </label>\n'
               '\n'
               '            <label>Data de nascimento\n'
               '              <input name="data_nascimento" type="date" required>\n'
               '            </label>\n'
               '\n'
               '            <label>Grau de escolaridade\n'
               '              <select name="escolaridade" required>\n'
               '                <option value="">Selecione</option>\n'
               '                <option>Ensino fundamental incompleto</option>\n'
               '                <option>Ensino fundamental completo</option>\n'
               '                <option>Ensino médio incompleto</option>\n'
               '                <option>Ensino médio completo</option>\n'
               '                <option>Ensino superior incompleto</option>\n'
               '                <option>Ensino superior completo</option>\n'
               '              </select>\n'
               '            </label>\n'
               '\n'
               '            <label>E-mail\n'
               '              <input name="email" type="email" required autocomplete="email">\n'
               '            </label>\n'
               '\n'
               '            <label>Currículo\n'
               '              <input name="curriculo" type="file" accept=".pdf,.doc,.docx,image/*" required>\n'
               '            </label>\n'
               '\n'
               '            <label class="check-line">\n'
               '              <input name="atividade_remunerada" type="checkbox" required>\n'
               '              <span>Confirmo que possuo atividade remunerada na CNH.</span>\n'
               '            </label>\n'
               '\n'
               '            <button class="btn primary full" type="submit">Enviar currículo</button>\n'
               '            <small class="form-note">O sistema bloqueia envio para menor de 21 anos ou sem atividade '
               'remunerada marcada.</small>\n'
               '          </form>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '\n'
               '    <section id="contato" class="page-section">\n'
               '      <div class="secao contato">\n'
               '        <div class="container contato-grid">\n'
               '          <div>\n'
               '            <span class="tag azul">Contato</span>\n'
               '            <h2>Fale com a COOPEX</h2>\n'
               '            <p>Todos os canais ficam organizados para o cliente entrar em contato rapidamente.</p>\n'
               '            <div class="contact-list">\n'
               '              <a href="https://wa.me/55{{ cfg.whatsapp|replace(\' \', \'\')|replace(\'(\', '
               '\'\')|replace(\')\', \'\')|replace(\'-\', \'\') }}" target="_blank" '
               'rel="noopener"><span>☎</span><strong>WhatsApp</strong><small>{{ cfg.telefone }}</small></a>\n'
               '              <a href="https://instagram.com/{{ cfg.instagram|replace(\'@\',\'\') }}" target="_blank" '
               'rel="noopener"><span>◎</span><strong>Instagram</strong><small>@{{ cfg.instagram|replace(\'@\',\'\') '
               '}}</small></a>\n'
               '              <a href="mailto:{{ cfg.email }}"><span>✉</span><strong>E-mail</strong><small>{{ '
               'cfg.email }}</small></a>\n'
               '              <div><span>📍</span><strong>Endereço</strong><small>{{ cfg.endereco }}</small></div>\n'
               '            </div>\n'
               '          </div>\n'
               '          <div class="contato-card">\n'
               '            <h3>Atendimento comercial</h3>\n'
               '            <p>Solicite uma proposta para entregas avulsas, entregador fixo ou operação '
               'personalizada.</p>\n'
               '            <button class="btn primary full" type="button" onclick="abrirSolicitacao()">Solicitar '
               'entrega agora</button>\n'
               '          </div>\n'
               '\n'
               '          <div class="mapa-card">\n'
               '            <iframe\n'
               '              src="{{ cfg.mapa_embed_url }}"\n'
               '              loading="lazy"\n'
               '              referrerpolicy="no-referrer-when-downgrade"\n'
               '              title="Mapa da COOPEX">\n'
               '            </iframe>\n'
               '          </div>\n'
               '        </div>\n'
               '      </div>\n'
               '    </section>\n'
               '  </main>\n'
               '\n'
               '  <button class="floating-delivery" type="button" onclick="abrirSolicitacao()" aria-label="Solicitar '
               'entrega">\n'
               '    <span>🛵</span>\n'
               '    <strong>Solicitar entrega</strong>\n'
               '  </button>\n'
               '\n'
               '  <div id="modalSolicitacao" class="modal-solicitacao" aria-hidden="true">\n'
               '    <div class="modal-card">\n'
               '      <div class="iframe-top">\n'
               '        <strong>Sistema de solicitação COOPEX</strong>\n'
               '        <div>\n'
               '          <a class="mini-link" target="_blank" rel="noopener" href="{{ cfg.link_solicitar_entrega '
               '}}">Abrir em nova aba</a>\n'
               '          <button class="mini-btn" type="button" onclick="fecharSolicitacao()">Fechar</button>\n'
               '        </div>\n'
               '      </div>\n'
               '      <iframe id="iframeSolicitacao" data-src="{{ cfg.link_solicitar_entrega }}" title="Solicitar '
               'entrega COOPEX"></iframe>\n'
               '    </div>\n'
               '  </div>\n'
               '\n'
               '  <footer class="footer-royal">\n'
               '    <div class="container footer-royal-grid">\n'
               '      <a class="footer-policy" href="{{ url_for(\'politica_privacidade\') }}">\n'
               '        PRIVACIDADE E SEGURANÇA\n'
               '      </a>\n'
               '\n'
               '      <div class="footer-logos">\n'
               '        <img class="footer-logo-coopex" src="{{ url_for(\'static\', '
               'filename=\'img/coopex-nome-entregas.png\') }}" alt="COOPEX Entregas">\n'
               '        <img class="footer-logo-somos" src="{{ url_for(\'static\', filename=\'img/somos-coop.png\') '
               '}}" alt="Somos Coop">\n'
               '      </div>\n'
               '\n'
               '      <span class="footer-copy">Coopex Entregas © Todos os direitos reservados 2002</span>\n'
               '    </div>\n'
               '  </footer>\n'
               '\n'
               '  <script src="{{ url_for(\'static\', filename=\'site.js\') }}"></script>\n'
               '\n'
               '  <style>\n'
               '\n'
               '\n'
               '\n'
               '    .texto-sobre-admin{\n'
               '      text-align:justify;\n'
               '      text-justify:inter-word;\n'
               '      white-space:pre-line;\n'
               '      line-height:1.78;\n'
               '      color:#40546f;\n'
               '      font-size:18px;\n'
               '      max-width:780px;\n'
               '    }\n'
               '\n'
               '    .texto-sobre-admin::first-line{\n'
               '      font-weight:900;\n'
               '      color:#062a59;\n'
               '    }\n'
               '\n'
               '    .stats-modern{\n'
               '      display:grid;\n'
               '      gap:16px;\n'
               '    }\n'
               '\n'
               '    .stats-modern .stat-card{\n'
               '      position:relative;\n'
               '      overflow:hidden;\n'
               '      min-height:128px;\n'
               '      border-radius:28px;\n'
               '      padding:22px 22px 20px 86px;\n'
               '      background:linear-gradient(135deg,#ffffff 0%,#f2f8ff 100%);\n'
               '      border:1px solid #d7e8ff;\n'
               '      box-shadow:0 16px 34px rgba(3,37,92,.10);\n'
               '    }\n'
               '\n'
               '    .stats-modern .stat-card::before{\n'
               '      content:"";\n'
               '      position:absolute;\n'
               '      inset:0 auto 0 0;\n'
               '      width:7px;\n'
               '      background:linear-gradient(180deg,#0047b8,#00b86b);\n'
               '    }\n'
               '\n'
               '    .stats-modern .stat-icon{\n'
               '      position:absolute;\n'
               '      left:22px;\n'
               '      top:24px;\n'
               '      width:46px;\n'
               '      height:46px;\n'
               '      display:flex;\n'
               '      align-items:center;\n'
               '      justify-content:center;\n'
               '      border-radius:16px;\n'
               '      background:#e8f2ff;\n'
               '      color:#0047b8;\n'
               '      font-size:25px;\n'
               '      box-shadow:inset 0 0 0 1px #d7e8ff;\n'
               '    }\n'
               '\n'
               '    .stats-modern .stat-card strong{\n'
               '      display:block;\n'
               '      font-size:25px;\n'
               '      line-height:1.1;\n'
               '      color:#0047b8;\n'
               '      margin-bottom:7px;\n'
               '      letter-spacing:-.3px;\n'
               '    }\n'
               '\n'
               '    .stats-modern .stat-card small{\n'
               '      display:block;\n'
               '      color:#4b6382;\n'
               '      font-size:15px;\n'
               '      line-height:1.42;\n'
               '      font-weight:800;\n'
               '    }\n'
               '\n'
               '\n'
               '    .footer-royal{\n'
               '      background:linear-gradient(90deg,#003c9e,#0057d9);\n'
               '      color:#fff;\n'
               '      border-top:1px solid rgba(255,255,255,.18);\n'
               '      padding:14px 0;\n'
               '      box-shadow:0 -8px 24px rgba(3,37,92,.16);\n'
               '    }\n'
               '\n'
               '    .footer-royal-grid{\n'
               '      display:grid;\n'
               '      grid-template-columns:1fr auto 1fr;\n'
               '      align-items:center;\n'
               '      gap:18px;\n'
               '      min-height:54px;\n'
               '    }\n'
               '\n'
               '    .footer-policy{\n'
               '      justify-self:start;\n'
               '      color:#fff;\n'
               '      font-weight:800;\n'
               '      font-size:12px;\n'
               '      text-align:left;\n'
               '      line-height:1.25;\n'
               '      opacity:.96;\n'
               '    }\n'
               '\n'
               '    .footer-policy:hover{\n'
               '      text-decoration:underline;\n'
               '    }\n'
               '\n'
               '    .footer-logos{\n'
               '      justify-self:center;\n'
               '      display:flex;\n'
               '      align-items:center;\n'
               '      justify-content:center;\n'
               '      gap:16px;\n'
               '    }\n'
               '\n'
               '    .footer-logo-somos{\n'
               '      height:34px;\n'
               '      width:auto;\n'
               '      object-fit:contain;\n'
               '      display:block;\n'
               '      filter:drop-shadow(0 3px 8px rgba(0,0,0,.22));\n'
               '    }\n'
               '\n'
               '    .footer-logo-coopex{\n'
               '      height:42px;\n'
               '      width:auto;\n'
               '      object-fit:contain;\n'
               '      display:block;\n'
               '      filter:drop-shadow(0 4px 8px rgba(0,0,0,.28));\n'
               '    }\n'
               '\n'
               '    .footer-copy{\n'
               '      justify-self:end;\n'
               '      color:#fff;\n'
               '      font-size:13px;\n'
               '      font-weight:700;\n'
               '      text-align:right;\n'
               '      white-space:nowrap;\n'
               '      opacity:.96;\n'
               '    }\n'
               '\n'
               '    .selo-utilidade-box{\n'
               '      margin-top:22px;\n'
               '      display:flex;\n'
               '      align-items:center;\n'
               '      gap:14px;\n'
               '      width:min(100%,560px);\n'
               '      padding:14px 16px;\n'
               '      border-radius:22px;\n'
               '      background:rgba(255,255,255,.86);\n'
               '      border:1px solid rgba(0,71,184,.14);\n'
               '      box-shadow:0 16px 32px rgba(3,37,92,.12);\n'
               '      backdrop-filter:blur(7px);\n'
               '    }\n'
               '\n'
               '    .selo-utilidade-box img{\n'
               '      width:92px;\n'
               '      height:92px;\n'
               '      object-fit:contain;\n'
               '      flex:0 0 auto;\n'
               '      filter:drop-shadow(0 8px 12px rgba(0,0,0,.18));\n'
               '    }\n'
               '\n'
               '    .selo-utilidade-box strong{\n'
               '      display:block;\n'
               '      color:#003c9e;\n'
               '      font-size:18px;\n'
               '      line-height:1.1;\n'
               '      font-weight:900;\n'
               '      text-transform:uppercase;\n'
               '      letter-spacing:.4px;\n'
               '      margin-bottom:5px;\n'
               '    }\n'
               '\n'
               '    .selo-utilidade-box p{\n'
               '      margin:0;\n'
               '      color:#0b2d5d;\n'
               '      font-size:15px;\n'
               '      line-height:1.35;\n'
               '      font-weight:800;\n'
               '    }\n'
               '\n'
               '    .partner-carousel-area{\n'
               '      position:relative;\n'
               '      display:grid;\n'
               '      grid-template-columns:60px minmax(0,1fr) 60px;\n'
               '      align-items:center;\n'
               '      gap:12px;\n'
               '      margin-top:24px;\n'
               '      width:100%;\n'
               '    }\n'
               '\n'
               '    .partner-carousel{\n'
               '      overflow-x:auto !important;\n'
               '      overflow-y:hidden !important;\n'
               '      scroll-behavior:smooth;\n'
               '      scrollbar-width:none;\n'
               '      -ms-overflow-style:none;\n'
               '      padding:30px 18px !important;\n'
               '      cursor:grab;\n'
               '      user-select:none;\n'
               '    }\n'
               '\n'
               '    .partner-carousel::-webkit-scrollbar{\n'
               '      display:none;\n'
               '    }\n'
               '\n'
               '    .partner-carousel.dragging{\n'
               '      cursor:grabbing;\n'
               '      scroll-behavior:auto;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner-track{\n'
               '      animation:none !important;\n'
               '      transform:none !important;\n'
               '      display:flex !important;\n'
               '      flex-wrap:nowrap !important;\n'
               '      gap:30px !important;\n'
               '      width:max-content !important;\n'
               '      min-width:max-content !important;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner{\n'
               '      flex:0 0 380px !important;\n'
               '      width:380px !important;\n'
               '      min-width:380px !important;\n'
               '      min-height:280px !important;\n'
               '      padding:30px !important;\n'
               '      border-radius:30px !important;\n'
               '      display:flex !important;\n'
               '      align-items:center !important;\n'
               '      justify-content:center !important;\n'
               '      box-shadow:0 16px 34px rgba(3,37,92,.14) !important;\n'
               '      transition:transform .18s ease, box-shadow .18s ease;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner:hover{\n'
               '      transform:translateY(-5px) scale(1.02);\n'
               '      box-shadow:0 24px 48px rgba(3,37,92,.20) !important;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner img{\n'
               '      max-width:320px !important;\n'
               '      max-height:170px !important;\n'
               '      width:auto !important;\n'
               '      height:auto !important;\n'
               '      object-fit:contain !important;\n'
               '      pointer-events:none;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner-placeholder{\n'
               '      width:150px !important;\n'
               '      height:150px !important;\n'
               '      border-radius:32px !important;\n'
               '      font-size:44px !important;\n'
               '      pointer-events:none;\n'
               '    }\n'
               '\n'
               '    .partner-carousel .partner span{\n'
               '      font-size:18px !important;\n'
               '      font-weight:900 !important;\n'
               '      margin-top:12px;\n'
               '      text-align:center;\n'
               '      pointer-events:none;\n'
               '    }\n'
               '\n'
               '    .partner-arrow{\n'
               '      width:56px;\n'
               '      height:56px;\n'
               '      border-radius:50%;\n'
               '      border:1px solid #dbeafe;\n'
               '      background:#fff;\n'
               '      color:#0047b8;\n'
               '      font-size:40px;\n'
               '      line-height:1;\n'
               '      font-weight:900;\n'
               '      cursor:pointer;\n'
               '      box-shadow:0 12px 28px rgba(3,37,92,.16);\n'
               '      display:flex;\n'
               '      align-items:center;\n'
               '      justify-content:center;\n'
               '      z-index:20;\n'
               '      transition:transform .15s ease, background .15s ease, color .15s ease;\n'
               '    }\n'
               '\n'
               '    .partner-arrow:hover{\n'
               '      background:#0047b8;\n'
               '      color:#fff;\n'
               '      transform:scale(1.07);\n'
               '    }\n'
               '\n'
               '    @media(max-width:760px){\n'
               '\n'
               '\n'
               '      .texto-sobre-admin{\n'
               '        font-size:16px;\n'
               '        line-height:1.68;\n'
               '      }\n'
               '\n'
               '      .stats-modern .stat-card{\n'
               '        min-height:auto;\n'
               '        padding:18px 18px 18px 74px;\n'
               '      }\n'
               '\n'
               '      .stats-modern .stat-icon{\n'
               '        left:18px;\n'
               '        top:18px;\n'
               '        width:42px;\n'
               '        height:42px;\n'
               '        font-size:22px;\n'
               '      }\n'
               '\n'
               '      .stats-modern .stat-card strong{\n'
               '        font-size:21px;\n'
               '      }\n'
               '\n'
               '      .stats-modern .stat-card small{\n'
               '        font-size:14px;\n'
               '      }\n'
               '\n'
               '\n'
               '      .footer-royal-grid{\n'
               '        grid-template-columns:1fr;\n'
               '        justify-items:center;\n'
               '        text-align:center;\n'
               '        gap:10px;\n'
               '      }\n'
               '\n'
               '      .footer-policy{\n'
               '        justify-self:center;\n'
               '        text-align:center;\n'
               '        font-size:11px;\n'
               '      }\n'
               '\n'
               '      .footer-logos{\n'
               '        justify-self:center;\n'
               '        justify-content:center;\n'
               '        min-width:0;\n'
               '      }\n'
               '\n'
               '      .footer-logo-somos{\n'
               '        height:30px;\n'
               '      }\n'
               '\n'
               '      .footer-logo-coopex{\n'
               '        height:38px;\n'
               '      }\n'
               '\n'
               '      .footer-copy{\n'
               '        justify-self:center;\n'
               '        text-align:center;\n'
               '        white-space:normal;\n'
               '        font-size:12px;\n'
               '      }\n'
               '\n'
               '\n'
               '      .selo-utilidade-box{\n'
               '        align-items:flex-start;\n'
               '        padding:12px;\n'
               '        gap:10px;\n'
               '      }\n'
               '\n'
               '      .selo-utilidade-box img{\n'
               '        width:70px;\n'
               '        height:70px;\n'
               '      }\n'
               '\n'
               '      .selo-utilidade-box strong{\n'
               '        font-size:15px;\n'
               '      }\n'
               '\n'
               '      .selo-utilidade-box p{\n'
               '        font-size:13px;\n'
               '      }\n'
               '\n'
               '      .partner-carousel-area{\n'
               '        grid-template-columns:44px minmax(0,1fr) 44px;\n'
               '        gap:6px;\n'
               '      }\n'
               '\n'
               '      .partner-carousel{\n'
               '        padding:20px 8px !important;\n'
               '      }\n'
               '\n'
               '      .partner-carousel .partner{\n'
               '        flex-basis:260px !important;\n'
               '        width:260px !important;\n'
               '        min-width:260px !important;\n'
               '        min-height:210px !important;\n'
               '        padding:20px !important;\n'
               '      }\n'
               '\n'
               '      .partner-carousel .partner img{\n'
               '        max-width:220px !important;\n'
               '        max-height:120px !important;\n'
               '      }\n'
               '\n'
               '      .partner-carousel .partner span{\n'
               '        font-size:15px !important;\n'
               '      }\n'
               '\n'
               '      .partner-arrow{\n'
               '        width:42px;\n'
               '        height:42px;\n'
               '        font-size:30px;\n'
               '      }\n'
               '    }\n'
               '  </style>\n'
               '\n'
               '  <script>\n'
               '    (function(){\n'
               '      let autoParceiros = null;\n'
               '\n'
               '      function carousel(){\n'
               "        return document.getElementById('partnerCarousel');\n"
               '      }\n'
               '\n'
               '      function track(){\n'
               "        return document.getElementById('partnerTrack');\n"
               '      }\n'
               '\n'
               '      function passo(){\n'
               '        const car = carousel();\n'
               '        if (!car) return 420;\n'
               '\n'
               "        const card = car.querySelector('.partner');\n"
               '        if (!card) return 420;\n'
               '\n'
               '        const gap = 30;\n'
               '        return card.getBoundingClientRect().width + gap;\n'
               '      }\n'
               '\n'
               '      function mover(direcao){\n'
               '        const car = carousel();\n'
               '        if (!car) return;\n'
               '\n'
               '        pararAuto();\n'
               '        car.scrollBy({\n'
               '          left: direcao * passo(),\n'
               "          behavior: 'smooth'\n"
               '        });\n'
               '\n'
               '        setTimeout(iniciarAuto, 2500);\n'
               '      }\n'
               '\n'
               '      function pararAuto(){\n'
               '        if (autoParceiros) {\n'
               '          clearInterval(autoParceiros);\n'
               '          autoParceiros = null;\n'
               '        }\n'
               '      }\n'
               '\n'
               '      function iniciarAuto(){\n'
               '        const car = carousel();\n'
               '        const tr = track();\n'
               '        if (!car || !tr) return;\n'
               '\n'
               '        pararAuto();\n'
               '\n'
               '        autoParceiros = setInterval(function(){\n'
               '          const metade = tr.scrollWidth / 2;\n'
               '\n'
               '          if (metade > 0 && car.scrollLeft >= metade - car.clientWidth - 5) {\n'
               '            car.scrollLeft = 0;\n'
               '          } else {\n'
               '            car.scrollLeft += 1;\n'
               '          }\n'
               '        }, 25);\n'
               '      }\n'
               '\n'
               '      function iniciarArraste(){\n'
               '        const car = carousel();\n'
               '        if (!car) return;\n'
               '\n'
               '        let down = false;\n'
               '        let startX = 0;\n'
               '        let startScroll = 0;\n'
               '        let moved = false;\n'
               '\n'
               "        car.addEventListener('mousedown', function(e){\n"
               '          down = true;\n'
               '          moved = false;\n'
               '          startX = e.pageX;\n'
               '          startScroll = car.scrollLeft;\n'
               "          car.classList.add('dragging');\n"
               '          pararAuto();\n'
               '        });\n'
               '\n'
               "        window.addEventListener('mousemove', function(e){\n"
               '          if (!down) return;\n'
               '          const dx = e.pageX - startX;\n'
               '          if (Math.abs(dx) > 5) moved = true;\n'
               '          car.scrollLeft = startScroll - dx;\n'
               '        });\n'
               '\n'
               "        window.addEventListener('mouseup', function(){\n"
               '          if (!down) return;\n'
               '          down = false;\n'
               "          car.classList.remove('dragging');\n"
               '          setTimeout(iniciarAuto, 2500);\n'
               '        });\n'
               '\n'
               "        car.addEventListener('click', function(e){\n"
               '          if (moved) {\n'
               '            e.preventDefault();\n'
               '            e.stopPropagation();\n'
               '          }\n'
               '        }, true);\n'
               '\n'
               "        car.addEventListener('mouseenter', pararAuto);\n"
               "        car.addEventListener('mouseleave', iniciarAuto);\n"
               '      }\n'
               '\n'
               "      document.addEventListener('DOMContentLoaded', function(){\n"
               "        const left = document.querySelector('.partner-arrow-left');\n"
               "        const right = document.querySelector('.partner-arrow-right');\n"
               '\n'
               '        if (left) {\n'
               "          left.addEventListener('click', function(e){\n"
               '            e.preventDefault();\n'
               '            e.stopPropagation();\n'
               '            mover(-1);\n'
               '          });\n'
               '        }\n'
               '\n'
               '        if (right) {\n'
               "          right.addEventListener('click', function(e){\n"
               '            e.preventDefault();\n'
               '            e.stopPropagation();\n'
               '            mover(1);\n'
               '          });\n'
               '        }\n'
               '\n'
               '        iniciarArraste();\n'
               '        iniciarAuto();\n'
               '      });\n'
               '    })();\n'
               '  </script>\n'
               '\n'
               '</body>\n'
               '</html>\n',
 'instagram_card.html': '<!doctype html>\n'
                        '<html lang="pt-BR">\n'
                        '<head>\n'
                        '  <meta charset="utf-8">\n'
                        '  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                        "  <title>{{ card.card_nome or 'COOPEX Entregas' }}</title>\n"
                        '  <meta name="description" content="{{ card.card_bio or \'\' }}">\n'
                        '\n'
                        '  <style>\n'
                        '    :root{\n'
                        "      --primary:{{ card.card_cor_primaria or '#0047B8' }};\n"
                        "      --secondary:{{ card.card_cor_secundaria or '#FFFFFF' }};\n"
                        "      --text:{{ card.card_cor_texto or '#FFFFFF' }};\n"
                        "      --btn:{{ card.card_cor_botao or '#FFFFFF' }};\n"
                        "      --btnText:{{ card.card_cor_texto_botao or '#0047B8' }};\n"
                        '    }\n'
                        '\n'
                        '    *{box-sizing:border-box}\n'
                        '\n'
                        '    html,body{\n'
                        '      min-height:100%;\n'
                        '      margin:0;\n'
                        '      font-family:Arial,Helvetica,sans-serif;\n'
                        '    }\n'
                        '\n'
                        '    body{\n'
                        '      background:var(--primary);\n'
                        '      color:var(--text);\n'
                        '      display:flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '      padding:16px;\n'
                        '    }\n'
                        '\n'
                        '    .page{\n'
                        '      width:min(430px,100%);\n'
                        '      min-height:760px;\n'
                        '      position:relative;\n'
                        '      overflow:hidden;\n'
                        '      border-radius:30px;\n'
                        '      padding:28px 24px 24px;\n'
                        '      background:linear-gradient(145deg,var(--primary),#002b72);\n'
                        '      box-shadow:0 25px 70px rgba(0,0,0,.28);\n'
                        '    }\n'
                        '\n'
                        '    .page::before{\n'
                        '      content:"";\n'
                        '      position:absolute;\n'
                        '      inset:-25% -35% auto auto;\n'
                        '      width:90%;\n'
                        '      height:52%;\n'
                        '      background:var(--secondary);\n'
                        '      border-radius:0 0 0 80%;\n'
                        '      opacity:.98;\n'
                        '      transform:rotate(-8deg);\n'
                        '    }\n'
                        '\n'
                        '    .page::after{\n'
                        '      content:"";\n'
                        '      position:absolute;\n'
                        '      left:-35%;\n'
                        '      bottom:-26%;\n'
                        '      width:105%;\n'
                        '      height:55%;\n'
                        '      background:var(--secondary);\n'
                        '      border-radius:0 90% 0 0;\n'
                        '      opacity:.98;\n'
                        '      transform:rotate(-7deg);\n'
                        '    }\n'
                        '\n'
                        "    {% if card.card_estilo == 'limpo' %}\n"
                        '    .page{\n'
                        '      background:linear-gradient(180deg,var(--primary),#033b93);\n'
                        '    }\n'
                        '\n'
                        '    .page::before,\n'
                        '    .page::after{\n'
                        '      opacity:.18;\n'
                        '    }\n'
                        '    {% endif %}\n'
                        '\n'
                        "    {% if card.card_estilo == 'vidro' %}\n"
                        '    .page{\n'
                        '      background:radial-gradient(circle at top,var(--secondary),transparent '
                        '28%),linear-gradient(145deg,var(--primary),#00245f);\n'
                        '    }\n'
                        '\n'
                        '    .page::before,\n'
                        '    .page::after{\n'
                        '      filter:blur(1px);\n'
                        '      opacity:.3;\n'
                        '    }\n'
                        '    {% endif %}\n'
                        '\n'
                        '    {% if card.card_fundo_imagem %}\n'
                        '    .page{\n'
                        "      background-image:linear-gradient(rgba(0,36,95,.72),rgba(0,36,95,.84)),url('{{ "
                        "arquivo_url(card.card_fundo_imagem) }}');\n"
                        '      background-size:cover;\n'
                        '      background-position:center;\n'
                        '    }\n'
                        '    {% endif %}\n'
                        '\n'
                        '    .content{\n'
                        '      position:relative;\n'
                        '      z-index:2;\n'
                        '      text-align:center;\n'
                        '      min-height:700px;\n'
                        '      display:flex;\n'
                        '      flex-direction:column;\n'
                        '    }\n'
                        '\n'
                        '    .top-logo{\n'
                        '      height:54px;\n'
                        '      margin-bottom:10px;\n'
                        '      display:flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '    }\n'
                        '\n'
                        '    .top-logo img{\n'
                        '      max-height:54px;\n'
                        '      max-width:170px;\n'
                        '      object-fit:contain;\n'
                        '      filter:drop-shadow(0 8px 18px rgba(0,0,0,.25));\n'
                        '    }\n'
                        '\n'
                        '    .avatar-wrap{\n'
                        '      width:118px;\n'
                        '      height:118px;\n'
                        '      margin:8px auto 14px;\n'
                        '      border-radius:50%;\n'
                        '      padding:5px;\n'
                        '      background:linear-gradient(135deg,var(--secondary),rgba(255,255,255,.5));\n'
                        '      box-shadow:0 12px 26px rgba(0,0,0,.22);\n'
                        '    }\n'
                        '\n'
                        '    .avatar{\n'
                        '      width:100%;\n'
                        '      height:100%;\n'
                        '      border-radius:50%;\n'
                        '      overflow:hidden;\n'
                        '      background:rgba(255,255,255,.2);\n'
                        '      display:flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '      color:var(--btnText);\n'
                        '      font-size:42px;\n'
                        '      font-weight:900;\n'
                        '    }\n'
                        '\n'
                        '    .avatar img{\n'
                        '      width:100%;\n'
                        '      height:100%;\n'
                        '      object-fit:cover;\n'
                        '    }\n'
                        '\n'
                        '    .name{\n'
                        "      font-family:Georgia,'Times New Roman',serif;\n"
                        '      font-size:32px;\n'
                        '      line-height:1.08;\n'
                        '      margin:0;\n'
                        '      text-shadow:0 3px 12px rgba(0,0,0,.24);\n'
                        '    }\n'
                        '\n'
                        '    .desc{\n'
                        '      margin:7px 0 0;\n'
                        '      font-size:14px;\n'
                        '      font-weight:700;\n'
                        '      opacity:.92;\n'
                        '    }\n'
                        '\n'
                        '    .bio{\n'
                        '      margin:12px auto 8px;\n'
                        '      max-width:330px;\n'
                        '      font-size:14px;\n'
                        '      line-height:1.45;\n'
                        '      opacity:.95;\n'
                        '    }\n'
                        '\n'
                        '    .location{\n'
                        '      display:inline-flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '      gap:7px;\n'
                        '      margin:4px auto 18px;\n'
                        '      padding:8px 13px;\n'
                        '      border-radius:999px;\n'
                        '      background:rgba(255,255,255,.14);\n'
                        '      border:1px solid rgba(255,255,255,.25);\n'
                        '      color:var(--text);\n'
                        '      text-decoration:none;\n'
                        '      font-size:13px;\n'
                        '      font-weight:800;\n'
                        '      backdrop-filter:blur(8px);\n'
                        '    }\n'
                        '\n'
                        '    .links{\n'
                        '      display:flex;\n'
                        '      flex-direction:column;\n'
                        '      gap:13px;\n'
                        '      margin-top:4px;\n'
                        '    }\n'
                        '\n'
                        '    .link-btn{\n'
                        '      min-height:54px;\n'
                        '      border-radius:999px;\n'
                        '      background:linear-gradient(135deg,var(--btn),rgba(255,255,255,.88));\n'
                        '      color:var(--btnText);\n'
                        '      text-decoration:none;\n'
                        '      display:grid;\n'
                        '      grid-template-columns:46px 1fr 28px;\n'
                        '      align-items:center;\n'
                        '      padding:8px 14px;\n'
                        '      box-shadow:0 12px 28px rgba(0,0,0,.20);\n'
                        '      font-weight:900;\n'
                        '      border:1px solid rgba(255,255,255,.45);\n'
                        '      transition:.18s transform,.18s box-shadow;\n'
                        '    }\n'
                        '\n'
                        '    .link-btn:active{\n'
                        '      transform:scale(.98);\n'
                        '    }\n'
                        '\n'
                        '    .link-icon{\n'
                        '      width:38px;\n'
                        '      height:38px;\n'
                        '      border-radius:50%;\n'
                        '      display:flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '      background:rgba(0,71,184,.12);\n'
                        '      overflow:hidden;\n'
                        '      color:var(--btnText);\n'
                        '      font-size:18px;\n'
                        '      font-weight:900;\n'
                        '    }\n'
                        '\n'
                        '    .link-icon img{\n'
                        '      width:100%;\n'
                        '      height:100%;\n'
                        '      object-fit:cover;\n'
                        '    }\n'
                        '\n'
                        '    .link-main{\n'
                        '      text-align:left;\n'
                        '      line-height:1.12;\n'
                        '    }\n'
                        '\n'
                        '    .link-title{\n'
                        '      display:block;\n'
                        '      font-size:16px;\n'
                        '    }\n'
                        '\n'
                        '    .link-sub{\n'
                        '      display:block;\n'
                        '      font-size:11px;\n'
                        '      margin-top:3px;\n'
                        '      opacity:.72;\n'
                        '    }\n'
                        '\n'
                        '    .video-box{\n'
                        '      margin:16px 0 0;\n'
                        '      border-radius:20px;\n'
                        '      overflow:hidden;\n'
                        '      background:#000;\n'
                        '      box-shadow:0 12px 30px rgba(0,0,0,.24);\n'
                        '    }\n'
                        '\n'
                        '    .video-box video{\n'
                        '      width:100%;\n'
                        '      display:block;\n'
                        '      max-height:260px;\n'
                        '    }\n'
                        '\n'
                        '    .footer{\n'
                        '      margin-top:auto;\n'
                        '      padding-top:18px;\n'
                        '      font-size:12px;\n'
                        '      opacity:.78;\n'
                        '    }\n'
                        '\n'
                        '    .badge{\n'
                        '      position:absolute;\n'
                        '      right:16px;\n'
                        '      bottom:16px;\n'
                        '      z-index:3;\n'
                        '      width:34px;\n'
                        '      height:34px;\n'
                        '      border-radius:50%;\n'
                        '      background:var(--secondary);\n'
                        '      color:var(--btnText);\n'
                        '      display:flex;\n'
                        '      align-items:center;\n'
                        '      justify-content:center;\n'
                        '      font-size:17px;\n'
                        '      box-shadow:0 8px 18px rgba(0,0,0,.2);\n'
                        '    }\n'
                        '\n'
                        '    @media(max-width:480px){\n'
                        '      body{\n'
                        '        padding:0;\n'
                        '      }\n'
                        '\n'
                        '      .page{\n'
                        '        border-radius:0;\n'
                        '        width:100%;\n'
                        '        min-height:100svh;\n'
                        '        padding-top:30px;\n'
                        '      }\n'
                        '\n'
                        '      .content{\n'
                        '        min-height:calc(100svh - 54px);\n'
                        '      }\n'
                        '\n'
                        '      .name{\n'
                        '        font-size:29px;\n'
                        '      }\n'
                        '    }\n'
                        '  </style>\n'
                        '</head>\n'
                        '\n'
                        '<body>\n'
                        '  <main class="page">\n'
                        '    <section class="content">\n'
                        '\n'
                        '      {% if card.card_logo %}\n'
                        '        <div class="top-logo">\n'
                        '          <img src="{{ arquivo_url(card.card_logo) }}" alt="Logo">\n'
                        '        </div>\n'
                        '      {% endif %}\n'
                        '\n'
                        '      <div class="avatar-wrap">\n'
                        '        <div class="avatar">\n'
                        '          {% if card.card_foto %}\n'
                        '            <img src="{{ arquivo_url(card.card_foto) }}" alt="{{ card.card_nome }}">\n'
                        '          {% else %}\n'
                        "            {{ (card.card_nome or 'C')[:1] }}\n"
                        '          {% endif %}\n'
                        '        </div>\n'
                        '      </div>\n'
                        '\n'
                        '      <h1 class="name">{{ card.card_nome }}</h1>\n'
                        '\n'
                        '      {% if card.card_descricao %}\n'
                        '        <p class="desc">{{ card.card_descricao }}</p>\n'
                        '      {% endif %}\n'
                        '\n'
                        '      {% if card.card_bio %}\n'
                        '        <p class="bio">{{ card.card_bio }}</p>\n'
                        '      {% endif %}\n'
                        '\n'
                        '      {% if card.card_localizacao %}\n'
                        '        <a class="location" href="{{ card.card_mapa_link or \'#\' }}" target="_blank" '
                        'rel="noopener">\n'
                        '          📍 {{ card.card_localizacao }}\n'
                        '        </a>\n'
                        '      {% endif %}\n'
                        '\n'
                        '      <div class="links">\n'
                        "        {% for l in links|sort(attribute='ordem') %}\n"
                        '          {% if l.ativo %}\n'
                        '            <a class="link-btn" href="{{ url_for(\'card_link_ir\', link_id=l.id) }}" '
                        'target="_blank" rel="noopener">\n'
                        '              <span class="link-icon">\n'
                        '                {% if l.icone %}\n'
                        '                  <img src="{{ arquivo_url(l.icone) }}" alt="{{ l.titulo }}">\n'
                        '                {% else %}\n'
                        '                  ↗\n'
                        '                {% endif %}\n'
                        '              </span>\n'
                        '\n'
                        '              <span class="link-main">\n'
                        '                <span class="link-title">{{ l.titulo }}</span>\n'
                        '                {% if l.subtitulo %}\n'
                        '                  <span class="link-sub">{{ l.subtitulo }}</span>\n'
                        '                {% endif %}\n'
                        '              </span>\n'
                        '\n'
                        '              <span>›</span>\n'
                        '            </a>\n'
                        '          {% endif %}\n'
                        '        {% endfor %}\n'
                        '      </div>\n'
                        '\n'
                        "      {% if card.card_mostrar_video == '1' and card.card_video %}\n"
                        '        <div class="video-box">\n'
                        '          <video controls playsinline preload="metadata" src="{{ arquivo_url(card.card_video) '
                        '}}"></video>\n'
                        '        </div>\n'
                        '      {% endif %}\n'
                        '\n'
                        '      <div class="footer">\n'
                        '      {{ card.card_nome }} • <span class="ano-atual"></span>\n'
                        '    </div>\n'
                        '\n'
                        '    <script>\n'
                        '      document.querySelectorAll(".ano-atual").forEach(function(el) {\n'
                        '        el.textContent = new Date().getFullYear();\n'
                        '      });\n'
                        '    </script>\n'
                        '    </section>\n'
                        '\n'
                        '  </main>\n'
                        '</body>\n'
                        '</html>\n',
 'politica_privacidade.html': '<!doctype html>\n'
                              '<html lang="pt-BR">\n'
                              '<head>\n'
                              '  <meta charset="utf-8">\n'
                              '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
                              '  <title>Política de Privacidade, Segurança e Termos de Responsabilidade - COOPEX '
                              'Entregas</title>\n'
                              '  <meta name="description" content="Conheça a Política de Privacidade da COOPEX Entregas e saiba como tratamos e protegemos seus dados pessoais, em conformidade com a LGPD.">\n'
                              '  <link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}?v=20261123b">\n'
                              '</head>\n'
                              '\n'
                              '<body>\n'
                              '  <main class="policy-page">\n'
                              '    <article class="container policy-card">\n'
                              '      <h1>Política de Privacidade, Segurança e Termos de Responsabilidade</h1>\n'
                              '\n'
                              '      <p>A COOPEX Entregas, Cooperativa de Trabalhadores de Entregas do Rio Grande do '
                              'Norte, valoriza a privacidade, a segurança das informações, a identificação adequada '
                              'dos cooperados e a transparência na prestação dos serviços. Esta política apresenta '
                              'regras sobre uso do site, tratamento de dados, solicitação de entregas, segurança na '
                              'coleta, transporte de mercadorias e responsabilidades relacionadas aos serviços '
                              'prestados por seus cooperados motofretistas.</p>\n'
                              '\n'
                              '      <h2>1. Coleta e uso de informações</h2>\n'
                              '      <p>As informações fornecidas pelos usuários em formulários, contatos, '
                              'solicitações de entrega, propostas comerciais ou envio de currículos poderão ser '
                              'utilizadas pela COOPEX Entregas para fins de atendimento, análise interna, retorno ao '
                              'solicitante, organização operacional, seleção de candidatos e execução dos serviços '
                              'solicitados.</p>\n'
                              '      <p>Poderão ser coletados dados como nome, telefone, e-mail, endereço, informações '
                              'da entrega, dados do remetente, dados do destinatário, observações do pedido, '
                              'documentos enviados voluntariamente e demais informações necessárias à execução do '
                              'serviço.</p>\n'
                              '\n'
                              '      <h2>2. Proteção dos dados</h2>\n'
                              '      <p>A COOPEX Entregas adota medidas razoáveis para proteger as informações '
                              'recebidas contra acesso não autorizado, uso indevido, perda, alteração ou divulgação '
                              'indevida. As informações não serão vendidas ou compartilhadas publicamente, salvo '
                              'quando necessário para a execução do serviço solicitado, cumprimento de obrigação '
                              'legal, proteção dos direitos da cooperativa ou mediante autorização do titular.</p>\n'
                              '\n'
                              '      <h2>3. Atuação da cooperativa</h2>\n'
                              '      <p>A COOPEX Entregas atua por meio de cooperados motofretistas organizados em '
                              'regime cooperativo, oferecendo soluções de entrega para empresas, estabelecimentos '
                              'comerciais, restaurantes, farmácias, escritórios e pessoas físicas, conforme '
                              'disponibilidade, demanda e organização operacional.</p>\n'
                              '      <p>Os cooperados atuam conforme normas internas, orientações operacionais, '
                              'estatuto, regimento, regras de segurança e demais normas aplicáveis à atividade de '
                              'motofrete.</p>\n'
                              '\n'
                              '      <h2>4. Segurança na identificação do entregador</h2>\n'
                              '      <p>A COOPEX Entregas somente se responsabiliza por coletas e entregas realizadas '
                              'por cooperados devidamente acionados pela cooperativa e enviados por seus canais '
                              'oficiais de atendimento, supervisão ou sistema operacional.</p>\n'
                              '      <p>O cliente, estabelecimento, remetente ou pessoa responsável pela guarda do '
                              'produto deve conferir a identificação do entregador antes de entregar qualquer '
                              'mercadoria, encomenda, documento, alimento ou produto.</p>\n'
                              '      <p>Os cooperados da COOPEX são orientados a atuar identificados, utilizando o '
                              'fardamento padrão da cooperativa, composto por camisa azul e calça preta, além de se '
                              'apresentarem de forma organizada e compatível com o serviço solicitado.</p>\n'
                              '      <p>Antes de liberar qualquer produto, recomendamos que o cliente, estabelecimento '
                              'ou responsável confirme:</p>\n'
                              '      <ul>\n'
                              '        <li>se a entrega foi realmente solicitada à COOPEX pelos canais oficiais;</li>\n'
                              '        <li>o nome do entregador enviado pela cooperativa;</li>\n'
                              '        <li>se o entregador está identificado com o padrão visual da COOPEX;</li>\n'
                              '        <li>se o entregador informa corretamente o nome do cliente, estabelecimento ou '
                              'destino da entrega;</li>\n'
                              '        <li>se há confirmação da solicitação junto à supervisão ou atendimento da '
                              'COOPEX, em caso de dúvida.</li>\n'
                              '      </ul>\n'
                              '      <p>A COOPEX Entregas não se responsabiliza por produtos, mercadorias, documentos '
                              'ou encomendas entregues a terceiros, entregadores não identificados, pessoas não '
                              'enviadas oficialmente pela cooperativa ou indivíduos que se apresentem indevidamente '
                              'como entregadores sem confirmação pelos canais oficiais da COOPEX.</p>\n'
                              '      <p>Caso o cliente, estabelecimento, colaborador ou responsável entregue o produto '
                              'a pessoa diversa daquela enviada pela cooperativa, sem a devida conferência de '
                              'identificação, a responsabilidade pela entrega indevida será de quem liberou o produto, '
                              'não cabendo à COOPEX ressarcimento por perda, extravio, dano, desvio ou qualquer '
                              'prejuízo decorrente dessa liberação.</p>\n'
                              '      <p>Em caso de dúvida sobre a identidade do entregador, o produto não deve ser '
                              'entregue. O responsável deve entrar em contato imediatamente com a COOPEX pelos canais '
                              'oficiais para confirmar o nome do cooperado designado para a coleta.</p>\n'
                              '\n'
                              '      <h2>5. Responsabilidade pelas informações da entrega</h2>\n'
                              '      <p>As entregas são realizadas de acordo com as informações fornecidas pelo '
                              'solicitante. É responsabilidade do cliente informar corretamente endereço, contato, '
                              'tipo de produto, valor aproximado, necessidade de cuidado especial, dados do remetente, '
                              'dados do destinatário e demais observações relevantes.</p>\n'
                              '      <p>A COOPEX Entregas não se responsabiliza por atrasos, insucessos na entrega, '
                              'custos adicionais ou devoluções decorrentes de endereço incorreto, ausência do '
                              'destinatário, telefone inválido, falta de referência, informações incompletas ou '
                              'mudança de destino após o início da rota.</p>\n'
                              '      <p>Caso seja necessário realizar nova tentativa de entrega, retorno ao '
                              'estabelecimento ou alteração de rota, poderá haver cobrança adicional conforme '
                              'distância, tempo gasto e condições operacionais.</p>\n'
                              '\n'
                              '      <h2>6. Transporte em baú fechado, limite de peso e segurança operacional</h2>\n'
                              '      <p>Por questões de segurança, padronização operacional e conformidade com as '
                              'normas de trânsito, a COOPEX Entregas realiza o transporte de mercadorias, encomendas e '
                              'produtos em baú devidamente fechado, sempre que o serviço exigir acondicionamento em '
                              'baú.</p>\n'
                              '      <p>A cooperativa não autoriza o transporte com baú aberto, mal fechado, com '
                              'produto para fora do compartimento, com excesso de peso, volume incompatível ou em '
                              'qualquer condição que comprometa a segurança do cooperado, da mercadoria, do trânsito '
                              'ou de terceiros.</p>\n'
                              '      <p>A Resolução CONTRAN nº 943/2022 estabelece requisitos mínimos de segurança '
                              'para o transporte remunerado de cargas em motocicleta e motoneta, incluindo regras '
                              'sobre dispositivos de transporte de carga, dimensões, instalação e segurança no '
                              'motofrete.</p>\n'
                              '      <p>Para preservação da segurança e padronização operacional, a COOPEX Entregas '
                              'adota como limite máximo de transporte o peso de até 30 kg, desde que o produto esteja '
                              'devidamente acondicionado, caiba integralmente no baú fechado e não ultrapasse as '
                              'condições seguras de transporte.</p>\n'
                              '      <p>Produtos que ultrapassem o peso máximo permitido pela cooperativa, que impeçam '
                              'o fechamento correto do baú, que fiquem expostos para fora do compartimento ou que '
                              'comprometam o equilíbrio da motocicleta poderão ser recusados pela COOPEX '
                              'Entregas.</p>\n'
                              '      <p>O transporte de carga incompatível em motocicleta pode ser enquadrado como '
                              'infração grave, com penalidade de multa e medidas administrativas cabíveis, conforme o '
                              'Código de Trânsito Brasileiro e o enquadramento aplicado pela autoridade de '
                              'trânsito.</p>\n'
                              '      <p>Caso o cliente, estabelecimento ou solicitante insista no transporte em '
                              'condição inadequada, com baú aberto, excesso de peso, embalagem incompatível ou risco '
                              'evidente, a COOPEX Entregas poderá recusar a coleta ou solicitar adequação do produto '
                              'antes do envio.</p>\n'
                              '      <p>A COOPEX Entregas não se responsabiliza por danos, avarias, autuações, atrasos '
                              'ou impossibilidade de entrega decorrentes de produto mal acondicionado, excesso de '
                              'peso, volume incompatível, tentativa de transporte com baú aberto ou descumprimento das '
                              'orientações de segurança.</p>\n'
                              '\n'
                              '      <h2>7. Limite de responsabilidade sobre mercadorias</h2>\n'
                              '      <p>A COOPEX Entregas não se responsabiliza por pedidos, mercadorias ou encomendas '
                              'cujo valor declarado ou estimado seja superior a R$ 500,00 (quinhentos reais), salvo se '
                              'houver comunicação prévia, análise e autorização expressa da cooperativa antes da '
                              'realização do serviço.</p>\n'
                              '      <p>Produtos de alto valor, documentos sensíveis, eletrônicos, joias, dinheiro, '
                              'cartões, objetos frágeis ou itens de valor elevado devem ser previamente informados '
                              'pelo solicitante. A ausência dessa comunicação poderá afastar a responsabilidade da '
                              'cooperativa por perdas, danos ou divergências relacionadas ao conteúdo '
                              'transportado.</p>\n'
                              '\n'
                              '      <h2>8. Produtos danificados</h2>\n'
                              '      <p>Em caso de alegação de dano ao produto durante a entrega, a COOPEX Entregas '
                              'realizará análise da ocorrência, podendo solicitar fotos, informações do pedido, relato '
                              'do solicitante e do cooperado responsável pela entrega.</p>\n'
                              '      <p>O eventual ressarcimento de item danificado somente poderá ser analisado '
                              'mediante devolução do produto danificado à cooperativa ou ao estabelecimento '
                              'responsável, para conferência do ocorrido. Não será realizado ressarcimento sem a '
                              'apresentação e devolução do item reclamado.</p>\n'
                              '      <p>O ressarcimento, quando cabível, observará o valor comprovado do item e as '
                              'condições da ocorrência, não abrangendo lucros cessantes, danos indiretos, perda de '
                              'venda, perda de oportunidade, danos morais ou prejuízos não comprovados.</p>\n'
                              '\n'
                              '      <h2>9. Produtos frágeis, bolos e tortas</h2>\n'
                              '      <p>Produtos frágeis, sensíveis, líquidos, alimentos delicados, bolos, tortas, '
                              'doces decorados, arranjos e itens semelhantes exigem embalagem adequada e comunicação '
                              'prévia sobre o cuidado necessário.</p>\n'
                              '      <p>A COOPEX Entregas não se responsabiliza por avarias em tortas, bolos ou '
                              'produtos de alta fragilidade quando houver comunicação prévia ao cliente ou '
                              'estabelecimento sobre os riscos do transporte, especialmente em razão da natureza do '
                              'produto, embalagem inadequada, fragilidade estrutural, calor, trepidação, deslocamento '
                              'natural ou acondicionamento impróprio.</p>\n'
                              '      <p>Cabe ao solicitante garantir que o item esteja devidamente embalado, protegido '
                              'e apto ao transporte em motocicleta, considerando as características do produto e o '
                              'trajeto da entrega.</p>\n'
                              '\n'
                              '      <h2>10. Embalagem e acondicionamento</h2>\n'
                              '      <p>A responsabilidade pela embalagem correta do produto é do solicitante ou do '
                              'estabelecimento remetente. A embalagem deve ser compatível com o tipo de item, '
                              'protegendo contra vazamentos, quebras, amassados, exposição ao calor, movimentação '
                              'interna e demais riscos previsíveis do transporte.</p>\n'
                              '      <p>A COOPEX Entregas poderá recusar ou orientar a não realização de entregas '
                              'quando identificar risco evidente ao produto, ao cooperado, ao destinatário ou à '
                              'operação.</p>\n'
                              '\n'
                              '      <h2>11. Prazos e condições operacionais</h2>\n'
                              '      <p>Os prazos de entrega podem variar conforme demanda, trânsito, clima, '
                              'distância, disponibilidade de cooperados, condições de segurança, restrições de acesso, '
                              'horários de funcionamento dos estabelecimentos e demais fatores externos.</p>\n'
                              '      <p>A COOPEX Entregas busca realizar os atendimentos com agilidade e organização, '
                              'mas não garante horário exato de chegada quando houver situações externas que '
                              'interfiram na operação.</p>\n'
                              '\n'
                              '      <h2>12. Itens proibidos ou restritos</h2>\n'
                              '      <p>A COOPEX Entregas não realiza transporte de produtos ilícitos, perigosos, '
                              'inflamáveis, armas, substâncias proibidas, dinheiro em espécie em alto valor, itens sem '
                              'identificação, mercadorias sem procedência ou qualquer objeto que possa violar a '
                              'legislação vigente ou oferecer risco à segurança do cooperado e de terceiros.</p>\n'
                              '\n'
                              '      <h2>13. Links externos</h2>\n'
                              '      <p>O site da COOPEX Entregas pode conter links para WhatsApp, Instagram, Google '
                              'Maps, páginas de parceiros, sistemas externos ou outros canais de atendimento. A COOPEX '
                              'não se responsabiliza pelas práticas de privacidade, funcionamento, conteúdo ou '
                              'segurança desses serviços externos.</p>\n'
                              '\n'
                              '      <h2>14. Alterações desta política</h2>\n'
                              '      <p>A COOPEX Entregas poderá atualizar esta Política de Privacidade, Segurança e '
                              'Termos de Responsabilidade a qualquer momento, visando adequação operacional, jurídica, '
                              'tecnológica ou institucional. Recomenda-se que o usuário consulte esta página '
                              'periodicamente.</p>\n'
                              '\n'
                              '      <h2>15. Contato</h2>\n'
                              '      <p>Em caso de dúvidas, solicitações ou esclarecimentos sobre esta política, o '
                              'usuário poderá entrar em contato com a COOPEX Entregas pelos canais oficiais informados '
                              'no site.</p>\n'
                              '      <p>Ao utilizar o site, solicitar entregas, enviar informações ou contratar os '
                              'serviços, o usuário declara estar ciente e de acordo com esta Política de Privacidade, '
                              'Segurança e Termos de Responsabilidade.</p>\n'
                              '\n'
                              '      <a class="btn primary" href="{{ url_for(\'index\') }}">Voltar ao site</a>\n'
                              '    </article>\n'
                              '  </main>\n'
                              '</body>\n'
                              '</html>\n'}

# PREMIUM_COOPEX_PUBLIC_TEMPLATE_2026
TEMPLATES['index.html'] = "<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><meta name=\"theme-color\" content=\"#edf6ff\"><link rel=\"canonical\" href=\"https://www.coopexentregas.com.br{{ canonical_path|default('/') }}\"><meta property=\"og:type\" content=\"website\"><meta property=\"og:title\" content=\"COOPEX Entregas | Natal/RN\"><meta property=\"og:description\" content=\"Cooperativa de entregas desde 2002. Soluções profissionais de motofrete para empresas e estabelecimentos em Natal/RN.\"><script type=\"application/ld+json\">{\"@context\":\"https://schema.org\",\"@type\":\"Organization\",\"name\":\"COOPEX Entregas\",\"url\":\"https://www.coopexentregas.com.br/\",\"foundingDate\":\"2002\",\"areaServed\":{\"@type\":\"City\",\"name\":\"Natal\"}}</script>\n  <title>{{ cfg.nome_cooperativa }} Entregas</title>\n  <meta name=\"description\" content=\"Site institucional da COOPEX Entregas. Soluções de entrega para empresas, restaurantes, farmácias e estabelecimentos.\">\n  <link rel=\"stylesheet\" href=\"{{ url_for('static', filename='style.css') }}\">\n</head>\n<body class=\"coopex-liquid crystal-light prism luminous\">\n  <header class=\"topo\">\n    <div class=\"container nav\">\n      <a class=\"brand tab-link{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\" href=\"/\" data-page=\"inicio\" aria-label=\"COOPEX Entregas\">\n        <img class=\"coopex-brand-official\" src=\"/static/img/coopex-oficial-v2.webp\" alt=\"COOPEX Entregas\" fetchpriority=\"high\" decoding=\"async\">\n      </a>\n\n      <div class=\"somos-wrap\">\n        <img src=\"/static/img/somos-coop-v2.png\" alt=\"Somos Coop\" decoding=\"async\">\n      </div>\n\n      <button class=\"menu-btn\" type=\"button\" onclick=\"document.body.classList.toggle('menu-open')\" aria-label=\"Abrir menu\" aria-controls=\"mainNavigation\" aria-expanded=\"false\">☰</button>\n\n      <nav class=\"links\" id=\"mainNavigation\" aria-label=\"Menu principal\">\n        <a class=\"tab-link{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\" href=\"/\" data-page=\"inicio\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m3 10 9-7 9 7M5 9v12h5v-7h4v7h5V9\"/></svg><span>Início</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'sobre' %} active{% endif %}\" href=\"/sobre\" data-page=\"sobre\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><circle cx=\"12\" cy=\"9\" r=\"3\"/><path d=\"M5 19a7 7 0 0 1 14 0\"/></svg><span>Sobre</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'servicos' %} active{% endif %}\" href=\"/servicos\" data-page=\"servicos\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/></svg><span>Serviços</span></a>\n        \n        <a class=\"tab-link{% if pagina|default('inicio') == 'anuncie' %} active{% endif %}\" href=\"/anuncie\" data-page=\"anuncie\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"4\" y=\"7\" width=\"16\" height=\"14\" rx=\"2\"/><path d=\"M9 7V4h6v3m-3 11 4-5-4-2-4 2z\"/></svg><span>Divulgue sua marca</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'trabalhe' %} active{% endif %}\" href=\"/trabalhe\" data-page=\"trabalhe\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"7\" r=\"4\"/><path d=\"M4 21v-3a8 8 0 0 1 16 0v3z\"/></svg><span>Trabalhe conosco</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'contato' %} active{% endif %}\" href=\"/contato\" data-page=\"contato\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 3h5l2 6-3 2a15 15 0 0 0 5 5l2-3 6 2v5c-9 4-21-8-17-17Z\"/></svg><span>Contato</span></a>\n      </nav>\n    </div>\n  </header>\n\n  <main>\n    {% with messages = get_flashed_messages(with_categories=true) %}\n      {% if messages %}\n      <div class=\"container site-flashes\">\n        {% for cat, msg in messages %}<div class=\"flash {{ cat }}\">{{ msg }}</div>{% endfor %}\n      </div>\n      {% endif %}\n    {% endwith %}\n\n    <section id=\"inicio\" class=\"page-section{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\">\n      <div class=\"hero\">\n        <div class=\"container hero-container\">\n          <div class=\"hero-banner\">\n            {% if cfg.imagem_destaque %}\n              <img class=\"hero-bg\" src=\"{{ arquivo_url(cfg.imagem_destaque) }}\" alt=\"Imagem principal COOPEX\" fetchpriority=\"high\" decoding=\"async\">\n            {% else %}\n              <div class=\"hero-bg hero-placeholder-bg\">\n                <strong>Espaço para imagem principal grande</strong>\n                <span>Use no painel uma imagem horizontal de boa qualidade, de preferência 1600x900 ou maior.</span>\n              </div>\n            {% endif %}\n\n            <div class=\"hero-shade\"></div><div class=\"hero-prism-ribbon\" aria-hidden=\"true\"></div>\n\n            <div class=\"hero-copy\">\n              <span class=\"tag\">Cooperativa desde 2002 • Natal/RN</span>\n              <h1>{{ cfg.titulo_principal }}</h1>\n              <p>{{ cfg.subtitulo_principal }}</p>\n              <div class=\"actions\">\n                <button class=\"btn primary\" type=\"button\" onclick=\"abrirSolicitacao()\">Solicitar entrega</button>\n                <a class=\"btn secondary\" target=\"_blank\" rel=\"noopener\" href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\">Falar no WhatsApp</a>\n              </div>\n\n              <div class=\"selo-utilidade-box\">\n                <img src=\"{{ url_for('static', filename='selo.png') }}\" alt=\"Selo de Utilidade Pública Natal RN\">\n                <div>\n                  <strong>Utilidade Pública</strong>\n                  <p>A primeira cooperativa de motofretistas de Natal a obter o título de Utilidade Pública.</p>\n                </div>\n              </div>\n            </div>\n          </div>\n        </div>\n      </div>\n    <section id=\"avaliacoesGoogle\" class=\"home-reviews\" aria-label=\"Avaliações dos clientes\">\n      <div class=\"container reviews-grid\">\n        <div class=\"reviews-title\">\n          <span class=\"google-pill\"><strong>G</strong> Avaliações no Google</span>\n          <h2>O que os clientes dizem</h2>\n          <p>Conheça a experiência de quem utiliza nossos serviços. <a class=\"google-source\" href=\"https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN\" target=\"_blank\" rel=\"noopener\">Consultar nota e avaliações no Google ↗</a></p>\n        </div>\n\n        <div class=\"reviews-cards\">\n          {% if avaliacoes %}\n            {% for a in avaliacoes[:3] %}\n            <a class=\"review-card\" {% if a.link and a.link != '#' %}href=\"{{ a.link }}\" target=\"_blank\" rel=\"noopener\"{% else %}href=\"javascript:void(0)\"{% endif %}>\n              <div class=\"review-top\">\n                {% if a.foto %}\n                <img class=\"avatar-google-img\" src=\"{{ arquivo_url(a.foto) }}\" alt=\"{{ a.nome }}\">\n                {% else %}\n                <div class=\"avatar-google\">{{ a.nome[:1].upper() }}</div>\n                {% endif %}\n                <div>\n                  <strong>{{ a.nome }}</strong>\n                  {% if a.empresa %}<small>{{ a.empresa }}</small>{% endif %}\n                </div>\n                <span class=\"g-mark\">G</span>\n              </div>\n              <div class=\"stars\">\n                {% for i in range(a.nota) %}★{% endfor %}{% for i in range(5 - a.nota) %}☆{% endfor %}\n              </div>\n              <p>{{ a.comentario }}</p>\n              {% if a.data_avaliacao %}<small class=\"review-date\">{{ a.data_avaliacao }}</small>{% endif %}\n            </a>\n            {% endfor %}\n          {% else %}\n            <a class=\"review-card\" href=\"https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN\" target=\"_blank\" rel=\"noopener\"><strong>Consulte nosso perfil no Google</strong><p>Confira as avaliações diretamente na fonte.</p></a>\n          {% endif %}\n        </div>\n      </div>\n    </section>\n{% if parceiros %}<section class=\"home-partners container\" aria-label=\"Empresas parceiras\"><div class=\"partners-heading\"><div><span class=\"eyebrow\">CONEXÕES QUE GERAM CONFIANÇA</span><h2>Empresas que caminham com a COOPEX</h2></div><button type=\"button\" class=\"see-partners\" onclick=\"document.getElementById('allPartners').showModal()\">Todos os parceiros ↗</button></div><div class=\"partner-loop-shell\"><button class=\"loop-arrow loop-prev\" type=\"button\" aria-label=\"Parceiro anterior\">‹</button><div class=\"home-partner-track\" tabindex=\"0\" aria-label=\"Vitrine de parceiros, deslize para ver mais\"><div class=\"loop-belt\"><div class=\"loop-set\">{% for p in parceiros %}<a class=\"home-partner\" href=\"{{ url_for('parceiro_ir', partner_id=p.id) }}\" target=\"_blank\" rel=\"noopener\" title=\"{{ p.nome }}\">{% if p.logo %}<img class=\"partner-transparent\" src=\"{{ arquivo_url(p.logo) }}\" alt=\"{{ p.nome }}\" loading=\"lazy\" decoding=\"async\">{% else %}<strong>{{ p.nome[:2].upper() }}</strong>{% endif %}<span>{{ p.nome }}</span></a>{% endfor %}</div></div></div><button class=\"loop-arrow loop-next\" type=\"button\" aria-label=\"Próximo parceiro\">›</button></div></section>{% endif %}\n    </section>\n\n    <section id=\"sobre\" class=\"page-section{% if pagina|default('inicio') == 'sobre' %} active{% endif %}\">\n      <div class=\"secao\">\n        <div class=\"container two-col\">\n          <div>\n            <span class=\"tag azul\">Quem somos</span>\n            <h2>Mais de 20 anos atuando com entregas</h2>\n            <div class=\"texto-sobre-admin\">{{ cfg.texto_sobre }}</div><button class=\"about-open\" type=\"button\" aria-label=\"Ler história completa da COOPEX\" onclick=\"document.getElementById('historiaCompleta').showModal()\">Ler história completa</button>\n          </div>\n          <div class=\"stats stats-modern\">\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">🏛️</span>\n              <strong>Desde 2002</strong>\n              <small>Mais de 20 anos de atuação em Natal/RN</small>\n            </div>\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">🛵</span>\n              <strong>100 cooperados</strong>\n              <small>Quadro social formado por motofretistas cooperados</small>\n            </div>\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">⭐</span>\n              <strong>Utilidade Pública</strong>\n              <small>Reconhecimento institucional em Natal/RN</small>\n            </div>\n          </div>\n        </div>\n\n        <div class=\"info-grid-site\">\n          <article>\n            <h3>Fardamento</h3>\n            <p>{{ cfg.fardamento_info }}</p>\n          </article>\n          <article>\n            <h3>Horário de atendimento</h3>\n            <p>{{ cfg.horario_atendimento }}</p>\n          </article>\n          <article>\n            <h3>Quadro social</h3>\n            <p>{{ cfg.quadro_social }}</p>\n          </article>\n        </div>\n      </div>\n    </section>\n\n    <dialog id=\"historiaCompleta\" class=\"glass-dialog\" aria-label=\"História completa da COOPEX\">\n      <div class=\"glass-dialog-top\"><strong>História da COOPEX</strong><button type=\"button\" onclick=\"document.getElementById('historiaCompleta').close()\" aria-label=\"Fechar\">✕</button></div>\n      <div class=\"glass-dialog-content\">{{ cfg.texto_sobre }}</div>\n    </dialog>\n\n    <section id=\"servicos\" class=\"page-section{% if pagina|default('inicio') == 'servicos' %} active{% endif %}\">\n      <div class=\"secao soft\">\n        <div class=\"container\">\n          <div class=\"center\">\n            <span class=\"tag verde\">Soluções</span>\n            <h2>Serviços profissionais</h2>\n            <p>Serviços de motofrete profissional para empresas, restaurantes, farmácias e escritórios em Natal e Grande Natal.</p>\n          </div>\n          <div class=\"cards\">\n            <article class=\"card\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><rect x=\"10\" y=\"7\" width=\"28\" height=\"34\" rx=\"5\"/><path d=\"M17 16h14M17 23h14M17 30h8\"/><path d=\"m29 7 9 9\"/></svg></div>\n              <h3>Serviço Office</h3><p class=\"service-intro\">Documentos, coleta de malotes e demandas empresariais com atendimento organizado.</p>\n              <ul>\n                <li>Bancários, cartórios e escritórios</li>\n                <li>Coleta de malotes e documentos</li>\n                <li>Serviços empresariais</li>\n                <li>Serviços avulsos em geral</li>\n              </ul>\n            </article>\n            <article class=\"card\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><circle cx=\"12\" cy=\"35\" r=\"6\"/><circle cx=\"36\" cy=\"35\" r=\"6\"/><path d=\"M12 35l8-16h8l8 16M15 19h13M28 19l-4-9h8M19 35h11\"/><rect x=\"5\" y=\"10\" width=\"12\" height=\"9\" rx=\"2\"/></svg></div>\n              <h3>Serviço Delivery</h3><p class=\"service-intro\">Entregas comerciais para estabelecimentos, com opções avulsas e contratos.</p>\n              <ul>\n                <li>Pizzarias e hamburguerias</li>\n                <li>Restaurantes e farmácias</li>\n                <li>Mercados e bancos de sangue</li>\n                <li>Distribuidoras e empresas</li>\n              </ul>\n            </article>\n            <article class=\"card destaque\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><path d=\"M24 5 40 12v12c0 10-7 16-16 20C15 40 8 34 8 24V12Z\"/><path d=\"m15 24 6 6 12-13\"/></svg></div>\n              <h3>Por que contratar?</h3><p class=\"service-intro\">A estrutura cooperativa oferece organização, identificação e apoio operacional.</p>\n              <ul>\n                <li>Cooperados fardados</li>\n                <li>Suporte operacional</li>\n                <li>Substituição em caso de ausência</li>\n                <li>Entregador fixo ou entrega avulsa</li>\n              </ul>\n            </article>\n          </div>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"anuncie\" class=\"page-section{% if pagina|default('inicio') == 'anuncie' %} active{% endif %}\">\n      <div class=\"secao soft anuncie-section\">\n        <div class=\"container\">\n          <div class=\"center\">\n            <span class=\"tag verde\">Publicidade nos baús</span>\n            <h2>{{ cfg.anuncio_titulo }}</h2>\n            <p>{{ cfg.anuncio_texto }}</p>\n          </div>\n\n          <div class=\"bau-ads-grid\">\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_frente %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_frente) }}\" alt=\"Baú frente\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Esquerda</div>\n              {% endif %}\n              <strong>Lateral esquerda do baú</strong>\n            </article>\n\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_lado %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_lado) }}\" alt=\"Baú lateral\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Traseira</div>\n              {% endif %}\n              <strong>Traseira do baú</strong>\n            </article>\n\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_traseira %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_traseira) }}\" alt=\"Baú traseira\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Direita</div>\n              {% endif %}\n              <strong>Lateral direita do baú</strong>\n            </article>\n          </div>\n\n          <div class=\"anuncio-info-grid\">\n            <article>\n              <h3>Dimensões do adesivo</h3>\n              <p>{{ cfg.anuncio_dimensoes }}</p>\n            </article>\n            <article>\n              <h3>Pontos mensais</h3>\n              <p>{{ cfg.anuncio_pontos_mensais }}</p>\n            </article>\n            <article>\n              <h3>Abrangência da propaganda</h3>\n              <p>{{ cfg.anuncio_abrangencia }}</p>\n            </article>\n          </div>\n\n          <div class=\"anuncio-cta\">\n            <h3>Coloque sua marca em movimento</h3>\n            <p>A COOPEX pode divulgar sua empresa nos baús dos cooperados, aumentando a exposição da sua marca nas rotas de entrega.</p>\n            <a class=\"btn primary\" target=\"_blank\" rel=\"noopener\" href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\">Quero anunciar minha marca</a>\n          </div>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"trabalhe\" class=\"page-section{% if pagina|default('inicio') == 'trabalhe' %} active{% endif %}\">\n      <div class=\"secao\">\n        <div class=\"container trabalhe-grid\">\n          <div class=\"work-info\"><div class=\"work-intro\">\n            <span class=\"tag azul\">Trabalhe conosco</span>\n            <h2>Envie seu currículo para a COOPEX</h2>\n            <p>Para realizar o cadastro, o candidato deve ter <strong>21 anos ou mais</strong> e possuir <strong>CNH definitiva há, no mínimo, 2 anos</strong>, com observação de <strong>atividade remunerada (EAR)</strong>. <strong>Não serão aceitas permissões para dirigir.</strong></p>\n\n            </div><div class=\"bau-box\">\n              <h3>Baú recomendado</h3><span class=\"bau-subtitle\">Fibra branca de 95 litros, conforme o padrão da COOPEX.</span>\n              {% if cfg.foto_bau %}\n                <img class=\"bau-img\" src=\"{{ arquivo_url(cfg.foto_bau) }}\" alt=\"Foto do baú recomendado\">\n              {% else %}\n                <div class=\"bau-placeholder\">Espaço para foto do baú</div>\n              {% endif %}\n              <div class=\"bau-details\">\n                <p><strong>Dimensões:</strong> {{ cfg.bau_dimensoes }}</p>\n                <p><strong>Cor:</strong> {{ cfg.bau_cor }}</p>\n              </div>\n            </div>\n\n            <details class=\"docs-box\" open>\n              <summary>Documentos necessários para entrevista <span>Ver lista completa</span></summary>\n              <ul class=\"docs-list\">\n                {% set docs = cfg.documentos_entrevista.replace(';', '\\n') %}\n                {% for doc in docs.split('\\n') if doc.strip() %}\n                  <li>{{ doc.strip() }}</li>\n                {% endfor %}\n              </ul>\n            </details>\n          </div>\n\n          <form class=\"work-form\" method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('enviar_curriculo') }}\">\n            <h3><span class=\"form-symbol\" aria-hidden=\"true\">♙</span> Cadastro do candidato</h3>\n\n            <label>Nome completo\n              <input name=\"nome_completo\" required autocomplete=\"name\">\n            </label>\n\n            <label>Data de nascimento\n              <input name=\"data_nascimento\" type=\"date\" required>\n            </label>\n\n            <label>Grau de escolaridade\n              <select name=\"escolaridade\" required>\n                <option value=\"\">Selecione</option>\n                <option>Ensino fundamental incompleto</option>\n                <option>Ensino fundamental completo</option>\n                <option>Ensino médio incompleto</option>\n                <option>Ensino médio completo</option>\n                <option>Ensino superior incompleto</option>\n                <option>Ensino superior completo</option>\n              </select>\n            </label>\n\n            <label>E-mail\n              <input name=\"email\" type=\"email\" required autocomplete=\"email\">\n            </label>\n\n            <label>Currículo\n              <input name=\"curriculo\" type=\"file\" accept=\".pdf,.doc,.docx,image/*\" required>\n            </label>\n\n            <label class=\"check-line\">\n              <input name=\"atividade_remunerada\" type=\"checkbox\" required>\n              <span>Confirmo que possuo atividade remunerada na CNH.</span>\n            </label>\n\n            <button class=\"btn primary full\" type=\"submit\">Enviar currículo</button>\n            <small class=\"form-note\">O sistema bloqueia envio para menor de 21 anos ou sem atividade remunerada marcada.</small>\n          </form>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"contato\" class=\"page-section{% if pagina|default('inicio') == 'contato' %} active{% endif %}\">\n      <div class=\"secao contato\">\n        <div class=\"container contato-grid\">\n          <div>\n            <span class=\"tag azul\">Contato</span>\n            <h2>Fale com a COOPEX</h2>\n            <p>Todos os canais ficam organizados para o cliente entrar em contato rapidamente.</p>\n            <div class=\"contact-list\">\n              <a href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\" target=\"_blank\" rel=\"noopener\"><span>☎</span><strong>WhatsApp</strong><small>{{ cfg.telefone }}</small></a>\n              <a href=\"https://instagram.com/{{ cfg.instagram|replace('@','') }}\" target=\"_blank\" rel=\"noopener\"><span>◎</span><strong>Instagram</strong><small>@{{ cfg.instagram|replace('@','') }}</small></a>\n              <a href=\"mailto:{{ cfg.email }}\"><span>✉</span><strong>E-mail</strong><small>{{ cfg.email }}</small></a>\n              <div><span>📍</span><strong>Endereço</strong><small>{{ cfg.endereco }}</small></div>\n            </div>\n          </div>\n          <div class=\"contato-card\">\n            <h3>Atendimento comercial</h3>\n            <p>Solicite uma proposta para contratação de entregador fixo, entregas e operações personalizadas.</p>\n            <button class=\"btn primary full\" type=\"button\" onclick=\"abrirSolicitacao()\">Solicitar entrega agora</button>\n          </div>\n\n          <div class=\"mapa-card\">\n            <iframe\n              src=\"{{ cfg.mapa_embed_url }}\"\n              loading=\"lazy\"\n              referrerpolicy=\"no-referrer-when-downgrade\"\n              title=\"Mapa da COOPEX\">\n            </iframe>\n          </div>\n        </div>\n      </div>\n    </section>\n  </main><dialog class=\"glass-dialog all-partners-dialog\" id=\"allPartners\"><div class=\"glass-dialog-top\"><strong>Empresas parceiras COOPEX</strong><button type=\"button\" onclick=\"this.closest('dialog').close()\" aria-label=\"Fechar\">✕</button></div><div class=\"home-partner-track\" tabindex=\"0\" aria-label=\"Vitrine de parceiros, deslize para ver mais\">{% for p in parceiros %}<a class=\"home-partner\" href=\"{{ url_for('parceiro_ir', partner_id=p.id) }}\" target=\"_blank\" rel=\"noopener\" title=\"{{ p.nome }}\">{% if p.logo %}<img class=\"partner-transparent\" src=\"{{ arquivo_url(p.logo) }}\" alt=\"{{ p.nome }}\" loading=\"lazy\" decoding=\"async\">{% else %}<strong>{{ p.nome[:2].upper() }}</strong>{% endif %}<span>{{ p.nome }}</span></a>{% endfor %}</div></dialog>\n\n  \n\n  <div id=\"modalSolicitacao\" class=\"modal-solicitacao\" aria-hidden=\"true\">\n    <div class=\"modal-card\">\n      <div class=\"iframe-top\">\n        <strong>Sistema de solicitação COOPEX</strong>\n        <div>\n          <a class=\"mini-link\" target=\"_blank\" rel=\"noopener\" href=\"{{ cfg.link_solicitar_entrega }}\">Abrir em nova aba</a>\n          <button class=\"mini-btn\" type=\"button\" onclick=\"fecharSolicitacao()\">Fechar</button>\n        </div>\n      </div>\n      <iframe id=\"iframeSolicitacao\" data-src=\"{{ cfg.link_solicitar_entrega }}\" title=\"Solicitar entrega COOPEX\"></iframe>\n    </div>\n  </div>\n\n  <footer class=\"footer-royal\">\n    <div class=\"container footer-royal-grid\">\n      <a class=\"footer-policy\" href=\"{{ url_for('politica_privacidade') }}\">\n        PRIVACIDADE E SEGURANÇA\n      </a>\n\n      <div class=\"footer-logos\">\n        <img class=\"footer-logo-coopex\" src=\"/static/img/coopex-oficial-v2.webp\" alt=\"COOPEX Entregas\">\n        <img class=\"footer-logo-somos\" src=\"/static/img/somos-coop-v2.png\" alt=\"Somos Coop\">\n      </div>\n\n      <div class=\"footer-end\"><span class=\"footer-copy\">© COOPEX Entregas • Desde 2002<br>Todos os direitos reservados</span><button class=\"floating-delivery\" type=\"button\" onclick=\"abrirSolicitacao()\" aria-label=\"Solicitar entrega\">\n    <span>🛵</span>\n    <strong>Solicitar entrega</strong>\n  </button></div>\n    </div>\n  </footer>\n\n  <script src=\"{{ url_for('static', filename='site.js') }}\"></script>\n\n  <style>\n\n\n\n    .texto-sobre-admin{\n      text-align:justify;\n      text-justify:inter-word;\n      white-space:pre-line;\n      line-height:1.78;\n      color:#40546f;\n      font-size:18px;\n      max-width:780px;\n    }\n\n    .texto-sobre-admin::first-line{\n      font-weight:900;\n      color:#062a59;\n    }\n\n    .stats-modern{\n      display:grid;\n      gap:16px;\n    }\n\n    .stats-modern .stat-card{\n      position:relative;\n      overflow:hidden;\n      min-height:128px;\n      border-radius:28px;\n      padding:22px 22px 20px 86px;\n      background:linear-gradient(135deg,#ffffff 0%,#f2f8ff 100%);\n      border:1px solid #d7e8ff;\n      box-shadow:0 16px 34px rgba(3,37,92,.10);\n    }\n\n    .stats-modern .stat-card::before{\n      content:\"\";\n      position:absolute;\n      inset:0 auto 0 0;\n      width:7px;\n      background:linear-gradient(180deg,#0047b8,#00b86b);\n    }\n\n    .stats-modern .stat-icon{\n      position:absolute;\n      left:22px;\n      top:24px;\n      width:46px;\n      height:46px;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      border-radius:16px;\n      background:#e8f2ff;\n      color:#0047b8;\n      font-size:25px;\n      box-shadow:inset 0 0 0 1px #d7e8ff;\n    }\n\n    .stats-modern .stat-card strong{\n      display:block;\n      font-size:25px;\n      line-height:1.1;\n      color:#0047b8;\n      margin-bottom:7px;\n      letter-spacing:-.3px;\n    }\n\n    .stats-modern .stat-card small{\n      display:block;\n      color:#4b6382;\n      font-size:15px;\n      line-height:1.42;\n      font-weight:800;\n    }\n\n\n    .footer-royal{\n      background:linear-gradient(90deg,#003c9e,#0057d9);\n      color:#fff;\n      border-top:1px solid rgba(255,255,255,.18);\n      padding:14px 0;\n      box-shadow:0 -8px 24px rgba(3,37,92,.16);\n    }\n\n    .footer-royal-grid{\n      display:grid;\n      grid-template-columns:1fr auto 1fr;\n      align-items:center;\n      gap:18px;\n      min-height:54px;\n    }\n\n    .footer-policy{\n      justify-self:start;\n      color:#fff;\n      font-weight:800;\n      font-size:12px;\n      text-align:left;\n      line-height:1.25;\n      opacity:.96;\n    }\n\n    .footer-policy:hover{\n      text-decoration:underline;\n    }\n\n    .footer-logos{\n      justify-self:center;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      gap:16px;\n    }\n\n    .footer-logo-somos{\n      height:34px;\n      width:auto;\n      object-fit:contain;\n      display:block;\n      filter:drop-shadow(0 3px 8px rgba(0,0,0,.22));\n    }\n\n    .footer-logo-coopex{\n      height:42px;\n      width:auto;\n      object-fit:contain;\n      display:block;\n      filter:drop-shadow(0 4px 8px rgba(0,0,0,.28));\n    }\n\n    .footer-copy{\n      justify-self:end;\n      color:#fff;\n      font-size:13px;\n      font-weight:700;\n      text-align:right;\n      white-space:nowrap;\n      opacity:.96;\n    }\n\n    .selo-utilidade-box{\n      margin-top:22px;\n      display:flex;\n      align-items:center;\n      gap:14px;\n      width:min(100%,560px);\n      padding:14px 16px;\n      border-radius:22px;\n      background:rgba(255,255,255,.86);\n      border:1px solid rgba(0,71,184,.14);\n      box-shadow:0 16px 32px rgba(3,37,92,.12);\n      backdrop-filter:blur(7px);\n    }\n\n    .selo-utilidade-box img{\n      width:92px;\n      height:92px;\n      object-fit:contain;\n      flex:0 0 auto;\n      filter:drop-shadow(0 8px 12px rgba(0,0,0,.18));\n    }\n\n    .selo-utilidade-box strong{\n      display:block;\n      color:#003c9e;\n      font-size:18px;\n      line-height:1.1;\n      font-weight:900;\n      text-transform:uppercase;\n      letter-spacing:.4px;\n      margin-bottom:5px;\n    }\n\n    .selo-utilidade-box p{\n      margin:0;\n      color:#0b2d5d;\n      font-size:15px;\n      line-height:1.35;\n      font-weight:800;\n    }\n\n    .partner-carousel-area{\n      position:relative;\n      display:grid;\n      grid-template-columns:60px minmax(0,1fr) 60px;\n      align-items:center;\n      gap:12px;\n      margin-top:24px;\n      width:100%;\n    }\n\n    .partner-carousel{\n      overflow-x:auto !important;\n      overflow-y:hidden !important;\n      scroll-behavior:smooth;\n      scrollbar-width:none;\n      -ms-overflow-style:none;\n      padding:30px 18px !important;\n      cursor:grab;\n      user-select:none;\n    }\n\n    .partner-carousel::-webkit-scrollbar{\n      display:none;\n    }\n\n    .partner-carousel.dragging{\n      cursor:grabbing;\n      scroll-behavior:auto;\n    }\n\n    .partner-carousel .partner-track{\n      animation:none !important;\n      transform:none !important;\n      display:flex !important;\n      flex-wrap:nowrap !important;\n      gap:30px !important;\n      width:max-content !important;\n      min-width:max-content !important;\n    }\n\n    .partner-carousel .partner{\n      flex:0 0 380px !important;\n      width:380px !important;\n      min-width:380px !important;\n      min-height:280px !important;\n      padding:30px !important;\n      border-radius:30px !important;\n      display:flex !important;\n      align-items:center !important;\n      justify-content:center !important;\n      box-shadow:0 16px 34px rgba(3,37,92,.14) !important;\n      transition:transform .18s ease, box-shadow .18s ease;\n    }\n\n    .partner-carousel .partner:hover{\n      transform:translateY(-5px) scale(1.02);\n      box-shadow:0 24px 48px rgba(3,37,92,.20) !important;\n    }\n\n    .partner-carousel .partner img{\n      max-width:320px !important;\n      max-height:170px !important;\n      width:auto !important;\n      height:auto !important;\n      object-fit:contain !important;\n      pointer-events:none;\n    }\n\n    .partner-carousel .partner-placeholder{\n      width:150px !important;\n      height:150px !important;\n      border-radius:32px !important;\n      font-size:44px !important;\n      pointer-events:none;\n    }\n\n    .partner-carousel .partner span{\n      font-size:18px !important;\n      font-weight:900 !important;\n      margin-top:12px;\n      text-align:center;\n      pointer-events:none;\n    }\n\n    .partner-arrow{\n      width:56px;\n      height:56px;\n      border-radius:50%;\n      border:1px solid #dbeafe;\n      background:#fff;\n      color:#0047b8;\n      font-size:40px;\n      line-height:1;\n      font-weight:900;\n      cursor:pointer;\n      box-shadow:0 12px 28px rgba(3,37,92,.16);\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      z-index:20;\n      transition:transform .15s ease, background .15s ease, color .15s ease;\n    }\n\n    .partner-arrow:hover{\n      background:#0047b8;\n      color:#fff;\n      transform:scale(1.07);\n    }\n\n    @media(max-width:760px){\n\n\n      .texto-sobre-admin{\n        font-size:16px;\n        line-height:1.68;\n      }\n\n      .stats-modern .stat-card{\n        min-height:auto;\n        padding:18px 18px 18px 74px;\n      }\n\n      .stats-modern .stat-icon{\n        left:18px;\n        top:18px;\n        width:42px;\n        height:42px;\n        font-size:22px;\n      }\n\n      .stats-modern .stat-card strong{\n        font-size:21px;\n      }\n\n      .stats-modern .stat-card small{\n        font-size:14px;\n      }\n\n\n      .footer-royal-grid{\n        grid-template-columns:1fr;\n        justify-items:center;\n        text-align:center;\n        gap:10px;\n      }\n\n      .footer-policy{\n        justify-self:center;\n        text-align:center;\n        font-size:11px;\n      }\n\n      .footer-logos{\n        justify-self:center;\n        justify-content:center;\n        min-width:0;\n      }\n\n      .footer-logo-somos{\n        height:30px;\n      }\n\n      .footer-logo-coopex{\n        height:38px;\n      }\n\n      .footer-copy{\n        justify-self:center;\n        text-align:center;\n        white-space:normal;\n        font-size:12px;\n      }\n\n\n      .selo-utilidade-box{\n        align-items:flex-start;\n        padding:12px;\n        gap:10px;\n      }\n\n      .selo-utilidade-box img{\n        width:70px;\n        height:70px;\n      }\n\n      .selo-utilidade-box strong{\n        font-size:15px;\n      }\n\n      .selo-utilidade-box p{\n        font-size:13px;\n      }\n\n      .partner-carousel-area{\n        grid-template-columns:44px minmax(0,1fr) 44px;\n        gap:6px;\n      }\n\n      .partner-carousel{\n        padding:20px 8px !important;\n      }\n\n      .partner-carousel .partner{\n        flex-basis:260px !important;\n        width:260px !important;\n        min-width:260px !important;\n        min-height:210px !important;\n        padding:20px !important;\n      }\n\n      .partner-carousel .partner img{\n        max-width:220px !important;\n        max-height:120px !important;\n      }\n\n      .partner-carousel .partner span{\n        font-size:15px !important;\n      }\n\n      .partner-arrow{\n        width:42px;\n        height:42px;\n        font-size:30px;\n      }\n    }\n  </style>\n\n  <script>\n    (function(){\n      let autoParceiros = null;\n\n      function carousel(){\n        return document.getElementById('partnerCarousel');\n      }\n\n      function track(){\n        return document.getElementById('partnerTrack');\n      }\n\n      function passo(){\n        const car = carousel();\n        if (!car) return 420;\n\n        const card = car.querySelector('.partner');\n        if (!card) return 420;\n\n        const gap = parseFloat(getComputedStyle(track()).columnGap) || 13;\n        return card.getBoundingClientRect().width + gap;\n      }\n\n      function mover(direcao){\n        const car = carousel();\n        if (!car) return;\n\n        pararAuto();\n        car.scrollBy({\n          left: direcao * passo(),\n          behavior: 'smooth'\n        });\n\n        setTimeout(iniciarAuto, 2500);\n      }\n\n      function pararAuto(){\n        if (autoParceiros) {\n          clearInterval(autoParceiros);\n          autoParceiros = null;\n        }\n      }\n\n      function iniciarAuto(){\n        const car = carousel();\n        const tr = track();\n        if (!car || !tr || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;\n\n        pararAuto();\n\n        autoParceiros = setInterval(function(){\n          if (document.hidden || !car.closest('.page-section').classList.contains('active') || car.matches(':hover') || car.contains(document.activeElement)) return;\n          const metade = tr.scrollWidth / 2;\n\n          if (metade > 0 && car.scrollLeft >= metade) {\n            car.scrollLeft = car.scrollLeft - metade;\n          } else {\n            car.scrollLeft += 1;\n          }\n        }, 35);\n      }\n\n      function iniciarArraste(){\n        const car = carousel();\n        if (!car) return;\n\n        let down = false;\n        let startX = 0;\n        let startScroll = 0;\n        let moved = false;\n\n        car.addEventListener('mousedown', function(e){\n          down = true;\n          moved = false;\n          startX = e.pageX;\n          startScroll = car.scrollLeft;\n          car.classList.add('dragging');\n          pararAuto();\n        });\n\n        window.addEventListener('mousemove', function(e){\n          if (!down) return;\n          const dx = e.pageX - startX;\n          if (Math.abs(dx) > 5) moved = true;\n          car.scrollLeft = startScroll - dx;\n        });\n\n        window.addEventListener('mouseup', function(){\n          if (!down) return;\n          down = false;\n          car.classList.remove('dragging');\n          setTimeout(iniciarAuto, 2500);\n        });\n\n        car.addEventListener('click', function(e){\n          if (moved) {\n            e.preventDefault();\n            e.stopPropagation();\n          }\n        }, true);\n\n        car.addEventListener('mouseenter', pararAuto);\n        car.addEventListener('mouseleave', iniciarAuto);\n      }\n\n      document.addEventListener('DOMContentLoaded', function(){\n        const left = document.querySelector('.partner-arrow-left');\n        const right = document.querySelector('.partner-arrow-right');\n\n        if (left) {\n          left.addEventListener('click', function(e){\n            e.preventDefault();\n            e.stopPropagation();\n            mover(-1);\n          });\n        }\n\n        if (right) {\n          right.addEventListener('click', function(e){\n            e.preventDefault();\n            e.stopPropagation();\n            mover(1);\n          });\n        }\n\n        iniciarArraste();\n        iniciarAuto();\n      });\n    })();\n  </script>\n\n<script>\ndocument.addEventListener('DOMContentLoaded', () => {\n  const navigation = document.querySelector('#mainNavigation');\n  document.querySelectorAll('.tab-link').forEach(link => link.addEventListener('click', () => {\n    document.body.classList.remove('menu-open');\n  }));\n  document.addEventListener('click', event => {\n    if (document.body.classList.contains('menu-open') && !event.target.closest('.nav')) {\n      document.body.classList.remove('menu-open');\n    }\n  });\n  document.addEventListener('keydown', event => {\n    if (event.key === 'Escape') document.body.classList.remove('menu-open');\n  });\n});\n</script>\n<style id=\"coopex-premium-glass-2026\">\n\n/* COOPEX Liquid Glass – design editorial 2026; preserva conteúdo e recursos originais */\n:root{--ink:#0b2850;--sub:#4b688b;--royal:#0752b7;--emerald:#04b678;--mist:#eff7ff;--pane:rgba(255,255,255,.76);--hair:rgba(255,255,255,.91);--shadow:0 22px 64px rgba(15,68,127,.10)}\nhtml{scroll-behavior:smooth}\nbody{background:radial-gradient(ellipse at 3% 12%,rgba(99,181,243,.18),transparent 35%),radial-gradient(ellipse at 95% 25%,rgba(20,189,139,.12),transparent 29%),linear-gradient(135deg,#f6fbff,#eaf5ff 65%,#f4fdfb);font-family:Inter,system-ui,-apple-system,\"Segoe UI\",sans-serif;color:var(--ink);overflow-x:hidden}\nbody:before{position:fixed;inset:0;pointer-events:none;background:linear-gradient(130deg,transparent 20%,rgba(255,255,255,.15) 49%,transparent 70%);content:\"\";z-index:-1}\n.topo{position:sticky;top:0;z-index:100;background:rgba(255,255,255,.74)!important;border-bottom:1px solid rgba(255,255,255,.95);box-shadow:0 6px 30px rgba(16,74,131,.075)!important;backdrop-filter:blur(26px) saturate(170%);-webkit-backdrop-filter:blur(26px) saturate(170%)}\n.container{width:min(1500px,calc(100% - 56px))}\n.nav{min-height:72px!important;display:grid!important;grid-template-columns: minmax(160px,235px) minmax(90px,125px) minmax(0,1fr);gap:14px;align-items:center;padding:6px 0!important}\n.brand{min-width:0!important;justify-content:start!important;background:transparent!important}\n.brand img{height:55px!important;width:auto!important;max-width:210px!important;filter:drop-shadow(0 6px 12px rgba(13,68,120,.12))!important;object-fit:contain!important}\n.somos-wrap{position:static!important;transform:none!important;left:auto!important;top:auto!important;pointer-events:none!important;justify-self:center}\n.somos-wrap img{height:44px!important;width:auto!important;max-width:115px!important;filter:none!important}\n.links{padding:0!important;margin:0!important;gap:2px!important;min-width:0;display:flex;justify-content:flex-end}\n.links :is(button,a){border:1px solid transparent!important;border-radius:12px!important;background:transparent!important;color:#284c77!important;font-weight:700!important;font-size:clamp(11px,.82vw,13px)!important;line-height:1.2!important;padding:11px 9px!important;white-space:nowrap;transition:background .18s,box-shadow .18s}\n.links :is(button,a):hover,.links :is(button,a).active{background:rgba(255,255,255,.97)!important;border-color:#dae9fa!important;color:#0751b5!important;box-shadow:0 4px 14px rgba(11,77,140,.08)}\n.menu-btn{background:rgba(255,255,255,.83)!important;color:#0b4eac!important;border:1px solid #dae8f7!important}\nmain{min-height:0}\n.page-section{min-height:0!important}\n.secao,.hero,.home-reviews{background:transparent!important;padding:clamp(15px,2vw,26px) 0!important}\n.hero{padding:14px 0 5px!important}\n.hero-banner{height:clamp(360px,57vh,650px)!important;min-height:0!important;border:1px solid rgba(255,255,255,.95)!important;border-radius:29px!important;box-shadow:var(--shadow)!important;overflow:hidden}\n.hero-shade{background:linear-gradient(90deg,rgba(246,251,255,.99),rgba(246,251,255,.95) 27%,rgba(242,250,255,.66) 51%,rgba(242,250,255,.07) 80%)!important}\n.hero-copy{width:min(600px,53%)!important;height:100%!important;min-height:0!important;justify-content:center!important;padding:clamp(22px,3vw,46px)!important}\n.hero-copy h1{font-size:clamp(31px,3.3vw,54px)!important;letter-spacing:-1.7px!important;line-height:1.05!important;margin:11px 0!important;font-weight:820}\n.hero-copy>p{font-size:clamp(13px,1.02vw,16px)!important;line-height:1.48!important;margin-bottom:16px!important;max-width:510px}\n.tag{background:rgba(255,255,255,.75)!important;border:1px solid rgba(198,219,242,.75)!important;font-weight:700!important;color:#0b55ae!important}\n.btn{border-radius:14px!important;min-height:44px!important;padding:11px 18px!important;font-weight:750!important;transition:transform .18s,box-shadow .18s}\n.btn:hover{transform:translateY(-2px)}\n.btn.primary{background:linear-gradient(145deg,#02bb81,#059e70)!important;box-shadow:0 11px 25px rgba(0,163,115,.16)!important}\n.btn.secondary{background:rgba(255,255,255,.86)!important;border-color:#d4e5f8!important}\n.selo-utilidade-box{margin-top:17px!important;border-radius:17px!important;padding:9px 13px!important;gap:12px!important;max-width:480px!important;background:rgba(255,255,255,.81)!important;border:1px solid #fff!important;backdrop-filter:blur(15px);box-shadow:0 8px 21px rgba(11,68,121,.10)!important}\n.selo-utilidade-box img{width:59px!important;height:59px!important;filter:none!important}\n.selo-utilidade-box strong{font-size:13px!important;margin-bottom:2px!important}\n.selo-utilidade-box p{font-size:11.5px!important;line-height:1.3!important}\n.home-reviews{padding:6px 0 14px!important}\n.reviews-grid{grid-template-columns:minmax(200px,.75fr) minmax(0,3fr)!important;gap:12px!important}\n.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.partner,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card{border-radius:20px!important;background:rgba(255,255,255,.76)!important;border:1px solid rgba(255,255,255,.92)!important;backdrop-filter:blur(18px) saturate(148%);-webkit-backdrop-filter:blur(18px) saturate(148%);box-shadow:0 13px 34px rgba(17,75,133,.09)!important}\n.reviews-title,.review-card{padding:13px 15px!important;min-height:0!important}\n.reviews-title h2{font-size:20px!important;margin:10px 0 8px!important;line-height:1.1!important}\n.reviews-title p{font-size:12px!important;line-height:1.3!important}\n.reviews-cards{gap:10px!important}\n.review-card p{font-size:12px!important;line-height:1.32!important;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}\n.review-card{min-height:150px!important}\n.review-top strong{font-size:13px!important}\n.review-date{font-size:10px}\n.avatar-google-img{height:33px!important;width:33px!important}\n.footer-royal{padding:8px 0!important;background:linear-gradient(115deg,#05397b,#0d56a7)!important;box-shadow:none!important}\n.footer-royal-grid{min-height:42px!important}\n.footer-logo-coopex{height:37px!important;filter:none!important}\n.footer-logo-somos{height:31px!important;filter:none!important}\n.footer-policy,.footer-copy{font-size:11px!important}\n.two-col{display:grid!important;grid-template-columns:minmax(0,1.25fr) minmax(290px,.77fr)!important;align-items:start!important;gap:22px!important}\n.two-col h2,.center h2,.work-info h2,.contato h2{font-size:clamp(28px,2.7vw,41px)!important;letter-spacing:-1.15px!important;line-height:1.08!important;margin:9px 0 16px!important}\n.two-col p,.center p,.work-info p,.contato p{font-size:14px!important;line-height:1.5!important}\n.texto-sobre-admin{font-size:14px!important;line-height:1.55!important;text-align:left!important;white-space:pre-line!important;display:-webkit-box;-webkit-line-clamp:10;-webkit-box-orient:vertical;overflow:hidden}\n.about-open{border:1px solid #d5e6f7;background:rgba(255,255,255,.75);color:#0a57b7;border-radius:12px;padding:10px 15px;margin-top:12px;font-weight:750;cursor:pointer}\n.glass-dialog{border:1px solid #fff;background:rgba(247,252,255,.96);border-radius:22px;box-shadow:0 25px 80px rgba(10,36,78,.23);max-width:680px;width:calc(100% - 30px);max-height:78vh;padding:24px;backdrop-filter:blur(22px);color:var(--ink)}\n.glass-dialog::backdrop{background:rgba(9,29,60,.48);backdrop-filter:blur(4px)}\n.glass-dialog-top{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #d5e7f8;padding-bottom:14px}\n.glass-dialog-top button{background:white;border:1px solid #d6e7fb;padding:8px 12px;border-radius:12px;cursor:pointer}\n.glass-dialog-content{margin-top:14px;white-space:pre-line;overflow-y:auto;max-height:55vh;line-height:1.75;font-size:15px}\n.stats-modern{gap:9px!important}\n.stats-modern .stat-card{min-height:0!important;padding:15px 14px 14px 62px!important;border-radius:18px!important}\n.stats-modern .stat-icon{left:14px!important;top:15px!important;width:35px!important;height:35px!important;border-radius:11px!important;font-size:17px!important}\n.stats-modern .stat-card strong{font-size:18px!important;margin-bottom:3px!important}\n.stats-modern .stat-card small{font-size:12px!important;line-height:1.28!important}\n.info-grid-site{margin-top:17px!important;gap:12px!important}\n.info-grid-site article{padding:16px!important}\n.info-grid-site h3{font-size:16px!important;margin:0 0 7px!important}\n.info-grid-site p{font-size:12.5px!important;line-height:1.42!important;margin:0!important}\n#servicos .center{margin-bottom:25px!important}\n#servicos .cards{gap:15px!important}\n#servicos .card{position:relative;overflow:hidden;min-height:370px!important;padding:26px!important;transition:transform .2s}\n#servicos .card:before{content:\"\";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,#1364d5,#42d6a6)}\n#servicos .card:hover{transform:translateY(-4px)}\n#servicos .card-icon{font-size:30px!important;height:42px}\n#servicos .card h3{font-size:23px!important;letter-spacing:-.55px!important}\n#servicos .card ul{padding-left:21px!important}\n#servicos .card li{font-size:15px!important;line-height:2!important;color:#365980}\n.service-intro{font-size:14px!important;color:#547294!important;line-height:1.45!important;min-height:44px;margin:10px 0 14px!important}\n.partner-carousel-area{grid-template-columns:40px minmax(0,1fr) 40px!important;gap:8px!important;margin-top:20px!important}\n.partner-arrow{width:39px!important;height:39px!important;font-size:28px!important;box-shadow:none!important;background:rgba(255,255,255,.9)!important}\n.partner-carousel{padding:14px 8px!important}\n.partner-carousel .partner-track{gap:14px!important}\n.partner-carousel .partner{flex:0 0 220px!important;min-width:220px!important;width:220px!important;min-height:167px!important;padding:19px!important;border-radius:19px!important;box-shadow:0 8px 23px rgba(14,69,117,.08)!important;transition:transform .18s}\n.partner-carousel .partner img{max-height:100px!important;max-width:175px!important;object-fit:contain!important}\n.partner-carousel .partner span{font-size:13px!important;line-height:1.25!important}\n.bau-ads-grid,.anuncio-info-grid{gap:13px!important}\n.bau-ad-card{padding:12px!important}\n.bau-ad-card img,.bau-ad-placeholder{height:clamp(140px,24vh,220px)!important;object-fit:contain!important;border-radius:14px!important}\n.bau-ad-card strong{font-size:13px!important}\n.anuncio-info-grid{margin-top:13px!important}\n.anuncio-info-grid article,.anuncio-cta{padding:15px!important}\n.anuncio-info-grid h3{font-size:16px!important;margin:0 0 7px!important}\n.anuncio-info-grid p,.anuncio-cta p{font-size:12px!important;line-height:1.4!important}\n.anuncio-cta{margin-top:13px!important}\n.anuncio-cta h3{font-size:17px!important;margin:0 0 6px!important}\n.trabalhe-grid{grid-template-columns:minmax(0,.98fr) minmax(0,1.02fr)!important;gap:16px!important;align-items:start!important}\n.work-info,.work-form{padding:19px!important}\n.work-info h2{font-size:30px!important;margin:8px 0 12px!important}\n.work-info>p{font-size:13px!important;line-height:1.42!important}\n.bau-box,.docs-box{margin-top:10px!important;padding:12px!important;border-radius:15px!important;background:rgba(245,251,255,.7)!important}\n.bau-box h3{font-size:15px!important}\n.bau-subtitle{font-size:12px;color:#547294}\n.bau-img{height:145px!important;width:100%!important;object-fit:contain!important}\n.bau-details p{font-size:12px!important;line-height:1.4!important;margin:5px 0!important}\n.docs-box>summary{display:flex;align-items:center;justify-content:space-between;cursor:pointer;font-size:14px;font-weight:750;color:#0c3975;list-style:none}\n.docs-box>summary span{font-size:12px;color:#0c62bb}\n.docs-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:5px!important;list-style:none!important;padding:7px 0 0!important;margin:0!important}\n.docs-list li{border:1px solid #e1effb;border-radius:9px;background:#fff;padding:6px 9px!important;font-size:11px!important}\n.work-form h3{font-size:18px!important}\n.work-form label{font-size:13px!important;margin-bottom:9px!important}\n.work-form input:not([type=checkbox]),.work-form select{min-height:39px!important;padding:8px 10px!important;border-radius:10px!important;font-size:14px!important}\n.work-form .form-note{font-size:11px!important}\n.contato-grid{gap:14px!important}\n.contact-list{gap:10px!important}\n.contact-list a,.contact-list>div{padding:12px!important}\n.contact-list strong{font-size:14px!important}\n.contact-list small{font-size:12px!important}\n.contato-card{padding:19px!important}\n.mapa-card{padding:10px!important}\n.mapa-card iframe{height:clamp(210px,37vh,370px)!important;border-radius:16px!important}\n.floating-delivery{border-radius:17px!important;box-shadow:0 9px 22px rgba(2,150,103,.18)!important}\n@media(min-width:1100px){\n  .page-section.active{min-height:0!important}\n  #sobre .secao,#anuncie .secao,#trabalhe .secao,#contato .secao,#parceiros .secao{padding:clamp(13px,2vh,28px) 0!important}\n  #inicio .hero-banner{height:clamp(340px,54vh,625px)!important}\n  #inicio .reviews-grid{min-height:0}\n  #sobre .two-col{gap:18px!important}\n}\n@media(min-width:1100px) and (max-height:800px){\n  #inicio .hero-banner{height:51vh!important}\n  #inicio .hero-copy{padding:24px 32px!important}\n  #inicio .hero-copy h1{font-size:clamp(28px,3vw,46px)!important}\n  #inicio .selo-utilidade-box{margin-top:10px!important}\n  #sobre .texto-sobre-admin{-webkit-line-clamp:7}\n  #sobre .stats-modern .stat-card{padding-top:10px!important;padding-bottom:9px!important}\n  #sobre .info-grid-site article{padding:11px!important}\n  #anuncie .bau-ad-card img{height:18vh!important}\n  #trabalhe .bau-img{height:95px!important}\n  #trabalhe .work-form label{margin-bottom:6px!important}\n  #trabalhe .work-info>p{font-size:12px!important}\n}\n@media(max-width:1150px){\n  .container{width:calc(100% - 36px)}\n  .nav{display:flex!important;justify-content:space-between;flex-wrap:wrap}\n  .brand img{height:48px!important}\n  .somos-wrap{display:flex!important;position:static!important;transform:none!important}\n  .somos-wrap img{height:37px!important}\n  .links{padding:0!important}\n  .links :is(button,a){font-size:11px!important;padding:9px 6px!important}\n}\n@media(max-width:980px){\n  .nav{display:grid!important;grid-template-columns:minmax(0,1fr) auto auto;gap:9px}\n  .brand img{height:44px!important;max-width:min(190px,46vw)!important}\n  .somos-wrap img{height:32px!important;max-width:92px!important}\n  .menu-btn{display:block!important;padding:8px 12px!important}\n  .links{display:none!important;position:absolute;left:0;right:0;top:calc(100% + 6px);z-index:60;padding:12px!important;background:rgba(247,252,255,.96)!important;border:1px solid white;border-radius:20px;box-shadow:0 17px 43px rgba(6,51,112,.2);backdrop-filter:blur(22px)}\n  body.menu-open .links{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px!important}\n  .links :is(button,a){font-size:13px!important;white-space:normal!important;min-height:47px}\n  .hero-banner{height:auto!important;min-height:0!important}\n  .hero-copy{min-height:440px!important;width:min(660px,75%)!important}\n  .two-col{grid-template-columns:1fr!important}\n  .texto-sobre-admin{-webkit-line-clamp:unset;display:block;overflow:visible}\n  .about-open{display:none}\n  .stats-modern{grid-template-columns:repeat(3,1fr)!important}\n  .info-grid-site{grid-template-columns:repeat(2,1fr)!important}\n  .trabalhe-grid,.contato-grid{grid-template-columns:1fr!important}\n  .contact-list{grid-template-columns:repeat(2,1fr)!important}\n}\n@media(max-width:650px){\n  .container{width:calc(100% - 24px)}\n  .nav{min-height:64px!important}\n  .brand img{height:39px!important;max-width:170px!important}\n  .somos-wrap img{height:26px!important;max-width:72px!important}\n  .hero{padding:11px 0 4px!important}\n  .hero-banner{min-height:0!important;border-radius:21px!important;height:auto!important}\n  .hero-shade{background:linear-gradient(180deg,rgba(246,252,255,.98),rgba(246,252,255,.92) 55%,rgba(246,252,255,.75))!important}\n  .hero-copy{width:100%!important;min-height:0!important;padding:25px 19px 19px!important}\n  .hero-copy h1{font-size:clamp(29px,8vw,39px)!important;line-height:1.08!important;letter-spacing:-.8px!important}\n  .hero-copy>p{font-size:14px!important}\n  .actions{flex-direction:column!important}\n  .actions .btn{width:100%}\n  .selo-utilidade-box{margin-top:13px!important}\n  .selo-utilidade-box img{height:52px!important;width:52px!important}\n  .reviews-grid,.reviews-cards,.cards,.info-grid-site,.stats-modern,.anuncio-info-grid,.bau-ads-grid,.contact-list{grid-template-columns:1fr!important}\n  .home-reviews{padding:12px 0!important}\n  .reviews-title,.review-card{padding:15px!important}\n  .review-card p{-webkit-line-clamp:unset}\n  .two-col h2,.center h2,.work-info h2,.contato h2{font-size:29px!important}\n  .secao{padding:20px 0!important}\n  #servicos .card{min-height:0!important;padding:21px!important}\n  .service-intro{min-height:0}\n  .partner-carousel-area{grid-template-columns:34px minmax(0,1fr) 34px!important}\n  .partner-arrow{width:33px!important;height:35px!important;font-size:23px!important}\n  .partner-carousel .partner{flex-basis:180px!important;min-width:180px!important;width:180px!important}\n  .docs-list{grid-template-columns:1fr!important}\n  .bau-ad-card img{height:190px!important}\n  .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:8px!important}\n  .footer-policy,.footer-copy{justify-self:center!important;text-align:center!important}\n  .floating-delivery{bottom:12px!important;right:12px!important}\n  .floating-delivery strong{display:none}\n}\n@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;animation-duration:.01ms!important;transition-duration:.01ms!important}}\n\n\n/* Preserva os arquivos originais da identidade visual e apresenta símbolo e nome lado a lado */\n.brand{display:flex!important;align-items:center!important;gap:0!important}\n.coopex-brand-icon{position:relative;display:block;flex:0 0 53px;width:53px;height:55px;overflow:hidden}\n.coopex-brand-icon img{position:absolute!important;width:135px!important;height:135px!important;max-width:none!important;left:-40px!important;top:-10px!important;object-fit:contain!important;filter:none!important}\n.brand .coopex-brand-word{width:165px!important;height:auto!important;max-width:165px!important;object-fit:contain!important}\n@media(max-width:650px){\n .coopex-brand-icon{flex-basis:38px;width:38px;height:41px}\n .coopex-brand-icon img{width:98px!important;height:98px!important;left:-29px!important;top:-8px!important}\n .brand .coopex-brand-word{width:min(131px,31vw)!important;max-width:min(131px,31vw)!important;height:auto!important}\n}\n\n.brand .coopex-brand-official{display:block!important;width:min(240px,100%)!important;max-width:240px!important;height:auto!important;max-height:68px!important;object-fit:contain!important;mix-blend-mode:multiply;filter:none!important}\n.footer-logos .footer-logo-coopex{height:auto!important;width:120px!important;max-height:52px!important;object-fit:contain!important;background:rgba(255,255,255,.94)!important;border-radius:8px!important;padding:2px 4px!important;filter:none!important}\n@media(max-width:650px){.brand .coopex-brand-official{width:min(167px,43vw)!important;max-height:52px!important}}\n</style>\n<style id=\"coopex-aurora-glass-2026\">\n\n/* COOPEX | Aurora Glass — public site only. Existing content, images and endpoints are unchanged. */\n.coopex-liquid{\n --lg-bg:#061a2d;--lg-deep:#041321;--lg-white:#f3faff;--lg-muted:#c0d5e8;\n --lg-blue:#58b9ff;--lg-green:#63edaa;--lg-border:rgba(194,226,255,.23);\n --lg-panel:linear-gradient(151deg,rgba(166,218,255,.15) 0%,rgba(77,137,189,.10) 48%,rgba(20,55,89,.29) 100%);\n --lg-shadow:0 14px 38px rgba(0,8,25,.23),inset 0 1px 0 rgba(255,255,255,.13);\n --azul-escuro:#f3faff;--texto:#eef8ff;--muted:#c0d5e8;--borda:rgba(195,225,255,.20);\n min-height:100vh;min-height:100svh;display:flex;flex-direction:column;\n font-family:Inter,-apple-system,BlinkMacSystemFont,\"Segoe UI\",Arial,sans-serif;\n color:var(--lg-white);background:\n radial-gradient(ellipse at 93% 6%,rgba(8,129,126,.24),transparent 42%),\n radial-gradient(ellipse at 6% 15%,rgba(25,104,209,.29),transparent 46%),\n linear-gradient(145deg,#071c32 0%,#0c2942 48%,#051523 100%) !important;\n background-attachment:fixed!important;\n overflow-x:hidden;font-size:15px;line-height:1.52;\n}\n.coopex-liquid:before{display:none!important}\n.coopex-liquid *{box-sizing:border-box}\n.coopex-liquid main{flex:1 0 auto;display:flex;flex-direction:column;min-height:0;width:100%;padding:0}\n.coopex-liquid .container{width:calc(100% - clamp(28px,4vw,72px))!important;max-width:none!important;margin-inline:auto!important;min-width:0}\n.coopex-liquid main>.page-section{display:none!important;min-height:0!important;width:100%}\n.coopex-liquid main>.page-section.active{display:flex!important;flex:1 0 auto;flex-direction:column;animation:coopexAppear .28s ease-out both}\n.coopex-liquid main>.page-section>.secao{width:100%;flex:1;min-width:0;padding:clamp(24px,4.4vh,46px) 0!important;background:transparent!important}\n@keyframes coopexAppear{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}\n.coopex-liquid :is(a,button,input,select,summary):focus-visible{outline:3px solid #60d8ff!important;outline-offset:4px}\n.coopex-liquid button{touch-action:manipulation}\n.coopex-liquid img{max-width:100%}\n.coopex-liquid .topo{position:sticky!important;top:0!important;z-index:100!important;padding:10px 0 6px!important;background:linear-gradient(180deg,rgba(5,21,39,.90),rgba(5,21,39,.34))!important;border:0!important;box-shadow:none!important;backdrop-filter:none!important}\n.coopex-liquid .topo .container.nav{\n width:calc(100% - clamp(20px,2.6vw,48px))!important;display:grid!important;\n grid-template-columns:minmax(175px,clamp(175px,17vw,248px)) minmax(70px,clamp(70px,8vw,112px)) minmax(0,1fr)!important;\n min-height:76px!important;align-items:center!important;justify-content:normal!important;gap:clamp(8px,1.1vw,18px)!important;\n padding:8px clamp(12px,1.7vw,26px)!important;position:relative!important;\n border:1px solid rgba(255,255,255,.95)!important;border-radius:24px!important;\n background:linear-gradient(150deg,rgba(255,255,255,.98),rgba(222,240,255,.92) 60%,rgba(226,251,244,.96))!important;\n box-shadow:0 10px 34px rgba(0,9,26,.30),inset 0 1px 1px #fff,inset 0 -3px 9px rgba(89,155,207,.10)!important;\n -webkit-backdrop-filter:blur(22px) saturate(150%);backdrop-filter:blur(22px) saturate(150%)\n}\n.coopex-liquid .topo .brand{display:flex!important;align-items:center!important;min-width:0!important;width:100%!important;border:0!important;background:transparent!important;box-shadow:none!important;padding:0!important;justify-content:flex-start!important}\n.coopex-liquid .topo .brand .coopex-brand-official{\n display:block!important;width:min(100%,246px)!important;height:auto!important;max-height:65px!important;\n max-width:100%!important;object-fit:contain!important;mix-blend-mode:multiply!important;filter:none!important\n}\n.coopex-liquid .topo .somos-wrap{display:flex!important;position:static!important;transform:none!important;justify-self:center!important;align-self:center!important;min-width:0!important}\n.coopex-liquid .topo .somos-wrap img{height:clamp(32px,3.3vw,46px)!important;max-width:100%!important;width:auto!important;object-fit:contain!important;filter:none!important}\n.coopex-liquid .topo .links{position:static!important;display:flex!important;align-items:center!important;justify-content:flex-end!important;min-width:0!important;gap:4px!important;margin:0!important;padding:0!important;background:transparent!important;box-shadow:none!important;border:0!important;white-space:normal!important}\n.coopex-liquid .topo .links :is(button,a){\n flex:0 1 auto;min-height:43px!important;padding:10px clamp(7px,.68vw,13px)!important;border:1px solid transparent!important;border-radius:13px!important;\n background:transparent!important;color:#153e65!important;white-space:nowrap!important;line-height:1.18!important;font-weight:750!important;\n font-size:clamp(11.5px,.88vw,14px)!important;letter-spacing:-.12px;transition:background .2s,box-shadow .2s,transform .2s\n}\n.coopex-liquid .topo .links :is(button,a):hover{background:rgba(255,255,255,.86)!important;border-color:rgba(73,140,203,.20)!important;color:#084b9f!important}\n.coopex-liquid .topo .links :is(button,a).active{\n color:#fff!important;border-color:#65b8ef!important;\n background:linear-gradient(150deg,#409be1,#0d5bb5 65%,#124f97)!important;\n box-shadow:0 6px 12px rgba(16,85,165,.23),inset 0 1px 1px rgba(255,255,255,.51),inset 0 -2px 5px rgba(0,33,102,.20)!important\n}\n.coopex-liquid .topo .menu-btn{display:none!important}\n.coopex-liquid .hero,.coopex-liquid .home-reviews{background:transparent!important}\n.coopex-liquid #inicio .hero{padding:clamp(9px,1.6vh,20px) 0 8px!important}\n.coopex-liquid #inicio .hero-banner{\n display:flex!important;align-items:stretch;position:relative!important;isolation:isolate;\n height:auto!important;min-height:clamp(350px,51vh,630px)!important;aspect-ratio:auto!important;\n border:1px solid rgba(184,226,255,.40)!important;border-radius:clamp(24px,2.3vw,38px)!important;\n overflow:hidden!important;background:linear-gradient(118deg,#0e304e 5%,#123d60 55%,#087d80 100%)!important;\n box-shadow:0 23px 64px rgba(0,7,20,.36),inset 0 1px 1px rgba(255,255,255,.30)!important\n}\n.coopex-liquid #inicio .hero-banner:after{\n content:\"\";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:3;\n box-shadow:inset 0 1px 2px rgba(255,255,255,.40),inset 0 -1px 2px rgba(0,0,0,.32);\n background:linear-gradient(130deg,rgba(199,236,255,.09),transparent 28%,transparent 75%,rgba(70,224,181,.07))\n}\n.coopex-liquid #inicio .hero-bg{position:absolute!important;inset:0 0 0 auto!important;width:67%!important;height:100%!important;max-width:none!important;object-fit:cover!important;object-position:center!important;display:block!important;z-index:0}\n.coopex-liquid #inicio .hero-placeholder-bg{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;padding:clamp(24px,6vw,80px) 7% clamp(24px,6vw,80px) 24%!important;text-align:center;color:#e6f8ff!important;background:radial-gradient(ellipse at 74% 45%,#1f6f91,transparent 67%),linear-gradient(145deg,#173f62,#0a3149)!important}\n.coopex-liquid #inicio .hero-placeholder-bg span{color:#b9d7e8!important}\n.coopex-liquid #inicio .hero-shade{position:absolute!important;inset:0!important;z-index:1;background:linear-gradient(90deg,#0c2843 0%,#0d304d 27%,rgba(10,36,61,.98) 40%,rgba(11,42,64,.70) 53%,rgba(7,31,49,.12) 75%,transparent 100%)!important}\n.coopex-liquid #inicio .hero-copy{\n position:relative!important;z-index:2!important;display:flex!important;justify-content:center!important;align-items:flex-start!important;\n width:min(62%,740px)!important;min-height:0!important;height:auto!important;\n padding:clamp(24px,3.4vw,60px)!important;\n}\n.coopex-liquid #inicio .hero-copy h1{color:#fff!important;font-size:clamp(32px,3.5vw,62px)!important;line-height:1.045!important;font-weight:820!important;letter-spacing:-.045em!important;margin:15px 0 14px!important;max-width:18ch;text-wrap:balance;overflow-wrap:anywhere;text-shadow:0 3px 22px rgba(0,10,24,.18)}\n.coopex-liquid #inicio .hero-copy>p{color:#d3e8f7!important;font-size:clamp(14px,1.17vw,18px)!important;line-height:1.55!important;max-width:49ch!important;margin:0 0 20px!important}\n.coopex-liquid .tag{display:inline-flex!important;align-items:center;gap:7px;max-width:100%!important;white-space:normal!important;width:max-content!important;color:#d9f2ff!important;background:linear-gradient(150deg,rgba(99,174,230,.22),rgba(25,83,127,.26))!important;border:1px solid rgba(157,217,253,.34)!important;border-radius:99px!important;padding:7px 12px!important;font-size:12px!important;font-weight:750!important;letter-spacing:.025em}\n.coopex-liquid .tag.verde{color:#adffdf!important;background:rgba(26,152,115,.16)!important;border-color:rgba(94,223,173,.29)!important}\n.coopex-liquid .actions{display:flex!important;flex-wrap:wrap!important;gap:11px!important;width:100%!important}\n.coopex-liquid .btn{border-radius:15px!important;min-height:47px!important;padding:12px 19px!important;font-size:14px!important;font-weight:800!important;line-height:1.25!important;letter-spacing:.005em;transition:transform .18s,box-shadow .18s,filter .18s;white-space:normal!important;text-align:center!important}\n.coopex-liquid .btn.primary,.coopex-liquid .floating-delivery{\n color:#032d24!important;background:linear-gradient(155deg,#a3ffd4,#4ee7a4 30%,#14c684 68%,#08ab77)!important;border:1px solid rgba(181,255,220,.85)!important;\n box-shadow:0 9px 24px rgba(1,117,77,.29),inset 0 1px 2px #d4ffeb,inset 0 -3px 6px rgba(0,82,58,.22)!important\n}\n.coopex-liquid .btn.secondary{color:#f1faff!important;background:linear-gradient(150deg,rgba(204,237,255,.25),rgba(94,158,205,.14))!important;border:1px solid rgba(195,231,255,.42)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.27),0 5px 15px rgba(0,0,0,.12)!important}\n@media(hover:hover){.coopex-liquid .btn:hover{transform:translateY(-2px);filter:brightness(1.07)}.coopex-liquid .btn:active{transform:translateY(1px)}}\n.coopex-liquid #inicio .selo-utilidade-box{background:linear-gradient(125deg,rgba(209,240,255,.17),rgba(64,122,164,.13))!important;border:1px solid rgba(177,224,255,.27)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 9px 25px rgba(0,11,28,.14)!important;border-radius:17px!important;padding:10px 14px!important;gap:13px!important;margin-top:17px!important;max-width:510px!important}\n.coopex-liquid #inicio .selo-utilidade-box img{height:58px!important;width:58px!important;flex-shrink:0;object-fit:contain!important;filter:none!important}\n.coopex-liquid #inicio .selo-utilidade-box strong{color:#f4faff!important;font-size:14px!important;margin-bottom:3px!important}\n.coopex-liquid #inicio .selo-utilidade-box p{color:#c7deee!important;font-size:12px!important;line-height:1.42!important;margin:0!important}\n.coopex-liquid .home-reviews{padding:8px 0 20px!important}\n.coopex-liquid .reviews-grid{display:grid!important;grid-template-columns:minmax(185px,.72fr) minmax(0,3fr)!important;gap:14px!important;align-items:stretch!important}\n.coopex-liquid .reviews-cards{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:14px!important;min-width:0}\n.coopex-liquid :is(.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card){\n background:var(--lg-panel)!important;border:1px solid var(--lg-border)!important;border-radius:22px!important;\n box-shadow:var(--lg-shadow)!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;min-width:0;color:var(--lg-white)!important\n}\n.coopex-liquid .reviews-title{display:flex!important;flex-direction:column!important;justify-content:center!important;min-height:148px!important;padding:17px 19px!important;background:linear-gradient(145deg,rgba(68,147,211,.25),rgba(44,108,155,.14))!important}\n.coopex-liquid .reviews-title h2{font-size:clamp(20px,1.55vw,27px)!important;line-height:1.12!important;letter-spacing:-.035em!important;color:#fff!important;margin:9px 0 6px!important}\n.coopex-liquid .reviews-title p{color:var(--lg-muted)!important;font-size:12.5px!important;line-height:1.42!important;margin:0!important}\n.coopex-liquid .google-pill{color:#eaf5ff!important;background:rgba(255,255,255,.09)!important;border:1px solid rgba(255,255,255,.20)!important;box-shadow:none!important;font-size:11px!important}\n.coopex-liquid .google-pill strong,.coopex-liquid .g-mark{background:#fff!important;color:#1766df!important}\n.coopex-liquid .review-card{padding:17px 18px!important;min-height:148px!important;height:auto!important;display:flex!important;flex-direction:column!important;justify-content:flex-start!important;transition:background .2s,transform .2s}\n.coopex-liquid .review-top strong{color:#fff!important;font-size:14px!important;overflow-wrap:anywhere}\n.coopex-liquid .review-top small,.coopex-liquid .review-date{color:#b4cce0!important}\n.coopex-liquid .review-card p{color:#dfedf8!important;font-size:13.5px!important;line-height:1.48!important;display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important;white-space:normal!important;margin:6px 0 9px!important;overflow-wrap:anywhere}\n.coopex-liquid .review-date{font-size:11px!important;margin-top:auto!important}\n.coopex-liquid .stars{color:#ffcb69!important;letter-spacing:2px!important;font-size:16px!important;margin-top:7px!important}\n.coopex-liquid .avatar-google,.coopex-liquid .avatar-google-img{width:37px!important;height:37px!important;flex-shrink:0}\n.coopex-liquid .avatar-google{background:#d3efff!important;color:#125496!important}\n.coopex-liquid .review-card:hover,.coopex-liquid .contact-list a:hover{transform:translateY(-2px);border-color:rgba(112,220,255,.5)!important}\n.coopex-liquid main .secao :is(h2,h3){color:#f2faff!important}\n.coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) h2{font-size:clamp(30px,3.15vw,52px)!important;line-height:1.08!important;letter-spacing:-.045em!important;margin:12px 0 15px!important;font-weight:820!important;text-wrap:balance}\n.coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) p{color:var(--lg-muted)!important;font-size:15px!important;line-height:1.58!important}\n.coopex-liquid .center{max-width:850px!important;margin:0 auto clamp(22px,3vh,37px)!important;text-align:center!important}\n.coopex-liquid .center p{max-width:75ch!important;margin:0 auto!important}\n.coopex-liquid #sobre .two-col{display:grid!important;grid-template-columns:minmax(0,1.5fr) minmax(275px,.8fr)!important;align-items:stretch!important;gap:20px!important}\n.coopex-liquid #sobre .two-col>div:first-child{padding:clamp(20px,2.8vw,40px)!important;border:1px solid var(--lg-border);border-radius:26px;background:var(--lg-panel);box-shadow:var(--lg-shadow);min-width:0}\n.coopex-liquid #sobre .texto-sobre-admin{color:#d2e5f4!important;font-size:clamp(14px,1.02vw,16px)!important;line-height:1.65!important;white-space:pre-line!important;display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important;max-height:none!important}\n.coopex-liquid .about-open{color:#d8f5ff!important;border:1px solid rgba(152,214,255,.33)!important;background:rgba(125,190,238,.13)!important;border-radius:12px!important;padding:10px 14px!important;margin-top:15px!important;font-size:13px!important;font-weight:750!important;cursor:pointer}\n.coopex-liquid #sobre .stats-modern{display:grid!important;grid-template-columns:1fr!important;gap:12px!important;align-content:stretch!important}\n.coopex-liquid #sobre .stats-modern .stat-card{position:relative!important;display:flex!important;flex-direction:column!important;justify-content:center!important;padding:19px 17px 19px 76px!important;min-height:95px!important;overflow-wrap:anywhere}\n.coopex-liquid #sobre .stats-modern .stat-icon{left:18px!important;top:50%!important;transform:translateY(-50%)!important;width:44px!important;height:44px!important;background:linear-gradient(155deg,rgba(148,220,255,.27),rgba(47,117,163,.20))!important;border:1px solid rgba(195,234,255,.33)!important;border-radius:15px!important;font-size:21px!important;box-shadow:inset 0 1px 1px rgba(255,255,255,.25)!important}\n.coopex-liquid #sobre .stat-card strong{color:#f4faff!important;font-size:clamp(19px,1.65vw,26px)!important;margin:0 0 4px!important;font-weight:800!important}\n.coopex-liquid #sobre .stat-card small{color:var(--lg-muted)!important;font-size:13px!important;line-height:1.4!important}\n.coopex-liquid #sobre .info-grid-site{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:14px!important;margin-top:20px!important;width:calc(100% - clamp(28px,4vw,72px))!important;max-width:none!important;margin-inline:auto!important}\n.coopex-liquid #sobre .info-grid-site article{padding:clamp(17px,1.8vw,26px)!important}\n.coopex-liquid #sobre .info-grid-site h3{font-size:18px!important;margin:0 0 10px!important}\n.coopex-liquid #sobre .info-grid-site p{color:#c9deee!important;font-size:14px!important;line-height:1.6!important;margin:0!important}\n.coopex-liquid #servicos .cards{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:clamp(14px,1.65vw,25px)!important;align-items:stretch!important}\n.coopex-liquid #servicos .card{position:relative!important;isolation:isolate;overflow:hidden!important;padding:clamp(23px,3vw,46px)!important;min-height:clamp(315px,42vh,440px)!important;border-radius:28px!important;transition:transform .2s,box-shadow .2s}\n.coopex-liquid #servicos .card:before{content:\"\";position:absolute;left:0;right:0;top:0;height:3px!important;background:linear-gradient(90deg,transparent,#74c9ff 35%,#7ee6bb 70%,transparent)!important}\n.coopex-liquid #servicos .card:after{content:\"\";position:absolute;z-index:-1;right:-60px;top:-95px;width:235px;height:235px;pointer-events:none;border-radius:50%;background:radial-gradient(circle,rgba(71,166,235,.13),transparent 72%)}\n.coopex-liquid #servicos .card.destaque{background:linear-gradient(145deg,rgba(68,194,150,.18),rgba(55,127,165,.09) 55%,rgba(16,58,73,.26))!important;border-color:rgba(115,238,190,.32)!important}\n.coopex-liquid #servicos .card-icon{display:flex!important;align-items:center!important;justify-content:center!important;width:64px!important;height:64px!important;font-size:32px!important;border-radius:20px!important;border:1px solid rgba(175,228,255,.35)!important;background:linear-gradient(155deg,rgba(183,230,255,.26),rgba(55,127,183,.16))!important;box-shadow:inset 0 1px 2px rgba(255,255,255,.35),0 8px 20px rgba(0,14,32,.18);margin:0 0 24px!important}\n.coopex-liquid #servicos .card h3{font-size:clamp(22px,1.9vw,31px)!important;line-height:1.16!important;letter-spacing:-.035em!important;margin:0 0 12px!important}\n.coopex-liquid #servicos .service-intro{color:#c7dfee!important;font-size:15px!important;line-height:1.55!important;min-height:0!important;margin:0 0 19px!important}\n.coopex-liquid #servicos .card ul{list-style:none!important;margin:0!important;padding:0!important;display:grid;gap:7px}\n.coopex-liquid #servicos .card li{font-size:15px!important;line-height:1.43!important;color:#e1eff9!important;position:relative;padding:8px 0 8px 22px;border-top:1px solid rgba(187,221,246,.12)}\n.coopex-liquid #servicos .card li:before{content:\"\";width:8px;height:8px;border-radius:50%;background:#69e7b0;box-shadow:0 0 0 3px rgba(105,231,176,.10);position:absolute;left:2px;top:15px}\n.coopex-liquid #parceiros .partner-carousel-area{display:grid!important;grid-template-columns:48px minmax(0,1fr) 48px!important;gap:12px!important;align-items:center!important;width:100%;min-width:0;margin:22px 0 0!important}\n.coopex-liquid #parceiros .partner-carousel{min-width:0!important;width:100%!important;padding:16px!important;overflow-x:auto!important;overflow-y:hidden!important;background:rgba(161,217,255,.06)!important;border:1px solid var(--lg-border)!important;border-radius:26px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 13px 34px rgba(0,7,20,.14)!important;scroll-behavior:auto!important}\n.coopex-liquid #parceiros .partner-track{display:grid!important;grid-auto-flow:column!important;grid-template-rows:repeat(2,minmax(0,1fr))!important;grid-auto-columns:clamp(160px,15vw,246px)!important;gap:13px!important;width:max-content!important;animation:none!important;align-items:stretch!important}\n.coopex-liquid #parceiros .partner-carousel .partner{display:flex!important;flex-direction:column!important;justify-content:center!important;align-items:center!important;width:100%!important;min-width:0!important;max-width:none!important;min-height:clamp(148px,18vh,190px)!important;padding:16px 13px!important;gap:11px!important;background:linear-gradient(150deg,#fff 0%,#edf6ff 100%)!important;border:1px solid #f9fcff!important;border-radius:18px!important;box-shadow:0 6px 16px rgba(0,10,25,.15),inset 0 1px 0 white!important;text-align:center!important;color:#173b5d!important;transform:none!important;transition:filter .18s,box-shadow .18s}\n.coopex-liquid #parceiros .partner-carousel .partner:hover{filter:brightness(1.03);box-shadow:0 0 0 2px #6fd9f5!important}\n.coopex-liquid #parceiros .partner-carousel .partner img{width:auto!important;max-width:100%!important;height:clamp(70px,10vh,112px)!important;max-height:none!important;object-fit:contain!important;filter:none!important}\n.coopex-liquid #parceiros .partner-carousel .partner span{font-size:13px!important;line-height:1.25!important;font-weight:720!important;color:#193d60!important;overflow-wrap:anywhere!important}\n.coopex-liquid #parceiros .partner-arrow{display:grid!important;place-items:center!important;width:48px!important;height:48px!important;min-width:0!important;padding:0!important;border-radius:17px!important;font-size:30px!important;line-height:1!important;font-weight:500!important;color:#effaff!important;background:linear-gradient(145deg,rgba(183,229,255,.24),rgba(53,121,175,.23))!important;border:1px solid rgba(191,229,255,.36)!important;box-shadow:0 8px 20px rgba(0,12,30,.18),inset 0 1px 0 rgba(255,255,255,.32)!important}\n.coopex-liquid #anuncie .bau-ads-grid,.coopex-liquid #anuncie .anuncio-info-grid{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:15px!important}\n.coopex-liquid #anuncie .bau-ad-card{padding:14px!important;overflow:hidden!important}\n.coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{width:100%!important;height:clamp(130px,22vh,255px)!important;max-height:none!important;object-fit:contain!important;border-radius:14px!important;background:linear-gradient(145deg,rgba(218,238,250,.94),rgba(158,195,220,.85))!important}\n.coopex-liquid #anuncie .bau-ad-placeholder{color:#285271!important}\n.coopex-liquid #anuncie .bau-ad-card strong{color:#eef8ff!important;font-size:14px!important;margin-top:10px!important;display:block!important}\n.coopex-liquid #anuncie .anuncio-info-grid{margin-top:15px!important}\n.coopex-liquid #anuncie .anuncio-info-grid article{padding:18px 20px!important}\n.coopex-liquid #anuncie .anuncio-info-grid h3,.coopex-liquid #anuncie .anuncio-cta h3{font-size:18px!important;margin:0 0 9px!important}\n.coopex-liquid #anuncie .anuncio-info-grid p,.coopex-liquid #anuncie .anuncio-cta p{color:#cfe3f1!important;font-size:14px!important;line-height:1.5!important;margin:0!important;overflow-wrap:anywhere}\n.coopex-liquid #anuncie .anuncio-cta{display:grid!important;grid-template-columns:minmax(0,1fr) auto!important;align-items:center!important;gap:4px 22px!important;padding:19px 24px!important;margin-top:15px!important;background:linear-gradient(120deg,rgba(46,178,141,.18),rgba(75,134,183,.12))!important}\n.coopex-liquid #anuncie .anuncio-cta h3,.coopex-liquid #anuncie .anuncio-cta p{grid-column:1}\n.coopex-liquid #anuncie .anuncio-cta a{grid-column:2;grid-row:1/span 2;align-self:center}\n.coopex-liquid #trabalhe .trabalhe-grid{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important;align-items:start!important;gap:20px!important}\n.coopex-liquid #trabalhe .work-info,.coopex-liquid #trabalhe .work-form{padding:clamp(19px,2.1vw,34px)!important;border-radius:26px!important}\n.coopex-liquid #trabalhe .work-info h2{font-size:clamp(28px,2.55vw,41px)!important;line-height:1.1!important}\n.coopex-liquid #trabalhe .work-info>p{font-size:14.5px!important;color:#d3e6f4!important}\n.coopex-liquid #trabalhe .bau-box,.coopex-liquid #trabalhe .docs-box{border:1px solid rgba(185,222,250,.20)!important;background:rgba(8,29,49,.26)!important;border-radius:17px!important;padding:15px!important;margin-top:13px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07)!important}\n.coopex-liquid #trabalhe .bau-box h3{font-size:17px!important;margin:0 0 3px!important}\n.coopex-liquid #trabalhe .bau-subtitle,.coopex-liquid #trabalhe .bau-details p{color:#c4dded!important;font-size:13px!important;line-height:1.45!important}\n.coopex-liquid #trabalhe .bau-img{height:clamp(100px,17vh,190px)!important;width:100%!important;object-fit:contain!important;background:rgba(237,247,255,.90)!important;border-radius:12px!important;margin:10px 0!important}\n.coopex-liquid #trabalhe .bau-placeholder{color:#c0d8e9!important;background:rgba(255,255,255,.07)!important}\n.coopex-liquid #trabalhe .docs-box summary{color:#f0faff!important;gap:12px!important;flex-wrap:wrap!important}\n.coopex-liquid #trabalhe .docs-box summary span{color:#81d5ff!important}\n.coopex-liquid #trabalhe .docs-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:6px!important}\n.coopex-liquid #trabalhe .docs-list li{color:#e0edf7!important;background:rgba(184,223,250,.09)!important;border:1px solid rgba(185,222,250,.13)!important;border-radius:10px!important;font-size:12px!important;padding:8px!important;overflow-wrap:anywhere}\n.coopex-liquid #trabalhe .work-form{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:14px!important}\n.coopex-liquid #trabalhe .work-form h3{grid-column:1/-1;font-size:clamp(23px,2vw,32px)!important;letter-spacing:-.03em!important;margin:0 0 9px!important}\n.coopex-liquid #trabalhe .work-form label{min-width:0!important;display:flex!important;flex-direction:column;gap:7px;color:#e4f1fa!important;font-size:13.5px!important;font-weight:730!important;margin:0!important}\n.coopex-liquid #trabalhe .work-form label:nth-of-type(1),.coopex-liquid #trabalhe .work-form label:nth-of-type(5),.coopex-liquid #trabalhe .work-form .check-line,.coopex-liquid #trabalhe .work-form .full,.coopex-liquid #trabalhe .work-form .form-note{grid-column:1/-1}\n.coopex-liquid #trabalhe .work-form :is(input:not([type=checkbox]),select){display:block!important;width:100%!important;min-width:0!important;max-width:100%!important;min-height:47px!important;margin:0!important;color:#f1f9ff!important;background:#102e49!important;border:1px solid rgba(187,223,250,.28)!important;border-radius:12px!important;padding:11px 12px!important;font:inherit!important;font-weight:500!important;color-scheme:dark;box-shadow:inset 0 2px 7px rgba(0,11,26,.10)!important}\n.coopex-liquid #trabalhe .work-form select option{background:#102e49;color:#f1f9ff}\n.coopex-liquid #trabalhe .work-form input::file-selector-button{background:#d9edff;color:#174772;border:0;border-radius:8px;padding:7px 10px;margin-right:9px;font:inherit;font-weight:720;cursor:pointer}\n.coopex-liquid #trabalhe .work-form .check-line{flex-direction:row!important;align-items:flex-start!important;gap:10px!important;padding:11px 0!important;line-height:1.45!important}\n.coopex-liquid #trabalhe .work-form input[type=checkbox]{accent-color:#43e1a0;flex:0 0 auto;width:18px;height:18px;margin:2px 0 0!important}\n.coopex-liquid #trabalhe .work-form .form-note{color:#b9d0e3!important;font-size:12px!important;line-height:1.45!important}\n.coopex-liquid #contato .contato-grid{display:grid!important;grid-template-columns:minmax(0,1.06fr) minmax(0,1fr)!important;gap:17px!important;align-items:stretch!important}\n.coopex-liquid #contato .contato-grid>div:first-child{grid-column:1;grid-row:1/span 2;min-width:0;padding:clamp(20px,2.2vw,34px)!important;border-radius:26px;background:var(--lg-panel);border:1px solid var(--lg-border);box-shadow:var(--lg-shadow)}\n.coopex-liquid #contato .contact-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:11px!important;margin-top:20px!important;min-width:0}\n.coopex-liquid #contato .contact-list a,.coopex-liquid #contato .contact-list>div{padding:16px!important;min-height:115px!important;border-radius:16px!important;overflow-wrap:anywhere;transition:transform .2s}\n.coopex-liquid #contato .contact-list :is(a,div)>strong{color:#f0faff!important;font-size:15px!important}\n.coopex-liquid #contato .contact-list :is(a,div)>small{color:#ccdfef!important;font-size:13px!important;line-height:1.43!important;overflow-wrap:anywhere!important}\n.coopex-liquid #contato .contact-list :is(a,div)>span{color:#81d8ff!important}\n.coopex-liquid #contato .contato-card{grid-column:2;grid-row:2;padding:20px 24px!important}\n.coopex-liquid #contato .contato-card h3{font-size:21px!important;letter-spacing:-.02em!important;margin:0 0 9px!important}\n.coopex-liquid #contato .contato-card p{margin:0 0 14px!important}\n.coopex-liquid #contato .mapa-card{grid-column:2;grid-row:1;padding:9px!important;min-width:0!important}\n.coopex-liquid #contato .mapa-card iframe{width:100%!important;height:clamp(220px,34vh,380px)!important;border-radius:16px!important;display:block!important}\n.coopex-liquid .glass-dialog,.coopex-liquid .modal-card{background:linear-gradient(145deg,#193c59,#0e2942)!important;color:#f2faff!important;border:1px solid rgba(175,225,255,.32)!important;border-radius:24px!important;box-shadow:0 28px 90px rgba(0,6,20,.50)!important}\n.coopex-liquid .glass-dialog::backdrop{background:rgba(0,9,23,.68)!important;backdrop-filter:blur(6px)}\n.coopex-liquid .glass-dialog-top{border-bottom-color:rgba(180,221,250,.22)!important}\n.coopex-liquid .glass-dialog-top button,.coopex-liquid .mini-btn,.coopex-liquid .mini-link{background:rgba(189,227,252,.13)!important;color:#f0faff!important;border:1px solid rgba(194,230,253,.25)!important}\n.coopex-liquid .glass-dialog-content{color:#dcebf8!important}\n.coopex-liquid .iframe-top{background:transparent!important;color:#f3faff!important;border-color:rgba(195,228,250,.20)!important}\n.coopex-liquid .modal-solicitacao{background:rgba(0,10,25,.74)!important}\n.coopex-liquid .modal-card iframe{background:#fff!important;border-radius:0 0 18px 18px!important}\n.coopex-liquid .floating-delivery{z-index:80!important;min-height:49px!important;border-radius:16px!important;bottom:max(17px,env(safe-area-inset-bottom))!important;right:clamp(15px,2.5vw,36px)!important;font-weight:800!important}\n.coopex-liquid .floating-delivery strong{color:#032d24!important}\n.coopex-liquid .footer-royal{width:100%!important;flex-shrink:0;background:linear-gradient(180deg,rgba(8,28,47,.87),#051522)!important;border-top:1px solid rgba(167,212,244,.16)!important;box-shadow:none!important;padding:11px 0!important;margin-top:auto!important}\n.coopex-liquid .footer-royal-grid{display:grid!important;grid-template-columns:1fr auto 1fr!important;gap:15px!important;align-items:center!important;min-height:48px!important}\n.coopex-liquid .footer-policy,.coopex-liquid .footer-copy{color:#c4daea!important;font-size:11.5px!important;font-weight:650!important;line-height:1.4!important;white-space:normal!important}\n.coopex-liquid .footer-copy{text-align:right!important;padding-right:0!important}\n.coopex-liquid .footer-logos{display:flex!important;align-items:center!important;gap:12px!important}\n.coopex-liquid .footer-logos .footer-logo-coopex,.coopex-liquid .footer-logos .footer-logo-somos{height:auto!important;max-height:44px!important;object-fit:contain!important;background:#f6fbff!important;border-radius:8px!important;padding:5px 8px!important;filter:none!important}\n.coopex-liquid .footer-logos .footer-logo-coopex{width:128px!important}\n.coopex-liquid .footer-logos .footer-logo-somos{width:auto!important;max-width:100px!important;height:38px!important}\n.coopex-liquid .site-flashes{padding:9px 0!important}\n@media(min-width:1151px){\n .coopex-liquid #servicos .secao,.coopex-liquid #parceiros .secao{display:flex!important;align-items:center!important;justify-content:center!important;padding-block:clamp(26px,5vh,56px)!important}\n}\n@media(min-width:1151px) and (max-height:830px){\n .coopex-liquid #inicio .hero-banner{min-height:345px!important}\n .coopex-liquid #inicio .hero-copy{padding:23px clamp(25px,3vw,45px)!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(29px,3.1vw,47px)!important;margin:9px 0 11px!important}\n .coopex-liquid #inicio .hero-copy>p{margin-bottom:13px!important}\n .coopex-liquid #inicio .selo-utilidade-box{margin-top:12px!important}\n .coopex-liquid .reviews-title,.coopex-liquid .review-card{min-height:132px!important;padding:13px 16px!important}\n .coopex-liquid main>.page-section>.secao{padding-block:23px!important}\n .coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{height:clamp(118px,18vh,170px)!important}\n .coopex-liquid #trabalhe .bau-img{height:120px!important}\n}\n@media(max-width:1150px){\n .coopex-liquid .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;min-height:69px!important;gap:12px!important}\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(225px,55vw)!important;max-height:59px!important}\n .coopex-liquid .topo .somos-wrap img{max-width:110px!important;height:38px!important}\n .coopex-liquid .topo .menu-btn{display:grid!important;place-items:center!important;width:47px!important;height:47px!important;padding:0!important;border-radius:14px!important;color:#184f88!important;background:rgba(255,255,255,.84)!important;border:1px solid #c6dff2!important;box-shadow:inset 0 1px 0 #fff,0 3px 8px rgba(16,61,105,.13)!important;font-size:24px!important}\n .coopex-liquid .topo .links{display:none!important;position:absolute!important;top:calc(100% + 9px)!important;left:0!important;right:0!important;z-index:101!important;padding:12px!important;background:linear-gradient(145deg,#f6fbff,#e1f0ff)!important;border:1px solid #fff!important;border-radius:20px!important;box-shadow:0 18px 36px rgba(0,13,34,.36)!important;max-height:calc(100vh - 115px);overflow-y:auto}\n .coopex-liquid.menu-open .topo .links{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:6px!important}\n .coopex-liquid .topo .links :is(button,a){font-size:14px!important;min-height:48px!important;white-space:normal!important;width:100%!important}\n .coopex-liquid #inicio .hero-copy{width:67%!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(32px,4.2vw,49px)!important}\n .coopex-liquid .reviews-grid{grid-template-columns:minmax(0,1fr)!important;gap:10px!important}\n .coopex-liquid .reviews-title{min-height:0!important;padding:14px 18px!important;display:grid!important;grid-template-columns:auto minmax(0,1fr)!important;gap:3px 14px!important;align-items:center}\n .coopex-liquid .reviews-title .google-pill{grid-row:1/span 2;align-self:center}\n .coopex-liquid .reviews-title h2{margin:0!important}\n .coopex-liquid .reviews-title p{margin:0!important}\n .coopex-liquid #servicos .card{padding:23px!important;min-height:0!important}\n .coopex-liquid #servicos .card li{font-size:14px!important}\n .coopex-liquid #sobre .two-col{grid-template-columns:minmax(0,1.3fr) minmax(240px,.8fr)!important}\n}\n@media(max-width:900px){\n .coopex-liquid #sobre .two-col,.coopex-liquid #trabalhe .trabalhe-grid,.coopex-liquid #contato .contato-grid{grid-template-columns:minmax(0,1fr)!important}\n .coopex-liquid #sobre .stats-modern{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px!important}\n .coopex-liquid #sobre .stats-modern .stat-card{padding:17px 14px!important;min-height:0!important;gap:4px}\n .coopex-liquid #sobre .stats-modern .stat-icon{position:static!important;transform:none!important;margin-bottom:7px!important}\n .coopex-liquid #sobre .info-grid-site{gap:10px!important}\n .coopex-liquid #contato .contato-grid>div:first-child,.coopex-liquid #contato .contato-card,.coopex-liquid #contato .mapa-card{grid-column:auto!important;grid-row:auto!important}\n .coopex-liquid #anuncie .anuncio-cta{grid-template-columns:minmax(0,1fr)!important;gap:8px!important}\n .coopex-liquid #anuncie .anuncio-cta a{grid-column:1;grid-row:auto;justify-self:start;margin-top:7px}\n}\n@media(max-width:680px){\n .coopex-liquid{font-size:14px;background-attachment:scroll!important}\n .coopex-liquid .container,.coopex-liquid #sobre .info-grid-site{width:calc(100% - 24px)!important}\n .coopex-liquid .topo{padding:6px 0 5px!important}\n .coopex-liquid .topo .container.nav{width:calc(100% - 16px)!important;min-height:62px!important;border-radius:19px!important;padding:7px 11px!important;gap:9px!important}\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(185px,47vw)!important;max-height:49px!important}\n .coopex-liquid .topo .somos-wrap img{height:29px!important;max-width:76px!important}\n .coopex-liquid .topo .menu-btn{width:41px!important;height:41px!important;font-size:21px!important;border-radius:12px!important}\n .coopex-liquid .topo .links{top:calc(100% + 6px)!important;border-radius:17px!important}\n .coopex-liquid #inicio .hero{padding:7px 0 6px!important}\n .coopex-liquid #inicio .hero-banner{flex-direction:column!important;min-height:0!important;height:auto!important;border-radius:24px!important}\n .coopex-liquid #inicio .hero-copy{width:100%!important;min-height:0!important;height:auto!important;order:0!important;padding:24px 19px 22px!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(30px,8.2vw,44px)!important;letter-spacing:-.04em!important;max-width:none!important;margin:12px 0!important;text-wrap:pretty}\n .coopex-liquid #inicio .hero-copy>p{font-size:15px!important;line-height:1.53!important;margin-bottom:17px!important}\n .coopex-liquid #inicio .hero-shade{background:linear-gradient(150deg,rgba(10,39,65,.20),transparent 62%)!important}\n .coopex-liquid #inicio .hero-bg{position:relative!important;inset:auto!important;order:1!important;width:100%!important;height:clamp(160px,49vw,290px)!important;z-index:2!important;object-fit:cover!important;border-top:1px solid rgba(216,237,255,.20)!important}\n .coopex-liquid #inicio .hero-placeholder-bg{padding:20px!important}\n .coopex-liquid #inicio .hero-placeholder-bg strong{font-size:17px!important}\n .coopex-liquid #inicio .hero-placeholder-bg span{font-size:13px!important}\n .coopex-liquid .actions{flex-direction:column!important;gap:9px!important}\n .coopex-liquid .actions .btn{width:100%!important;min-height:48px!important}\n .coopex-liquid #inicio .selo-utilidade-box{width:100%!important;margin-top:13px!important;padding:10px 12px!important}\n .coopex-liquid #inicio .selo-utilidade-box img{width:48px!important;height:48px!important}\n .coopex-liquid .home-reviews{padding:8px 0 18px!important}\n .coopex-liquid .reviews-title{display:block!important;padding:16px!important}\n .coopex-liquid .reviews-title h2{margin:9px 0 5px!important}\n .coopex-liquid .reviews-cards{grid-template-columns:minmax(0,1fr)!important;gap:9px!important}\n .coopex-liquid .review-card{min-height:0!important;padding:15px 16px!important}\n .coopex-liquid main>.page-section>.secao{padding:21px 0!important}\n .coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) h2{font-size:clamp(29px,7.8vw,37px)!important;text-wrap:pretty}\n .coopex-liquid .center{margin-bottom:20px!important}\n .coopex-liquid .center p{font-size:14px!important}\n .coopex-liquid #sobre .two-col{gap:13px!important}\n .coopex-liquid #sobre .two-col>div:first-child{padding:20px!important}\n .coopex-liquid #sobre .stats-modern,.coopex-liquid #sobre .info-grid-site,.coopex-liquid #servicos .cards,.coopex-liquid #anuncie .bau-ads-grid,.coopex-liquid #anuncie .anuncio-info-grid{grid-template-columns:minmax(0,1fr)!important;gap:11px!important}\n .coopex-liquid #sobre .stats-modern .stat-card{padding:15px 15px 15px 69px!important;min-height:82px!important;position:relative!important}\n .coopex-liquid #sobre .stats-modern .stat-icon{position:absolute!important;left:13px!important;top:50%!important;transform:translateY(-50%)!important}\n .coopex-liquid #sobre .info-grid-site{margin-top:13px!important}\n .coopex-liquid #servicos .card{padding:23px!important;border-radius:23px!important}\n .coopex-liquid #servicos .card-icon{width:54px!important;height:54px!important;font-size:27px!important;margin-bottom:17px!important}\n .coopex-liquid #servicos .card h3{font-size:25px!important}\n .coopex-liquid #parceiros .partner-carousel-area{grid-template-columns:34px minmax(0,1fr) 34px!important;gap:6px!important}\n .coopex-liquid #parceiros .partner-carousel{border-radius:19px!important;padding:9px!important}\n .coopex-liquid #parceiros .partner-track{grid-auto-columns:clamp(138px,43vw,176px)!important;gap:8px!important}\n .coopex-liquid #parceiros .partner-carousel .partner{min-height:134px!important;padding:12px 9px!important;border-radius:13px!important;gap:7px!important}\n .coopex-liquid #parceiros .partner-carousel .partner img{height:70px!important}\n .coopex-liquid #parceiros .partner-carousel .partner span{font-size:12px!important}\n .coopex-liquid #parceiros .partner-arrow{width:34px!important;height:42px!important;border-radius:12px!important;font-size:24px!important}\n .coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{height:200px!important}\n .coopex-liquid #anuncie .anuncio-cta{padding:19px!important}\n .coopex-liquid #anuncie .anuncio-cta a{width:100%!important;justify-self:stretch}\n .coopex-liquid #trabalhe .work-form{grid-template-columns:minmax(0,1fr)!important;gap:13px!important}\n .coopex-liquid #trabalhe .docs-list{grid-template-columns:minmax(0,1fr)!important}\n .coopex-liquid #trabalhe .work-info,.coopex-liquid #trabalhe .work-form{padding:19px!important}\n .coopex-liquid #contato .contact-list{grid-template-columns:minmax(0,1fr)!important;gap:9px!important}\n .coopex-liquid #contato .contact-list a,.coopex-liquid #contato .contact-list>div{min-height:0!important}\n .coopex-liquid #contato .contato-grid>div:first-child{padding:19px!important}\n .coopex-liquid #contato .mapa-card iframe{height:245px!important}\n .coopex-liquid .footer-royal{padding:15px 0 calc(65px + env(safe-area-inset-bottom))!important}\n .coopex-liquid .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:10px!important}\n .coopex-liquid .footer-logos{grid-row:1!important}\n .coopex-liquid .footer-policy,.coopex-liquid .footer-copy{text-align:center!important;justify-self:center!important;font-size:11px!important}\n .coopex-liquid .floating-delivery{width:auto!important;min-width:48px!important;min-height:48px!important;right:12px!important;bottom:max(12px,env(safe-area-inset-bottom))!important;padding:10px 13px!important}\n .coopex-liquid .floating-delivery strong{display:inline!important;font-size:12px!important}\n}\n@media(max-width:350px){\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(155px,43vw)!important}\n .coopex-liquid .topo .somos-wrap img{max-width:62px!important;height:25px!important}\n .coopex-liquid .topo .container.nav{gap:6px!important}\n .coopex-liquid #inicio .hero-copy{padding:20px 16px!important}\n}\n@media(prefers-reduced-motion:reduce){.coopex-liquid *,.coopex-liquid *:before,.coopex-liquid *:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}\n\n</style>\n\n<script>\n(function(){\n  function refreshNavigation(){\n    const menu=document.querySelector('.menu-btn');\n    if(menu)menu.setAttribute('aria-expanded',String(document.body.classList.contains('menu-open')));\n    document.querySelectorAll('#mainNavigation .tab-link').forEach(function(btn){\n      if(btn.classList.contains('active'))btn.setAttribute('aria-current','page');\n      else btn.removeAttribute('aria-current');\n    });\n  }\n  document.addEventListener('DOMContentLoaded',function(){\n    refreshNavigation();\n    const nav=document.querySelector('#mainNavigation');\n    if(nav)new MutationObserver(refreshNavigation).observe(nav,{attributes:true,subtree:true,attributeFilter:['class']});\n    new MutationObserver(refreshNavigation).observe(document.body,{attributes:true,attributeFilter:['class']});\n  });\n})();\n</script>\n\n<style id=\"crystal-light-2026\">\n/* Crystal Light: white / royal blue, reflective optical surfaces */\nbody.coopex-liquid.crystal-light{--lg-white:#123a69;--lg-muted:#466480;--lg-border:rgba(255,255,255,.94);--lg-panel:linear-gradient(145deg,rgba(255,255,255,.89),rgba(224,240,255,.43) 50%,rgba(255,255,255,.72));--lg-shadow:0 14px 32px rgba(32,91,159,.12),0 2px 5px rgba(35,96,160,.09),inset 0 2px 2px #fff,inset 0 -2px 5px rgba(95,155,218,.20);--azul-escuro:#143d72;--texto:#143d72;--muted:#486781;--borda:#cddff3;color:#143d72!important;background:radial-gradient(ellipse at 88% 9%,#b2daff 0%,transparent 42%),radial-gradient(ellipse at 8% 56%,#c8e6ff 0%,transparent 48%),radial-gradient(ellipse at 92% 85%,#d6f3eb 0%,transparent 38%),linear-gradient(140deg,#f9fcff,#e5f1ff 58%,#f8fbff)!important;background-attachment:fixed!important}\n.crystal-light .topo{background:transparent!important;padding:10px 0 5px!important}\n.crystal-light .topo .container.nav{background:linear-gradient(170deg,rgba(255,255,255,.93),rgba(231,245,255,.58) 55%,rgba(255,255,255,.85))!important;border:1.5px solid #fff!important;border-radius:24px!important;box-shadow:0 10px 25px #4477ac25,inset 0 2px 2px #fff,inset 0 -3px 6px #9cc8eb50!important;backdrop-filter:blur(24px) saturate(155%)!important;-webkit-backdrop-filter:blur(24px) saturate(155%)!important;grid-template-columns:minmax(185px,clamp(185px,18vw,260px)) auto minmax(0,1fr)!important;gap:18px!important}\n.crystal-light .topo .brand .coopex-brand-official{width:100%!important;max-width:260px!important;max-height:75px!important;mix-blend-mode:multiply!important}\n.crystal-light .topo .somos-wrap{background:linear-gradient(150deg,#3385db,#0750a9 68%,#124579)!important;border:1px solid #8bc5f5!important;border-radius:15px!important;padding:4px 10px!important;box-shadow:inset 0 2px 2px #ffffff66,0 4px 12px #185ea63b!important}\n.crystal-light .topo .somos-wrap img{height:44px!important;width:78px!important;max-width:none!important}\n.crystal-light .topo .links{justify-content:center!important;gap:clamp(2px,.35vw,8px)!important}\n.crystal-light .topo .links :is(button,a){color:#164b83!important;font-size:clamp(12px,.93vw,15px)!important;padding:12px clamp(6px,.66vw,13px)!important;border-radius:16px!important}\n.crystal-light .topo .links :is(button,a).active,.crystal-light .btn.primary,.crystal-light .floating-delivery{color:#fff!important;background:linear-gradient(160deg,#80ceff 0%,#3999ef 26%,#0865cc 60%,#064ba6 100%)!important;border:1.5px solid #8dd0ff!important;box-shadow:inset 0 2px 2px #ffffffb5,inset 0 -3px 5px #003d9b50,0 7px 17px #145fbd38!important}\n.crystal-light .floating-delivery strong{color:#fff!important}\n.crystal-light .btn.secondary,.crystal-light .about-open,.crystal-light .see-partners,.crystal-light .partner-arrow{color:#1358a1!important;background:linear-gradient(160deg,#fff9,#e0f1ff73 55%,#fff9)!important;border:1.5px solid #fff!important;box-shadow:inset 0 2px 2px #fff,inset 0 -3px 5px #83b8e44a,0 5px 14px #2f77ba23!important;backdrop-filter:blur(16px) saturate(150%)!important}\n.crystal-light .tag,.crystal-light .tag.verde{color:#155da5!important;background:linear-gradient(150deg,#ffffffd9,#d9efff88)!important;border:1px solid #fff!important;box-shadow:inset 0 1px 1px #fff,0 3px 8px #2466a216!important}\n.crystal-light #inicio .hero-banner{min-height:clamp(340px,46vh,560px)!important;background:linear-gradient(125deg,#f8fcff,#d4eaff)!important;border:2px solid #fff!important;box-shadow:0 16px 42px #2d72b42b,inset 0 2px 2px #fff!important}\n.crystal-light #inicio .hero-bg{width:65%!important;object-position:center!important}\n.crystal-light #inicio .hero-shade{background:linear-gradient(90deg,#f8fcff 0%,#edf7ff 30%,#eff8ffd9 39%,#e4f3ff66 52%,transparent 69%)!important}\n.crystal-light #inicio .hero-copy{width:min(56%,720px)!important;padding:clamp(25px,3vw,48px)!important}\n.crystal-light #inicio .hero-copy h1{color:#103b74!important;font-weight:760!important;font-size:clamp(31px,3.25vw,57px)!important;text-shadow:0 1px 1px #fff!important}\n.crystal-light #inicio .hero-copy>p{color:#365977!important;font-size:clamp(15px,1.13vw,18px)!important}\n.crystal-light #inicio .hero-placeholder-bg{background:linear-gradient(140deg,#dff0ff,#b4d8ff)!important;color:#174678!important}\n.crystal-light #inicio .hero-placeholder-bg span{color:#476c91!important}\n.crystal-light #inicio .selo-utilidade-box{background:linear-gradient(145deg,#fffce9,#ffffffe6 30%,#d8ecff80)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(12px)!important}\n.crystal-light #inicio .selo-utilidade-box strong{color:#164576!important}\n.crystal-light #inicio .selo-utilidade-box p{color:#436582!important}\n.crystal-light :is(.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card){background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(16px) saturate(145%)!important;-webkit-backdrop-filter:blur(16px) saturate(145%)!important;color:#143d72!important}\n.crystal-light .reviews-grid{gap:12px!important;grid-template-columns:minmax(190px,.8fr) minmax(0,3fr)!important}\n.crystal-light .reviews-title,.crystal-light .review-card{min-height:122px!important;padding:14px 17px!important}\n.crystal-light .reviews-title h2,.crystal-light .review-top strong{color:#163d70!important}\n.crystal-light .reviews-title p,.crystal-light .review-card p,.crystal-light .review-top small,.crystal-light .review-date{color:#496680!important}\n.crystal-light .google-pill{background:#ffffffb3!important;color:#245788!important;border:1px solid #fff!important}\n.crystal-light .google-source{display:block;color:#075bb7;font-weight:750;margin-top:7px;font-size:12px;text-decoration:underline;text-underline-offset:3px}\n.crystal-light .stars{color:#ba790b!important}\n.crystal-light main .secao :is(h2,h3),.crystal-light #sobre .stat-card strong,.crystal-light #trabalhe .docs-box summary,.crystal-light #contato .contact-list :is(a,div)>strong{color:#153d71!important}\n.crystal-light main .secao :is(p,small),.crystal-light #sobre .texto-sobre-admin,.crystal-light #sobre .info-grid-site p,.crystal-light #servicos .service-intro,.crystal-light #servicos .card li,.crystal-light #anuncie .anuncio-info-grid p,.crystal-light #anuncie .anuncio-cta p,.crystal-light #trabalhe .bau-subtitle,.crystal-light #trabalhe .docs-list li,.crystal-light #trabalhe .work-form label,.crystal-light #contato .contact-list :is(a,div)>small{color:#3b5b79!important}\n.crystal-light #sobre .two-col>div:first-child,.crystal-light #contato .contato-grid>div:first-child{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(16px)!important}\n.crystal-light #sobre .stat-icon,.crystal-light #servicos .card-icon{background:linear-gradient(145deg,#fff,#cbe7ff 65%,#e8f8ff)!important;border:1px solid #fff!important;box-shadow:var(--lg-shadow)!important}\n.crystal-light #servicos .card.destaque,.crystal-light #anuncie .anuncio-cta{background:linear-gradient(140deg,#ffffffd9,#d4f1e8a0,#e6f4ffb3)!important;border-color:#fff!important}\n.crystal-light #servicos .card li{border-top-color:#91b7d54a!important}\n.crystal-light #servicos .card li:before{background:#158bc7!important}\n.crystal-light #parceiros .partner-carousel{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important}\n.crystal-light #parceiros .partner-carousel .partner{background:linear-gradient(145deg,#fff,#f2f8ffb3)!important;border:1.5px solid #fff!important;box-shadow:0 5px 14px #3e77ab20,inset 0 2px 2px #fff!important}\n.crystal-light #anuncie .bau-ad-card strong{color:#174778!important}\n.crystal-light #anuncie .bau-ad-card img,.crystal-light #anuncie .bau-ad-placeholder{background:#f5faffb0!important}\n.crystal-light #trabalhe .bau-box,.crystal-light #trabalhe .docs-box,.crystal-light #trabalhe .docs-list li{background:#ffffff80!important;border:1px solid #fff!important}\n.crystal-light #trabalhe .docs-box summary span{color:#1864ae!important}\n.crystal-light #trabalhe .work-form :is(input:not([type=checkbox]),select){color:#153d71!important;background:#f9fcffdb!important;border:1px solid #bfd6ef!important;color-scheme:light!important;box-shadow:inset 0 2px 5px #4b80b210!important}\n.crystal-light #trabalhe .work-form select option{background:#fff;color:#153d71}\n.crystal-light #contato .contact-list :is(a,div)>span{color:#247bc8!important}\n.crystal-light .glass-dialog,.crystal-light .modal-card{background:linear-gradient(145deg,#fff,#e4f1ff)!important;color:#173e72!important;border:1px solid #fff!important}\n.crystal-light .glass-dialog-content,.crystal-light .iframe-top{color:#173e72!important}\n.crystal-light .glass-dialog-top button,.crystal-light .mini-btn,.crystal-light .mini-link{color:#16589e!important;background:#fff!important;border:1px solid #b9d6ef!important}\n.crystal-light .home-partners{margin-block:1px 15px!important;padding:17px 22px 15px;border-radius:25px;border:1.5px solid #fff;background:var(--lg-panel);box-shadow:var(--lg-shadow);backdrop-filter:blur(18px);min-width:0}\n.crystal-light .partners-heading{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}\n.crystal-light .eyebrow{color:#2b75bb;font-weight:750;font-size:10px;letter-spacing:.12em}\n.crystal-light .partners-heading h2{color:#123f78;font-size:clamp(19px,1.55vw,28px);line-height:1.15;letter-spacing:-.025em;margin:4px 0 0}\n.crystal-light .see-partners{cursor:pointer;border-radius:13px;padding:9px 13px;font-weight:750;white-space:nowrap;font-size:12px}\n.crystal-light .home-partner-track{display:flex;gap:11px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin;scrollbar-color:#9fc8eb transparent;padding:2px 3px 8px}\n.crystal-light .home-partner{flex:0 0 clamp(115px,10vw,160px);height:100px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;min-width:0;padding:8px;border:1px solid #fff;border-radius:15px;background:linear-gradient(155deg,#fff,#e8f4ff9c);box-shadow:inset 0 2px 2px #fff,0 3px 9px #3c7ab521;scroll-snap-align:start;text-align:center}\n.crystal-light .home-partner img{width:100%;height:60px;object-fit:contain}\n.crystal-light .home-partner span{font-size:11px;font-weight:650;line-height:1.2;color:#224f7d}\n.crystal-light .footer-royal{background:linear-gradient(150deg,#ffffffaf,#d8eaff95)!important;border-top:1px solid #fff!important;box-shadow:0 -5px 24px #2b72b010!important;padding:9px 0!important}\n.crystal-light .footer-royal-grid{min-height:46px!important;gap:12px!important}\n.crystal-light .footer-policy,.crystal-light .footer-copy{color:#3c638b!important;font-size:11px!important}\n.crystal-light .footer-logos .footer-logo-coopex{width:140px!important;max-height:43px!important;background:transparent!important;mix-blend-mode:multiply}\n.crystal-light .footer-logos .footer-logo-somos{background:linear-gradient(145deg,#398bdc,#0751a6)!important;height:42px!important;width:78px!important;max-width:78px!important;border-radius:11px!important;padding:3px 7px!important}\n@media(min-width:1151px) and (max-height:900px){.crystal-light #inicio .hero-banner{min-height:315px!important}.crystal-light #inicio .hero-copy{padding:22px 35px!important}.crystal-light #inicio .hero-copy h1{font-size:clamp(30px,2.9vw,47px)!important}.crystal-light .home-partner{height:81px}.crystal-light .home-partner img{height:49px}.crystal-light .home-partners{padding:12px 17px 10px}.crystal-light .home-reviews{padding-bottom:12px!important}}\n@media(max-width:1150px){.crystal-light .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;gap:10px!important}.crystal-light .topo .links{background:linear-gradient(145deg,#fff,#dceeff)!important}.crystal-light .reviews-grid{grid-template-columns:1fr!important}.crystal-light #inicio .hero-copy{width:64%!important}}\n@media(max-width:680px){body.coopex-liquid.crystal-light{background-attachment:scroll!important}.crystal-light .topo .container.nav{padding:6px 9px!important;gap:7px!important}.crystal-light .topo .brand .coopex-brand-official{width:min(100%,190px)!important;max-height:55px!important}.crystal-light .topo .somos-wrap{padding:3px 5px!important;border-radius:10px!important}.crystal-light .topo .somos-wrap img{height:32px!important;width:57px!important}.crystal-light #inicio .hero-copy{width:100%!important;padding:23px 19px!important}.crystal-light #inicio .hero-copy h1{font-size:clamp(29px,8vw,42px)!important}.crystal-light #inicio .hero-bg{width:100%!important;height:clamp(185px,55vw,300px)!important}.crystal-light #inicio .hero-shade{background:linear-gradient(145deg,#ffffff5c,transparent)!important}.crystal-light .partners-heading{align-items:flex-start;flex-direction:column;gap:9px}.crystal-light .home-partners{padding:15px!important;border-radius:21px}.crystal-light .home-partner{height:96px;flex-basis:124px}.crystal-light .footer-royal{padding:14px 0 70px!important}.crystal-light .reviews-cards{grid-template-columns:1fr!important}.crystal-light .review-card{min-height:0!important}}\n</style>\n<style id=\"prism-glass\">\nbody.prism{background:radial-gradient(ellipse at 15% 25%,#b3d7ff 0,transparent 44%),radial-gradient(ellipse at 90% 45%,#b3e0ff 0,transparent 45%),linear-gradient(130deg,#fff,#e3f0ff 55%,#f6fbff)!important;--lg-panel:linear-gradient(150deg,#ffffffc9 0%,#d8eaff65 42%,#ffffff91 65%,#b4d7ff62 100%);--lg-shadow:0 9px 25px #164e9f25,0 2px 4px #2363b425,inset 0 2px 2px #fff,inset 0 -4px 8px #6caae65c;--lg-border:#fff}\nbody.prism:before{display:block!important;z-index:-1;background:radial-gradient(ellipse at 80% 15%,#ffffffc0,transparent 28%),linear-gradient(125deg,transparent 32%,#ffffff65 40%,transparent 52%);pointer-events:none}\nbody.prism .topo .container.nav,body.prism .home-partners,body.prism .reviews-title,body.prism .review-card,body.prism #sobre .two-col>div:first-child,body.prism #sobre .info-grid-site article,body.prism #servicos .card,body.prism #trabalhe .work-info,body.prism #trabalhe .work-form,body.prism #anuncie .bau-ad-card,body.prism #anuncie .anuncio-info-grid article,body.prism #contato .contato-grid>div:first-child,body.prism .contato-card,body.prism .mapa-card{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(18px) saturate(150%)!important;-webkit-backdrop-filter:blur(18px) saturate(150%)!important}\nbody.prism .topo .somos-wrap{background:linear-gradient(155deg,#fff8,#badcff80)!important;border:1px solid white!important;box-shadow:var(--lg-shadow)!important}\nbody.prism .topo .somos-wrap img{filter:drop-shadow(0 2px 3px #164e9f26)!important}\nbody.prism .btn.primary,body.prism .links :is(button,a).active{background:linear-gradient(165deg,#b7e4ff 0%,#58a8fa 17%,#176bdd 48%,#0644b7 80%,#3278e3)!important;box-shadow:0 7px 15px #164db43b,inset 0 2px 2px #fff9,inset 0 -3px 6px #003e9d70!important}\nbody.prism #servicos .card-icon{width:72px!important;height:72px!important;color:#fff!important;background:linear-gradient(155deg,#b9e6ff,#4393ef 42%,#1159c4)!important;border:1px solid #fff!important;box-shadow:0 10px 22px #246dc84a,inset 0 2px 3px #fff9,inset 0 -4px 7px #0645a155!important}\nbody.prism .card-icon svg{width:41px;height:41px}\nbody.prism .home-partner-track{scrollbar-width:none!important}\nbody.prism .home-partner-track::-webkit-scrollbar{display:none}\nbody.prism .home-partner{background:linear-gradient(145deg,#ffffffec,#e1efffb0)!important;border:1px solid white!important;box-shadow:0 3px 9px #396ab51f,inset 0 2px 2px #fff!important}\nbody.prism .all-partners-dialog{width:min(1000px,94vw);max-width:1000px}\nbody.prism .all-partners-dialog .home-partner-track{display:grid;grid-template-columns:repeat(auto-fit,minmax(115px,1fr));overflow:visible;gap:10px;padding:15px 0}\nbody.prism .all-partners-dialog .home-partner{height:96px}\nbody.prism .all-partners-dialog .home-partner img{height:60px}\nbody.prism .footer-logos .footer-logo-somos{background:transparent!important}\nbody.prism #sobre .texto-sobre-admin{display:-webkit-box!important;-webkit-box-orient:vertical!important;-webkit-line-clamp:5!important;overflow:hidden!important}\nbody.prism #sobre .about-open{display:inline-block!important}\n@media(min-width:1050px) and (min-height:650px){\nbody.prism{height:100dvh;min-height:0!important;overflow:hidden}\nbody.prism .topo{flex:0 0 auto;padding:5px 0!important}\nbody.prism .topo .container.nav{min-height:58px!important;padding:4px 16px!important;border-radius:19px!important}\nbody.prism .topo .brand .coopex-brand-official{max-height:52px!important}\nbody.prism .topo .somos-wrap img{height:32px!important}\nbody.prism main{flex:1 1 auto!important;min-height:0!important;overflow:hidden!important}\nbody.prism main>.page-section.active{flex:1 1 0!important;min-height:0!important;overflow:hidden!important}\nbody.prism main>#inicio.active{display:grid!important;grid-template-rows:minmax(0,1fr) auto auto;gap:8px}\nbody.prism #inicio .hero{padding:0!important;min-height:0!important;display:flex}\nbody.prism #inicio .hero-container{height:100%;min-height:0}\nbody.prism #inicio .hero-banner{height:100%!important;min-height:0!important;border-radius:25px!important}\nbody.prism #inicio .hero-copy{padding:12px clamp(20px,2.5vw,40px)!important;justify-content:center!important}\nbody.prism #inicio .hero-copy h1{font-size:clamp(24px,min(3.1vw,5.5vh),48px)!important;margin:6px 0!important;line-height:1.06!important}\nbody.prism #inicio .hero-copy>p{font-size:clamp(12px,1.8vh,16px)!important;line-height:1.35!important;margin:0 0 8px!important}\nbody.prism #inicio .selo-utilidade-box{margin-top:8px!important;padding:5px 10px!important}\nbody.prism #inicio .selo-utilidade-box img{width:36px!important;height:36px!important}\nbody.prism #inicio .selo-utilidade-box p{font-size:10.5px!important}\nbody.prism .tag{padding:4px 9px!important;font-size:11px!important}\nbody.prism .btn{min-height:35px!important;padding:8px 14px!important;font-size:12px!important}\nbody.prism .home-reviews{padding:0!important;min-height:0}\nbody.prism .reviews-title,body.prism .review-card{min-height:0!important;height:clamp(90px,16vh,135px)!important;padding:8px 12px!important;border-radius:17px!important;overflow:hidden}\nbody.prism .reviews-title h2{font-size:18px!important;margin:3px 0!important}\nbody.prism .reviews-title p,body.prism .review-card p{font-size:12px!important;line-height:1.3!important}\nbody.prism .review-card p{display:-webkit-box!important;-webkit-box-orient:vertical;-webkit-line-clamp:3!important;overflow:hidden!important}\nbody.prism .avatar-google,body.prism .avatar-google-img{width:27px!important;height:27px!important}\nbody.prism .stars{margin:2px 0!important;font-size:13px!important}\nbody.prism .home-partners{margin-block:0!important;padding:8px 13px!important;border-radius:19px!important}\nbody.prism .partners-heading{margin-bottom:6px!important}\nbody.prism .partners-heading h2{font-size:18px!important;margin:0!important}\nbody.prism .eyebrow{font-size:9px!important}\nbody.prism .home-partner-track{padding:2px 2px 3px!important}\nbody.prism .home-partner{height:clamp(56px,9.5vh,86px)!important;flex-basis:clamp(100px,10vw,155px)!important;padding:4px!important}\nbody.prism .home-partner img{height:clamp(29px,5.8vh,55px)!important}\nbody.prism .home-partner span{font-size:10px!important}\nbody.prism .footer-royal{padding:3px 0!important}\nbody.prism .footer-royal-grid{min-height:30px!important}\nbody.prism .footer-logos .footer-logo-coopex,body.prism .footer-logos .footer-logo-somos{max-height:29px!important}\nbody.prism .floating-delivery{bottom:7px!important;min-height:34px!important;padding:6px 10px!important}\nbody.prism main>.page-section:not(#inicio)>.secao{padding:12px 0!important;overflow:auto!important;min-height:0!important}\nbody.prism #sobre .two-col>div:first-child{padding:18px!important}\nbody.prism #sobre .stats-modern .stat-card{min-height:65px!important;padding-block:8px!important}\nbody.prism #sobre .info-grid-site{margin-top:12px!important}\nbody.prism #sobre .info-grid-site article{padding:12px!important}\nbody.prism #servicos .card{min-height:0!important;padding:24px!important}\nbody.prism #servicos .card-icon{margin-bottom:12px!important}\nbody.prism #anuncie .bau-ad-card img{height:clamp(80px,18vh,180px)!important}\nbody.prism #trabalhe .bau-img{height:clamp(70px,15vh,125px)!important}\nbody.prism #contato .mapa-card iframe{height:clamp(140px,30vh,300px)!important}\n}\n@media(max-width:1049px),(max-height:649px){body.prism{overflow-x:hidden!important}body.prism #sobre .texto-sobre-admin{-webkit-line-clamp:6!important}}\n</style><style>.links a.tab-link{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;cursor:pointer;white-space:nowrap}.brand.tab-link{text-decoration:none}</style><style id=\"luminous-reference\">\nbody.prism.luminous{--glass:linear-gradient(155deg,#ffffffeb 0%,#d6e8ff9c 23%,#a7ceff7a 50%,#eef7ffd9 76%,#b3d6ffb0 100%);--edge:0 8px 17px #1649a542,0 2px 5px #1751a42e,inset 0 2px 2px #fff,inset 0 -2px 4px #8cecffc7,inset 2px 0 3px #ffffffa8;--royal:linear-gradient(175deg,#87d8ff 0%,#2684ff 16%,#084be2 35%,#0017b3 68%,#0a30d0 87%,#48caff 100%);background:radial-gradient(ellipse at 8% 24%,#f1f6ff 0,transparent 46%),radial-gradient(ellipse at 94% 7%,#0869e8 0,transparent 35%),radial-gradient(ellipse at 75% 95%,#83c6ff 0,transparent 55%),linear-gradient(128deg,#155bc6 0%,#d7e5ff 13%,#a6c7f5 55%,#65b4fd 100%)!important;color:#071652!important}\nbody.prism.luminous:before{position:fixed!important;inset:0!important;content:\"\";background:linear-gradient(132deg,transparent 3%,#e9fbffbd 3.3%,transparent 6%),linear-gradient(135deg,transparent 78%,#31c6ff80 85%,#dcffffdc 85.2%,#067de377 85.6%,transparent 92%)!important;z-index:-1!important;pointer-events:none}\nbody.luminous .container{width:96%!important;max-width:1900px!important}\nbody.prism.luminous .topo{padding:4px 0 7px!important}\nbody.prism.luminous .topo .container.nav{display:grid!important;grid-template-columns:minmax(160px,18%) minmax(90px,9%) minmax(0,1fr)!important;gap:clamp(8px,2vw,35px)!important;padding:5px 16px!important;min-height:65px!important;background:var(--glass)!important;border:1.5px solid #f9ffff!important;border-radius:34px!important;box-shadow:var(--edge)!important}\nbody.prism.luminous .topo .brand .coopex-brand-official{width:clamp(150px,14vw,245px)!important;max-height:65px!important;object-fit:contain!important;mix-blend-mode:multiply!important}\nbody.prism.luminous .topo .somos-wrap{position:static!important;transform:none!important;justify-self:center;width:clamp(90px,8vw,140px)!important;height:clamp(43px,5.7vh,64px)!important;padding:3px 10px!important;border:1.5px solid #a5eaff!important;border-radius:21px!important;background:var(--royal)!important;box-shadow:0 6px 14px #01329d65,inset 0 2px 3px #f4ffffbf,inset 0 -3px 4px #61ddff!important}\nbody.prism.luminous .topo .somos-wrap img{height:100%!important;width:100%!important;max-width:none!important;object-fit:contain!important;transform:scale(1.18);filter:none!important}\nbody.prism.luminous .topo .links{padding:0!important;gap:5px!important;display:flex!important;justify-content:space-between!important;align-items:center!important;width:100%!important;margin:0!important}\nbody.prism.luminous .topo .links .tab-link{display:flex!important;flex:1 1 auto;align-items:center;justify-content:center;gap:8px!important;min-height:clamp(38px,5.5vh,55px)!important;border-radius:999px!important;background:linear-gradient(170deg,#ffffffc4,#c2deff7d 45%,#a2caff92 72%,#e8f8ffce)!important;border:1px solid #e9fcff!important;box-shadow:inset 0 2px 2px #fff9,inset 0 -2px 4px #6bbaff78,0 3px 8px #2e5eaa2e!important;color:#07165a!important;font-size:clamp(11px,.9vw,16px)!important;font-weight:750!important;padding:8px 12px!important;white-space:nowrap}\nbody.prism.luminous .topo .links .tab-link svg{width:clamp(18px,1.7vw,27px);height:clamp(18px,1.7vw,27px);flex:none}\nbody.prism.luminous .topo .links .tab-link.active,body.prism.luminous .btn.primary,body.prism.luminous .floating-delivery,body.prism.luminous .loop-arrow{background:var(--royal)!important;color:white!important;border:1.5px solid #a4eaff!important;box-shadow:0 5px 13px #002eae66,inset 0 2px 3px #fff9,inset 0 -3px 4px #44d9ff!important}\nbody.prism.luminous #inicio .hero-banner{border-radius:30px!important;border:1.5px solid #e9ffff!important;background:linear-gradient(120deg,#eaf4ff,#b5d2ff)!important;box-shadow:var(--edge)!important;isolation:isolate}\nbody.prism.luminous #inicio .hero-bg{width:67%!important;clip-path:polygon(13% 0,100% 0,100% 100%,0 100%);object-fit:cover!important;object-position:center!important}\nbody.prism.luminous #inicio .hero-shade{background:linear-gradient(110deg,#eaf3ffeb 0%,#dbeaffcf 24%,#b3d3ff90 35%,transparent 45%)!important}\nbody.luminous .hero-prism-ribbon{position:absolute;top:-12%;left:34%;width:8%;height:124%;transform:skewX(-19deg);background:linear-gradient(90deg,#e4fcffce,#65b8ffad 12%,#0069e8cd 38%,#00c9f69e 72%,#edffff 83%,#4bc8ff50 87%,transparent);box-shadow:-4px 0 14px #dcffffba,5px 0 15px #33cbff9e;z-index:2;pointer-events:none}\nbody.prism.luminous #inicio .hero-copy{z-index:3!important;width:41%!important;padding:clamp(14px,2.1vw,44px)!important}\nbody.prism.luminous #inicio .hero-copy h1{color:#061053!important;letter-spacing:-.045em!important;font-weight:820!important;font-size:clamp(26px,min(3.05vw,5.3vh),53px)!important;line-height:1.03!important;text-shadow:0 1px 1px #fff8!important}\nbody.prism.luminous #inicio .hero-copy>p{color:#08255c!important;font-weight:520!important;font-size:clamp(13px,1vw,19px)!important}\nbody.prism.luminous #inicio .actions{display:flex!important;gap:12px!important}\nbody.prism.luminous #inicio .actions .btn{flex:1;white-space:nowrap;border-radius:999px!important;min-height:clamp(34px,5.5vh,52px)!important;font-size:clamp(11px,.95vw,17px)!important}\nbody.prism.luminous .btn.secondary,body.prism.luminous .see-partners,body.prism.luminous .tag{background:var(--glass)!important;color:#071653!important;border:1px solid #fff!important;box-shadow:var(--edge)!important}\nbody.prism.luminous #inicio .selo-utilidade-box{background:var(--glass)!important;border:1.5px solid #fff!important;box-shadow:var(--edge)!important;border-radius:23px!important}\nbody.prism.luminous #inicio .selo-utilidade-box strong{color:#071653!important;font-weight:850!important}\nbody.prism.luminous #inicio .selo-utilidade-box p{color:#142d60!important}\nbody.prism.luminous :is(.reviews-title,.review-card,.home-partners,.home-partner,.footer-royal-grid){background:var(--glass)!important;border:1.5px solid #f3ffff!important;box-shadow:var(--edge)!important}\nbody.prism.luminous :is(.reviews-title h2,.review-top strong,.partners-heading h2){color:#061452!important;font-weight:800!important}\nbody.prism.luminous :is(.review-card p,.review-date,.eyebrow,.google-pill){color:#10285f!important}\nbody.prism.luminous .stars{color:#f5a400!important;font-size:17px!important}\nbody.prism.luminous .google-pill{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important}\nbody.prism.luminous .google-source{color:#0033d8!important}\nbody.prism.luminous .review-card,body.prism.luminous .reviews-title{border-radius:23px!important}\nbody.prism.luminous .home-partners{position:relative;border-radius:24px!important;padding:9px 18px!important}\nbody.prism.luminous .partners-heading h2{font-size:clamp(17px,1.4vw,25px)!important}\nbody.prism.luminous .see-partners{border-radius:999px!important}\nbody.luminous .partner-loop-shell{position:relative;padding:0 24px}\nbody.luminous #inicio .home-partner-track{display:block!important;overflow-x:auto!important;scroll-snap-type:none!important;scroll-behavior:auto!important;padding:3px 2px 5px!important;scrollbar-width:none!important}\nbody.luminous .loop-belt{display:flex;width:max-content;gap:10px}\nbody.luminous .loop-set{display:flex;gap:10px;flex:none}\nbody.prism.luminous #inicio .home-partner{flex:0 0 clamp(105px,7.5vw,145px)!important;width:clamp(105px,7.5vw,145px)!important;border-radius:15px!important;scroll-snap-align:none!important}\nbody.luminous .loop-arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:4;display:grid;place-items:center;width:39px;height:39px;border-radius:50%;font-size:30px;line-height:1;cursor:pointer}\nbody.luminous .loop-prev{left:-35px}body.luminous .loop-next{right:-35px}\nbody.prism.luminous .footer-royal{background:transparent!important;box-shadow:none!important;border:0!important;padding:6px 0!important}\nbody.prism.luminous .footer-royal-grid{border-radius:25px!important;padding:2px 16px!important;min-height:40px!important;grid-template-columns:1fr 1fr 1fr!important}\nbody.prism.luminous .footer-policy,body.prism.luminous .footer-copy{color:#071653!important;font-weight:700!important}\nbody.prism.luminous .footer-logos .footer-logo-somos{display:none!important}\nbody.prism.luminous .footer-logos .footer-logo-coopex{width:140px!important;max-height:37px!important}\nbody.prism.luminous .floating-delivery{border-radius:999px!important;bottom:10px!important;right:3%!important}\nbody.prism.luminous #trabalhe :is(.work-info p,.work-info strong,.bau-details p,.form-note){color:#25446e!important}\n@media(min-width:1050px) and (min-height:650px){body.prism.luminous main>#inicio.active{grid-template-rows:minmax(0,1fr) auto auto!important;gap:12px!important}body.prism.luminous #inicio .hero-copy{justify-content:center!important}body.prism.luminous .reviews-title,body.prism.luminous .review-card{height:clamp(92px,13.7vh,132px)!important;padding:10px 18px!important}body.prism.luminous .home-partner{height:clamp(59px,8.7vh,86px)!important}body.prism.luminous .home-partner img{height:clamp(34px,5.9vh,57px)!important}}\n@media(max-width:1049px){body.prism.luminous .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;gap:8px!important}body.prism.luminous .topo .links{display:none!important}body.prism.luminous.menu-open .topo .links{display:flex!important;flex-direction:column!important;background:var(--glass)!important}body.prism.luminous #inicio .hero-copy{width:64%!important}body.luminous .hero-prism-ribbon{left:54%}}\n@media(max-width:680px){body.prism.luminous #inicio .hero-copy{width:100%!important;padding:20px!important}body.prism.luminous #inicio .hero-bg{width:100%!important;clip-path:none!important}body.luminous .hero-prism-ribbon{display:none}body.prism.luminous #inicio .hero-shade{background:transparent!important}body.prism.luminous #inicio .hero-copy h1{font-size:32px!important}body.luminous .loop-prev{left:-15px}body.luminous .loop-next{right:-15px}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr!important}body.prism.luminous .footer-royal{padding-bottom:65px!important}}\n</style><script>document.addEventListener('DOMContentLoaded',()=>{const shell=document.querySelector('#inicio .partner-loop-shell');if(!shell)return;const viewport=shell.querySelector('.home-partner-track'),belt=shell.querySelector('.loop-belt'),original=belt.querySelector('.loop-set');if(!original||!original.children.length)return;let period=0,position=0,last=0,hold=0;const reduced=matchMedia('(prefers-reduced-motion: reduce)');function setup(){belt.querySelectorAll('.loop-clone').forEach(e=>e.remove());const w=original.getBoundingClientRect().width;if(w<=0)return;period=w+10;const count=Math.max(2,Math.ceil(viewport.clientWidth/period)+2);for(let i=0;i<count;i++){const clone=original.cloneNode(true);clone.classList.add('loop-clone');clone.setAttribute('aria-hidden','true');clone.querySelectorAll('a').forEach(a=>a.tabIndex=-1);belt.append(clone)}position=viewport.scrollLeft%period;viewport.scrollLeft=position}function step(now){const dt=Math.min(50,now-(last||now));last=now;if(period&&!document.hidden&&document.querySelector('#inicio.active')&&!reduced.matches&&now>hold){position=(position+dt*.045)%period;viewport.scrollLeft=position}requestAnimationFrame(step)}function manual(dir){if(!period)setup();position=(viewport.scrollLeft+dir*(original.children[0].getBoundingClientRect().width+10)+period)%period;viewport.scrollLeft=position;hold=performance.now()+1800}shell.querySelector('.loop-prev').addEventListener('click',()=>manual(-1));shell.querySelector('.loop-next').addEventListener('click',()=>manual(1));viewport.addEventListener('pointerdown',()=>{hold=performance.now()+2500});viewport.addEventListener('touchmove',()=>{hold=performance.now()+2500},{passive:true});viewport.addEventListener('scroll',()=>{if(performance.now()<hold&&period)position=viewport.scrollLeft%period},{passive:true});viewport.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();manual(e.key==='ArrowLeft'?-1:1)}});new ResizeObserver(setup).observe(viewport);setup();requestAnimationFrame(step)});</script><style id=\"site-finish\">\nbody.prism.luminous .footer-royal-grid{grid-template-columns:1fr auto 1fr!important;gap:12px!important}\nbody.prism.luminous .footer-end{display:flex;align-items:center;justify-content:flex-end;gap:12px;min-width:0}\nbody.prism.luminous .footer-end .footer-copy{font-size:10px!important;text-align:right!important}\nbody.prism.luminous .footer-end .floating-delivery{position:static!important;inset:auto!important;transform:none!important;flex:none!important;margin:0!important;padding:7px 14px!important;min-height:39px!important}\nbody.prism.luminous .footer-end .floating-delivery strong{white-space:nowrap}\nbody.prism.luminous #inicio .home-partner,body.prism.luminous .all-partners-dialog .home-partner{width:clamp(78px,10vh,106px)!important;flex:0 0 clamp(78px,10vh,106px)!important;height:clamp(78px,10vh,106px)!important;aspect-ratio:1;border-radius:19px!important;padding:7px!important;background:linear-gradient(145deg,#ffffffd9,#c1ddff85 48%,#e9f8ffab)!important;box-shadow:0 4px 9px #2864b62b,inset 0 2px 2px #fff,inset 0 -2px 4px #98d8ff!important}\nbody.prism.luminous #inicio .home-partner img,body.prism.luminous .all-partners-dialog .home-partner img{width:100%!important;height:60%!important;object-fit:contain!important;background:transparent!important;border:0!important;border-radius:0!important}\nbody.prism.luminous .home-partner span{font-size:10px!important;line-height:1.13!important;overflow-wrap:anywhere}\nbody.prism.luminous .coopex-brand-official,body.prism.luminous .footer-logo-coopex{background:transparent!important;mix-blend-mode:normal!important}\nbody.prism.luminous :is(#sobre .two-col>div:first-child,#sobre .stat-card,#sobre .info-grid-site article,#servicos .card,#anuncie .bau-ad-card,#anuncie .anuncio-info-grid article,#anuncie .anuncio-cta,#trabalhe .work-form,#trabalhe .bau-box,#trabalhe .docs-box,#contato .contato-grid>div:first-child,#contato .contact-list a,#contato .contact-list>div,#contato .contato-card,#contato .mapa-card){background:var(--glass)!important;border:1.5px solid #efffff!important;box-shadow:var(--edge)!important;border-radius:25px!important}\nbody.prism.luminous main .secao :is(h2,h3){color:#071653!important}\nbody.prism.luminous main .secao :is(p,small,li,label,summary){color:#173763!important}\nbody.prism.luminous #trabalhe .work-info{background:transparent!important;border:0!important;box-shadow:none!important;backdrop-filter:none!important;display:grid!important;gap:12px!important;padding:0!important}\nbody.prism.luminous #trabalhe .work-intro{padding:18px 22px!important;border-radius:26px;background:linear-gradient(105deg,#eaf4ffed,#d3e7ffb8 60%,#8ec8ff9c);border:1px solid #fff;box-shadow:var(--edge)}\nbody.prism.luminous #trabalhe .work-intro h2{font-size:clamp(28px,3.2vw,53px)!important;line-height:1.03!important;letter-spacing:-.04em!important;margin:10px 0!important}\nbody.prism.luminous #trabalhe .work-intro p{font-size:clamp(12px,1vw,17px)!important;line-height:1.35!important;color:#071653!important}\nbody.prism.luminous #trabalhe .bau-box{display:grid!important;grid-template-columns:1fr minmax(85px,22%) 1.1fr!important;grid-template-rows:auto 1fr;column-gap:12px!important;align-items:center!important;padding:15px!important}\nbody.prism.luminous #trabalhe .bau-box h3{grid-column:1;grid-row:1;margin:0!important}\nbody.prism.luminous #trabalhe .bau-subtitle{grid-column:1;grid-row:2;color:#173763!important}\nbody.prism.luminous #trabalhe .bau-img,body.prism.luminous #trabalhe .bau-placeholder{grid-column:2;grid-row:1/3;width:100%!important;height:clamp(70px,12vh,125px)!important;object-fit:contain!important;background:transparent!important;border:0!important}\nbody.prism.luminous #trabalhe .bau-details{grid-column:3;grid-row:1/3}\nbody.prism.luminous #trabalhe .bau-details p{font-size:12px!important;color:#173763!important}\nbody.prism.luminous #trabalhe .docs-box{padding:15px!important}\nbody.prism.luminous #trabalhe .docs-list{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}\nbody.prism.luminous #trabalhe .docs-list li{background:linear-gradient(150deg,#fff9,#c8e2ff9c)!important;border:1px solid #fff!important;border-radius:13px!important;padding:9px!important;color:#071653!important}\nbody.prism.luminous #trabalhe .work-form{padding:clamp(18px,2vw,30px)!important;gap:clamp(8px,1.5vh,17px)!important;align-self:stretch!important}\nbody.prism.luminous #trabalhe .work-form h3{display:flex;gap:12px;align-items:center;font-size:clamp(23px,2vw,35px)!important}\nbody.prism.luminous #trabalhe .form-symbol{display:grid;place-items:center;width:43px;height:43px;border-radius:15px;background:var(--royal);color:#fff;box-shadow:var(--edge)}\nbody.prism.luminous #trabalhe .work-form :is(input:not([type=checkbox]),select){background:linear-gradient(150deg,#b2d6ff80,#f8fcffda 65%)!important;border:1px solid #fff!important;box-shadow:inset 0 2px 5px #326bc52c,0 3px 7px #326bc51c!important;border-radius:14px!important;color:#071653!important}\nbody.prism.luminous #trabalhe .work-form .btn{min-height:clamp(40px,6vh,58px)!important;font-size:18px!important;border-radius:999px!important}\nbody.prism.luminous #trabalhe .form-note{color:#173763!important}\n@media(min-width:1050px) and (min-height:650px){body.prism.luminous #trabalhe .trabalhe-grid{grid-template-columns:1.35fr 1fr!important;align-items:stretch!important;gap:18px!important}body.prism.luminous #trabalhe .secao{padding:10px 0!important}body.prism.luminous #sobre .two-col{align-items:stretch!important}body.prism.luminous #sobre .info-grid-site{min-height:clamp(140px,25vh,260px)}body.prism.luminous #contato .contato-grid{align-items:stretch!important}body.prism.luminous #contato .mapa-card iframe{height:clamp(180px,39vh,390px)!important}}\n@media(max-width:1049px){body.prism.luminous .footer-royal{padding:8px 0!important}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr auto!important}body.prism.luminous .footer-end{grid-column:1/-1;justify-content:center;flex-wrap:wrap}body.prism.luminous .footer-logos{grid-row:auto!important}}\n@media(max-width:680px){body.prism.luminous #trabalhe .work-intro{padding:17px!important}body.prism.luminous #trabalhe .docs-list{grid-template-columns:repeat(2,minmax(0,1fr))!important}body.prism.luminous #trabalhe .bau-box{grid-template-columns:1fr 85px!important}body.prism.luminous #trabalhe .bau-details{grid-column:1/-1;grid-row:3}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr!important}body.prism.luminous .footer-end{flex-direction:column;gap:6px}body.prism.luminous .footer-end .footer-copy{text-align:center!important}body.prism.luminous .footer-end .floating-delivery{width:100%!important;justify-content:center!important}}\n</style><script>(()=>{const cache=new Map();function removeWhite(img){if(!img.complete||!img.naturalWidth)return;const src=img.currentSrc||img.src;if(!src||src.startsWith('data:image/png;base64,')||img.dataset.cleaning)return;if(cache.has(src)){img.src=cache.get(src);return}img.dataset.cleaning='1';try{const c=document.createElement('canvas'),ratio=Math.min(1,600/Math.max(img.naturalWidth,img.naturalHeight));c.width=Math.max(1,Math.round(img.naturalWidth*ratio));c.height=Math.max(1,Math.round(img.naturalHeight*ratio));const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,c.width,c.height);const d=x.getImageData(0,0,c.width,c.height),p=d.data,w=c.width,h=c.height,n=w*h,seen=new Uint8Array(n),q=new Int32Array(n);let start=0,end=0;function add(i){if(seen[i])return;seen[i]=1;const j=i*4;const min=Math.min(p[j],p[j+1],p[j+2]),max=Math.max(p[j],p[j+1],p[j+2]);if(p[j+3]<12||(min>=225&&max-min<=22))q[end++]=i}for(let i=0;i<w;i++){add(i);add((h-1)*w+i)}for(let i=0;i<h;i++){add(i*w);add(i*w+w-1)}while(start<end){let i=q[start++],j=i*4;p[j+3]=0;if(i%w)add(i-1);if(i%w<w-1)add(i+1);if(i>=w)add(i-w);if(i<n-w)add(i+w)}if(end>n*.015&&end<n*.96){x.putImageData(d,0,0);const result=c.toDataURL('image/png');cache.set(src,result);img.src=result}}catch(e){}finally{delete img.dataset.cleaning}}function bind(img){if(img.dataset.boundLogo)return;img.dataset.boundLogo='1';if(img.complete)removeWhite(img);img.addEventListener('load',()=>removeWhite(img))}function scan(root){if(root.matches?.('.partner-transparent,.coopex-brand-official,.footer-logo-coopex'))bind(root);root.querySelectorAll?.('.partner-transparent,.coopex-brand-official,.footer-logo-coopex').forEach(bind)}document.addEventListener('DOMContentLoaded',()=>{scan(document);const loop=document.querySelector('.loop-belt');if(loop)new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(scan))).observe(loop,{childList:true,subtree:true})})})();</script><style>@media(min-width:681px){body.prism.luminous #inicio .hero-copy .actions,body.prism.luminous #inicio .hero-copy .selo-utilidade-box{width:min(100%,var(--hero-safe-width,100%))!important;max-width:100%!important;box-sizing:border-box!important;align-self:flex-start!important}body.prism.luminous #inicio .actions .btn{min-width:0!important;white-space:normal!important;text-align:center!important;padding-inline:8px!important}body.prism.luminous #inicio .selo-utilidade-box>div{min-width:0;overflow-wrap:break-word}}</style><script>(()=>{function fit(){const hero=document.querySelector('#inicio .hero-banner'),r=hero?.querySelector('.hero-prism-ribbon');if(!hero||!r||!hero.offsetWidth)return;const h=hero.getBoundingClientRect(),b=r.getBoundingClientRect();for(const el of hero.querySelectorAll('.hero-copy .actions,.hero-copy .selo-utilidade-box')){if(innerWidth<=680){el.style.removeProperty('--hero-safe-width');continue}const e=el.getBoundingClientRect();const edge=b.left+Math.max(0,b.bottom-e.bottom)*Math.tan(19*Math.PI/180);const width=Math.max(0,Math.floor(edge-e.left-14));el.style.setProperty('--hero-safe-width',width+'px')}}function init(){const hero=document.querySelector('#inicio .hero-banner');if(!hero)return;fit();new ResizeObserver(fit).observe(hero);const copy=hero.querySelector('.hero-copy');if(copy)new ResizeObserver(fit).observe(copy);window.addEventListener('resize',fit);document.fonts?.ready.then(fit);new MutationObserver(fit).observe(document.querySelector('#inicio'),{attributes:true,attributeFilter:['class']})}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();</script></body>\n</html>\n"


# Identidade visual compartilhada com o painel Financeiro.
_SITE_FIN = "https://www.financeiro.coopexentregas.com.br"
_SITE_NAV = r'''<nav class="site-fin-nav" aria-label="Menu COOPEX">
<a class="site-fin-brand" href="https://www.financeiro.coopexentregas.com.br/resumo">▣ PAINEL COOPEX</a>
<a href="https://www.financeiro.coopexentregas.com.br/resumo">◉ Resumo</a>
<details><summary>▣ Financeiro</summary><div><a href="https://www.financeiro.coopexentregas.com.br/lancamentos">Lançamentos</a><a href="https://www.financeiro.coopexentregas.com.br/receitas">Receitas Coop</a><a href="https://www.financeiro.coopexentregas.com.br/despesas">Despesas Coop</a><a href="https://www.financeiro.coopexentregas.com.br/coop-receitas">Receitas Cooperados</a><a href="https://www.financeiro.coopexentregas.com.br/coop-despesas">Despesas Cooperados</a><a href="https://www.financeiro.coopexentregas.com.br/beneficios">Benefícios</a></div></details>
<details><summary>♧ Cadastros</summary><div><a href="https://www.financeiro.coopexentregas.com.br/cooperados">Cooperados</a><a href="https://www.financeiro.coopexentregas.com.br/estabelecimentos">Estabelecimentos</a><a href="https://www.financeiro.coopexentregas.com.br/documentos">Documentos</a><a href="https://www.financeiro.coopexentregas.com.br/tabelas">Tabelas</a></div></details>
<a href="https://www.financeiro.coopexentregas.com.br/admin/parcerias">Parcerias</a><a href="https://www.financeiro.coopexentregas.com.br/admin/mapa-direcao">Mapa</a><a href="https://www.financeiro.coopexentregas.com.br/supervisao">Supervisão</a>
<details><summary>Operação</summary><div><a href="https://www.financeiro.coopexentregas.com.br/escala">Escala</a><a href="https://www.financeiro.coopexentregas.com.br/trocas">Trocas</a><a href="https://www.financeiro.coopexentregas.com.br/historico">Histórico</a></div></details>
<details><summary>Gestão</summary><div><a href="https://www.financeiro.coopexentregas.com.br/avaliacoes">Avaliações</a><a href="https://www.financeiro.coopexentregas.com.br/avisos">Avisos</a></div></details>
<a class="site-fin-active" href="/admin-site/painel" aria-current="page">◎ Site</a><a href="https://www.financeiro.coopexentregas.com.br/configuracoes">⚙ Configurações</a>
</nav>'''
_SITE_GLASS = r'''<style>
body.admin-page{background:linear-gradient(145deg,#b8d8f5,#edf6ff 42%,#d6e8f9);color:#12335c;min-height:100vh}
.site-fin-nav{position:sticky;top:0;z-index:100;display:flex;align-items:center;flex-wrap:wrap;gap:5px;padding:7px;border:2px solid white;border-radius:19px;background:linear-gradient(115deg,#65c8f8,#267bcf 43%,#12438d);box-shadow:0 5px 15px #154a8260,inset 0 2px 6px #ffffff90;font:700 13px system-ui;color:white}
.site-fin-nav a,.site-fin-nav summary{display:block;padding:9px 8px;color:white;text-decoration:none;cursor:pointer;white-space:nowrap;border-radius:10px}
.site-fin-nav .site-fin-brand{border:1px solid white;background:#ffffff24;padding:13px 15px;margin-right:4px}
.site-fin-nav .site-fin-active,.site-fin-nav a:hover,.site-fin-nav summary:hover{background:linear-gradient(#fff,#dceeff);color:#12438d;box-shadow:inset 0 1px 3px white,0 2px 5px #164a7c55}
.site-fin-nav details{position:relative}.site-fin-nav details div{position:absolute;min-width:190px;background:#164d96;border:1px solid #cbe8ff;border-radius:12px;padding:5px;box-shadow:0 8px 18px #17395d55}
body.admin-page .admin-top{position:relative;top:auto;background:linear-gradient(120deg,#ffffffd9,#d7ebff);border:1px solid white;border-radius:16px;margin:10px;box-shadow:0 4px 12px #386fa533}
body.admin-page .admin-box{background:linear-gradient(135deg,#fffffff0,#e0efffe0);border:1px solid white;border-radius:19px;box-shadow:0 7px 19px #2b61942b,inset 0 1px 3px white}
body.admin-page .admin-stats-site>div{background:linear-gradient(120deg,#f7fcff,#cce4fb);border:1px solid white;box-shadow:inset 0 1px 4px white,0 3px 9px #245f9b22}
body.admin-page input:not([type=checkbox]):not([type=radio]),body.admin-page textarea,body.admin-page select{background:#ffffffdc;border:1px solid #b4d1ee;box-shadow:inset 0 2px 5px #285d9410;border-radius:10px}
body.admin-page .btn{box-shadow:0 3px 9px #245f9b33,inset 0 1px 2px #ffffff80;border-radius:12px}
body.admin-page .btn.primary{background:linear-gradient(135deg,#51b7f7,#0753b7);color:white;border:1px solid #d5edff}
</style>'''
for _site_admin_template in ("admin_dashboard.html", "admin_card.html"):
    _site_html = TEMPLATES[_site_admin_template]
    _site_html = _site_html.replace("</head>", _SITE_GLASS + "</head>", 1)
    import re as _site_re
    _site_html = _site_re.sub(r"(<body\b[^>]*>)", lambda m: m.group(1) + _SITE_NAV, _site_html, count=1)
    TEMPLATES[_site_admin_template] = _site_html


# Layout administrativo de largura integral e card publico em vidro.
_SITE_FULL_GLASS = r'''<style>
body.admin-page{margin:0!important;padding:0!important;background:linear-gradient(145deg,#b8d9f4,#eaf5ff 45%,#c5dff6)!important;font-family:system-ui,-apple-system,sans-serif}
body.admin-page .admin-container{width:100%!important;max-width:none!important;margin:0!important;padding:10px!important;box-sizing:border-box}
body.admin-page .admin-top{position:relative!important;inset:auto!important;z-index:1!important;margin:8px 10px!important;padding:12px 16px!important;min-height:64px;height:auto!important;overflow:visible!important}
body.admin-page .admin-box{padding:16px!important;margin:0 0 12px!important;border-radius:15px!important;background:linear-gradient(125deg,#f9fdff,#d4e9fc)!important;box-shadow:0 5px 15px #16477d35,inset 0 1px 3px white!important}
body.admin-page .admin-box h2{font-size:19px;margin:0 0 12px}
body.admin-page .admin-stats-site{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
body.admin-page .admin-stats-site>div{padding:12px!important}
body.admin-page .admin-stats-site strong{font-size:27px!important}
body.admin-page .preview-wrap{grid-template-columns:minmax(280px,360px) minmax(0,1fr)!important;gap:16px!important}
body.admin-page .phone-preview{background:linear-gradient(145deg,#edf8ff,#6b9dce,#16365e)!important;border:1px solid white;box-shadow:0 12px 30px #153e7755,inset 0 2px 5px white!important}
body.admin-page .site-fin-nav{position:sticky!important;top:0!important;z-index:1000!important;margin:0!important;min-height:64px}
body.admin-page .site-fin-nav>a:last-child{margin-left:auto}
@media(max-width:760px){body.admin-page .preview-wrap{grid-template-columns:1fr!important}body.admin-page .admin-container{padding:6px!important}}
</style>'''
for _site_admin_template in ("admin_dashboard.html","admin_card.html"):
    TEMPLATES[_site_admin_template] = TEMPLATES[_site_admin_template].replace("</head>",_SITE_FULL_GLASS+"</head>",1).replace("</nav>",'<a href="/admin-site/sair">↪ Sair</a></nav>',1)
_SITE_PUBLIC_GLASS = r'''<style>
html,body{min-height:100%;width:100%;margin:0}
body{padding:0!important;align-items:stretch!important;background:radial-gradient(ellipse at 15% 0%,#5abcf9,transparent 55%),linear-gradient(145deg,var(--primary),#062450)!important}
.page{width:100%!important;min-height:100dvh!important;border-radius:0!important;padding:clamp(18px,4vw,48px)!important;box-shadow:none!important}
.page::before,.page::after{opacity:.15!important;filter:blur(24px)}
.content{width:100%;max-width:1050px;margin:auto;min-height:calc(100dvh - 96px)!important}
.name{font-family:system-ui,-apple-system,sans-serif!important;font-weight:850;letter-spacing:-.03em}
.bio{max-width:680px!important}
.avatar-wrap{border:1px solid #ffffffc0;background:linear-gradient(145deg,#ffffffb0,#ffffff25)!important;box-shadow:0 10px 28px #001c5260,inset 0 2px 5px white!important}
.links{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:14px!important;width:100%}
.link-btn{border-radius:19px!important;min-height:68px!important;background:linear-gradient(135deg,var(--btn),color-mix(in srgb,var(--btn) 78%,var(--primary)))!important;border:1px solid #ffffffd0!important;box-shadow:0 8px 22px #001b534d,inset 0 2px 4px #ffffffc0!important;backdrop-filter:blur(18px)}
.link-btn:hover{transform:translateY(-2px)}
.link-icon{border:1px solid #ffffffa0;box-shadow:inset 0 1px 4px #ffffff90}
.video-box{max-width:800px;width:100%;margin:18px auto!important;border:1px solid #ffffff80}
@media(max-width:600px){.page{padding:20px 14px!important}.content{min-height:calc(100dvh - 40px)!important}.links{grid-template-columns:1fr}}
</style>'''
TEMPLATES["instagram_card.html"] = TEMPLATES["instagram_card.html"].replace("</head>",_SITE_PUBLIC_GLASS+"</head>",1)

# Mesmo favicon SVG do Financeiro, incorporado sem dependencia de outro servidor.
_SITE_FAVICON = "<link rel=\"icon\" type=\"image/svg+xml\" sizes=\"any\" href=\"data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2264%22%20height%3D%2264%22%20viewBox%3D%220%200%2064%2064%22%3E%0A%3C!--%20S%C3%ADmbolo%20COOPEX%20em%20fundo%20transparente%3A%20formas%20fi%C3%A9is%20%C3%A0%20marca%20original%2C%20preenchendo%20a%20aba.%20--%3E%0A%3Cg%20fill%3D%22none%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%0A%3Cpath%20d%3D%22M7%2018%20Q17%208%2030%2019%22%20stroke%3D%22%2300194A%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M7%2018%20Q17%208%2030%2019%22%20stroke%3D%22%2309A9F5%22%20stroke-width%3D%229%22%2F%3E%0A%3Cpath%20d%3D%22M34%2019%20Q46%208%2057%2018%22%20stroke%3D%22%23003322%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M34%2019%20Q46%208%2057%2018%22%20stroke%3D%22%2300D66B%22%20stroke-width%3D%229%22%2F%3E%0A%3Cpath%20d%3D%22M7%2045%20Q17%2056%2030%2045%22%20stroke%3D%22%2300194A%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M7%2045%20Q17%2056%2030%2045%22%20stroke%3D%22%2309A9F5%22%20stroke-width%3D%229%22%2F%3E%0A%3Cpath%20d%3D%22M34%2045%20Q46%2056%2057%2045%22%20stroke%3D%22%23003322%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M34%2045%20Q46%2056%2057%2045%22%20stroke%3D%22%2300D66B%22%20stroke-width%3D%229%22%2F%3E%0A%3Cpath%20d%3D%22M30%2019%20Q25%2030%2031%2044%22%20stroke%3D%22%2300417D%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M30%2019%20Q25%2030%2031%2044%22%20stroke%3D%22%23078FF0%22%20stroke-width%3D%229%22%2F%3E%0A%3Cpath%20d%3D%22M34%2019%20Q39%2030%2033%2044%22%20stroke%3D%22%23005B30%22%20stroke-width%3D%2212%22%2F%3E%0A%3Cpath%20d%3D%22M34%2019%20Q39%2030%2033%2044%22%20stroke%3D%22%2300D66B%22%20stroke-width%3D%229%22%2F%3E%0A%3C%2Fg%3E%0A%3Cg%20fill%3D%22%23fff%22%20stroke%3D%22%23193252%22%20stroke-width%3D%221.4%22%3E%0A%3Ccircle%20cx%3D%2232%22%20cy%3D%225.8%22%20r%3D%225.2%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2258.2%22%20r%3D%225.2%22%2F%3E%0A%3Ccircle%20cx%3D%2218.5%22%20cy%3D%2232%22%20r%3D%225.2%22%2F%3E%3Ccircle%20cx%3D%2245.5%22%20cy%3D%2232%22%20r%3D%225.2%22%2F%3E%0A%3C%2Fg%3E%3C%2Fsvg%3E\">"
for _site_key, _site_value in list(TEMPLATES.items()):
    if '</head>' in _site_value:
        TEMPLATES[_site_key] = _site_value.replace('</head>', _SITE_FAVICON + '</head>', 1)

# Logos SomosCoop apontam ao portal oficial sem retirar o visitante do site.
_somos_attrs = "href=\"https://www.somos.coop.br/\" target=\"_blank\" rel=\"noopener noreferrer\" aria-label=\"Visitar o site SomosCoop\""
TEMPLATES["index.html"] = _site_re.sub(r'<div class="somos-wrap">(\s*<img[^>]+>\s*)</div>', lambda m: '<a class="somos-wrap" '+_somos_attrs+'>'+m.group(1)+'</a>', TEMPLATES["index.html"])
TEMPLATES["index.html"] = _site_re.sub(r'(<img class="footer-logo-somos"[^>]+>)', lambda m: '<a '+_somos_attrs+'>'+m.group(1)+'</a>', TEMPLATES["index.html"])

# Menu original do Financeiro: mesmas rotas, permissões e estilos, sem duplicar a estrutura.
_FIN_NAV_ORIGIN = "https://www.financeiro.coopexentregas.com.br"
_FIN_NAV_HEAD = r'''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
<link rel="stylesheet" href="https://www.financeiro.coopexentregas.com.br/static/css/admin_light_v8.css?v=20261124">
<link rel="stylesheet" href="https://www.financeiro.coopexentregas.com.br/static/css/admin_glass_3d_global.css?v=20261124">
<style>
body.admin-page{padding-top:68px!important}
body.admin-page .alv8-top{position:fixed!important;top:0!important;left:0!important;right:0!important;height:68px!important;z-index:5000!important}
body.admin-page .admin-box{background:var(--cx3-glass)!important;border:1.6px solid #fff!important;border-radius:19px!important;box-shadow:var(--cx3-shadow)!important}
body.admin-page .admin-container{max-width:none!important;width:100%!important}
body.admin-page .site-fin-nav{display:none!important}
@media(max-width:1179px){body.admin-page{padding-top:116px!important}body.admin-page .alv8-top{height:116px!important}}
@media(max-width:600px){body.admin-page{padding-top:112px!important}body.admin-page .alv8-top{height:112px!important}}
</style>'''
_FIN_NAV_BODY = r'''<div id="coopex-shared-menu"><header class="alv8-top"><a class="alv8-brand" href="https://www.financeiro.coopexentregas.com.br/admin/leve/resumo"><span class="alv8-brand-copy"><small>PAINEL COOPEX</small><strong>COOPEX</strong></span></a><nav class="alv8-nav"><a class="alv8-direct" href="https://www.financeiro.coopexentregas.com.br/admin/leve/resumo">Resumo</a><div class="alv8-group"><button type="button">Site <i class="bi bi-chevron-down"></i></button><div class="alv8-menu"><a href="/admin-site/painel">Site</a><a href="/admin-site/card">Card Instagram</a></div></div><span class="alv8-spacer"></span><a class="alv8-direct" href="/admin-site/sair">Sair</a></nav></header></div>
<script>
(function(){
const root=document.getElementById('coopex-shared-menu');
const origin='https://www.financeiro.coopexentregas.com.br';
function close(){root.querySelectorAll('.alv8-group.open').forEach(g=>{g.classList.remove('open');g.querySelector('button').setAttribute('aria-expanded','false')})}
document.addEventListener('click',e=>{const b=e.target.closest('#coopex-shared-menu .alv8-group>button');if(b){e.preventDefault();const g=b.parentElement,open=!g.classList.contains('open');close();if(open){g.classList.add('open');b.setAttribute('aria-expanded','true')}return}if(!e.target.closest('#coopex-shared-menu .alv8-menu'))close()});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
fetch(origin+'/admin/leve/menu-site',{credentials:'include',cache:'no-store'}).then(r=>{if(!r.ok)throw Error('sessão Financeiro indisponível');return r.text()}).then(html=>{
const doc=new DOMParser().parseFromString(html,'text/html');if(!doc.querySelector('header.alv8-top'))throw Error('menu indisponível');
root.replaceChildren(...doc.body.childNodes);doc.head.querySelectorAll('style').forEach(x=>root.appendChild(x));
root.querySelectorAll('.alv8-group>button').forEach(b=>{b.setAttribute('aria-haspopup','true');b.setAttribute('aria-expanded','false');if(b.textContent.trim().startsWith('Site'))b.classList.add('active')});
const sair=root.querySelector('.coopex-nav-sair');if(sair)sair.href='/admin-site/sair?financeiro=1';
}).catch(()=>{});
})();
</script>'''
for _site_admin_template in ("admin_dashboard.html","admin_card.html"):
    _html = TEMPLATES[_site_admin_template]
    _html = _site_re.sub(r'<nav class="site-fin-nav"[^>]*>.*?</nav>', lambda m: _FIN_NAV_BODY, _html, count=1, flags=_site_re.S)
    _html = _html.replace("</head>", _FIN_NAV_HEAD + "</head>", 1)
    TEMPLATES[_site_admin_template] = _html

# Editor profissional e card público com personalização de vidro.
_CARD_EDITOR = "<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <title>Configuração do Card Instagram - COOPEX</title>\n  <link rel=\"stylesheet\" href=\"{{ url_for('static', filename='style.css') }}\">\n\n  <style>\n    :root{\n      --royal:#0047b8;\n      --blue:#063f99;\n      --light:#f5f9ff;\n      --border:#dbeafe;\n      --text:#0f172a;\n      --muted:#64748b;\n      --danger:#dc2626;\n    }\n\n    *{box-sizing:border-box}\n\n    body.admin-page{\n      margin:0;\n      background:linear-gradient(180deg,#eef6ff,#fff);\n      font-family:Arial,Helvetica,sans-serif;\n      color:var(--text);\n    }\n\n    .admin-top{\n      position:sticky;\n      top:0;\n      z-index:10;\n      background:#fff;\n      border-bottom:1px solid var(--border);\n      padding:14px 22px;\n      display:flex;\n      align-items:center;\n      justify-content:space-between;\n      gap:16px;\n      box-shadow:0 8px 24px rgba(15,23,42,.06);\n    }\n\n    .admin-top strong{\n      display:block;\n      color:var(--royal);\n      font-size:20px;\n    }\n\n    .admin-top span{\n      display:block;\n      color:var(--muted);\n      font-size:13px;\n      margin-top:3px;\n    }\n\n    .admin-actions{\n      display:flex;\n      gap:8px;\n      flex-wrap:wrap;\n    }\n\n    .admin-container{\n      max-width:1220px;\n      margin:0 auto;\n      padding:22px;\n    }\n\n    .admin-box{\n      background:#fff;\n      border:1px solid var(--border);\n      border-radius:22px;\n      padding:20px;\n      margin-bottom:18px;\n      box-shadow:0 12px 35px rgba(15,23,42,.07);\n    }\n\n    .admin-box h2{\n      margin:0 0 12px;\n      color:var(--royal);\n    }\n\n    .form-grid{\n      display:grid;\n      grid-template-columns:repeat(2,minmax(0,1fr));\n      gap:14px;\n    }\n\n    .form-grid label,\n    .link-form label{\n      display:flex;\n      flex-direction:column;\n      gap:7px;\n      font-weight:800;\n      font-size:13px;\n      color:#334155;\n    }\n\n    .form-grid input,\n    .form-grid textarea,\n    .form-grid select,\n    .link-form input,\n    .link-form textarea{\n      width:100%;\n      border:1px solid #cbd5e1;\n      border-radius:14px;\n      padding:11px 12px;\n      font-size:14px;\n      background:#fff;\n    }\n\n    .form-grid textarea{\n      min-height:92px;\n      resize:vertical;\n    }\n\n    .full{\n      grid-column:1/-1;\n    }\n\n    .help{\n      font-size:12px;\n      color:var(--muted);\n      font-weight:600;\n      line-height:1.45;\n    }\n\n    .btn{\n      border:none;\n      border-radius:999px;\n      padding:10px 16px;\n      text-decoration:none;\n      font-weight:900;\n      cursor:pointer;\n      display:inline-flex;\n      align-items:center;\n      justify-content:center;\n      gap:6px;\n    }\n\n    .btn.primary{\n      background:var(--royal);\n      color:#fff;\n    }\n\n    .btn.secondary{\n      background:#eaf2ff;\n      color:var(--royal);\n      border:1px solid #bfdbfe;\n    }\n\n    .btn.danger{\n      background:#fee2e2;\n      color:#991b1b;\n    }\n\n    .btn.small{\n      padding:8px 12px;\n      font-size:13px;\n    }\n\n    .flash{\n      padding:12px 14px;\n      border-radius:14px;\n      margin-bottom:12px;\n      font-weight:800;\n    }\n\n    .flash.ok{\n      background:#dcfce7;\n      color:#166534;\n    }\n\n    .flash.erro{\n      background:#fee2e2;\n      color:#991b1b;\n    }\n\n    .preview-wrap{\n      display:grid;\n      grid-template-columns:390px 1fr;\n      gap:20px;\n      align-items:start;\n    }\n\n    .phone-preview{\n      width:360px;\n      max-width:100%;\n      border-radius:34px;\n      padding:10px;\n      background:#0f172a;\n      box-shadow:0 24px 55px rgba(15,23,42,.25);\n      margin:auto;\n    }\n\n    .phone-screen{\n      height:700px;\n      border-radius:26px;\n      overflow:hidden;\n      background:#fff;\n      border:4px solid #111827;\n    }\n\n    .phone-screen iframe{\n      width:100%;\n      height:100%;\n      border:0;\n    }\n\n    .color-row{\n      display:grid;\n      grid-template-columns:repeat(5,minmax(0,1fr));\n      gap:10px;\n    }\n\n    .color-row input[type=color]{\n      height:44px;\n      padding:4px;\n    }\n\n    .link-card{\n      display:grid;\n      grid-template-columns:70px 1fr auto;\n      gap:12px;\n      align-items:center;\n      border:1px solid var(--border);\n      border-radius:18px;\n      padding:12px;\n      margin-top:12px;\n      background:#f8fbff;\n    }\n\n    .thumb{\n      width:60px;\n      height:60px;\n      border-radius:18px;\n      background:#eaf2ff;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      overflow:hidden;\n      color:var(--royal);\n      font-weight:900;\n    }\n\n    .thumb img{\n      width:100%;\n      height:100%;\n      object-fit:cover;\n    }\n\n    .link-form{\n      display:grid;\n      grid-template-columns:1.1fr 1fr 1.7fr .45fr .7fr;\n      gap:10px;\n      align-items:end;\n    }\n\n    .check{\n      flex-direction:row!important;\n      align-items:center!important;\n      gap:8px!important;\n    }\n\n    .check input{\n      width:auto!important;\n    }\n\n    .admin-subtitle{\n      grid-column:1/-1;\n      margin-top:6px;\n      padding:12px 14px;\n      border-radius:16px;\n      background:#f1f7ff;\n      color:var(--royal);\n      font-weight:900;\n    }\n\n    .current{\n      font-size:12px;\n      color:#166534;\n      font-weight:800;\n    }\n\n    @media(max-width:900px){\n      .preview-wrap{\n        grid-template-columns:1fr;\n      }\n\n      .form-grid,\n      .link-form,\n      .color-row{\n        grid-template-columns:1fr;\n      }\n\n      .admin-top{\n        align-items:flex-start;\n        flex-direction:column;\n      }\n\n      .phone-screen{\n        height:640px;\n      }\n    }\n  </style>\n<style>\nbody.admin-page .card-workspace{display:grid!important;grid-template-columns:minmax(270px,360px) minmax(0,1fr)!important;gap:18px!important;align-items:start}\nbody.admin-page .card-preview-pane{position:sticky;top:84px;min-width:0}\nbody.admin-page .card-controls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}\nbody.admin-page .card-controls label{min-width:0;padding:10px;border:1px solid white;border-radius:12px;background:linear-gradient(135deg,#fff,#cce5ff);box-shadow:inset 0 2px 3px white,0 5px 12px #145a9f25}\nbody.admin-page .card-controls input[type=range]{width:100%;padding:0!important;height:22px;accent-color:#0753b7}\nbody.admin-page .card-controls output{display:block;text-align:right;font-weight:900;color:#0753b7}\nbody.admin-page .card-link-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}\nbody.admin-page .card-link-grid .link-card{display:grid!important;grid-template-columns:minmax(0,1fr)!important;gap:8px!important;padding:14px!important;margin:0!important;min-width:0;border:1.6px solid white!important;border-radius:18px!important;background:linear-gradient(135deg,#fff,#e6f3ff 58%,#c6e2ff)!important;box-shadow:0 12px 25px #11579935,inset 0 3px 3px #fff!important}\nbody.admin-page .card-link-grid .link-form{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:7px!important}\nbody.admin-page .card-link-grid .link-form label:nth-child(-n+3){grid-column:1/-1}\nbody.admin-page .card-link-grid input{min-width:0;width:100%}\nbody.admin-page .card-link-grid .thumb{width:48px;height:48px}\nbody.admin-page .card-link-grid .thumb img{object-fit:contain}\n.card-bio-actions{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.card-bio-actions a,.card-bio-actions button{font-size:12px}\n@media(max-width:1100px){body.admin-page .card-link-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:800px){body.admin-page .card-workspace{grid-template-columns:minmax(0,1fr)!important}body.admin-page .card-preview-pane{position:static}body.admin-page .card-controls{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:550px){body.admin-page .card-link-grid{grid-template-columns:1fr}}\n</style></head>\n\n<body class=\"admin-page\">\n  \n\n  <main class=\"admin-container\">\n    {% with messages = get_flashed_messages(with_categories=true) %}\n      {% for cat, msg in messages %}\n        <div class=\"flash {{ cat }}\">{{ msg }}</div>\n      {% endfor %}\n    {% endwith %}\n\n    <section class=\"admin-box preview-wrap card-workspace\">\n      <div class=\"card-preview-pane\">\n        <h2>Prévia do card</h2>\n\n        <p class=\"help\">\n          Use este link na bio do Instagram:\n          <strong>{{ request.url_root.rstrip('/') }}{{ url_for('card_instagram') }}</strong>\n        </p>\n\n        <div class=\"card-bio-actions\"><a class=\"btn secondary small\" href=\"{{ url_for('card_instagram') }}\" target=\"_blank\" rel=\"noopener\">Ver card</a><button type=\"button\" class=\"btn secondary small\" onclick=\"navigator.clipboard.writeText(this.dataset.url).then(()=>this.textContent='Copiado!')\" data-url=\"{{ request.url_root.rstrip('/') }}{{ url_for('card_instagram') }}\">Copiar link</button></div><div class=\"phone-preview\">\n          <div class=\"phone-screen\">\n            <iframe src=\"{{ url_for('card_instagram') }}\"></iframe>\n          </div>\n        </div>\n      </div>\n\n      <div>\n        <h2>Dados principais</h2>\n\n        <form method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('salvar_card_configuracoes') }}\" class=\"form-grid\">\n          <label>Nome principal\n            <input name=\"card_nome\" value=\"{{ card.card_nome }}\" placeholder=\"Ex: COOPEX Entregas\">\n          </label>\n\n          <label>Descrição curta\n            <input name=\"card_descricao\" value=\"{{ card.card_descricao }}\" placeholder=\"Ex: Cooperativa de Motofretistas\">\n          </label>\n\n          <label class=\"full\">Bio / apresentação\n            <textarea name=\"card_bio\" placeholder=\"Texto curto que aparece abaixo do nome\">{{ card.card_bio }}</textarea>\n          </label>\n\n          <label>Localização da cooperativa\n            <input name=\"card_localizacao\" value=\"{{ card.card_localizacao }}\" placeholder=\"Ex: Natal/RN\">\n          </label>\n\n          <label>Link da localização no Google Maps\n            <input name=\"card_mapa_link\" value=\"{{ card.card_mapa_link }}\" placeholder=\"Cole aqui o link do mapa\">\n          </label>\n\n          <div class=\"admin-subtitle\">Cores e estilo</div>\n\n          <div class=\"color-row full\">\n            <label>Cor principal\n              <input type=\"color\" name=\"card_cor_primaria\" value=\"{{ card.card_cor_primaria or '#0047B8' }}\">\n            </label>\n\n            <label>Cor secundária\n              <input type=\"color\" name=\"card_cor_secundaria\" value=\"{{ card.card_cor_secundaria or '#FFFFFF' }}\">\n            </label>\n\n            <label>Cor dos textos\n              <input type=\"color\" name=\"card_cor_texto\" value=\"{{ card.card_cor_texto or '#FFFFFF' }}\">\n            </label>\n\n            <label>Cor dos botões\n              <input type=\"color\" name=\"card_cor_botao\" value=\"{{ card.card_cor_botao or '#FFFFFF' }}\">\n            </label>\n\n            <label>Texto do botão\n              <input type=\"color\" name=\"card_cor_texto_botao\" value=\"{{ card.card_cor_texto_botao or '#0047B8' }}\">\n            </label>\n          </div>\n\n          <input type=\"hidden\" name=\"card_estilo\" value=\"vidro\"><div class=\"admin-subtitle\">Personalização do vidro 3D</div><div class=\"card-controls full\">\n{% for key,label,minimo,maximo in [('card_colunas','Colunas no computador',1,3),('card_raio','Arredondamento (px)',10,35),('card_altura_botao','Altura dos botões (px)',48,100),('card_avatar_tamanho','Tamanho da foto (px)',80,160),('card_intensidade_vidro','Intensidade do vidro (%)',30,100)] %}\n<label>{{ label }}<input type=\"range\" name=\"{{ key }}\" min=\"{{ minimo }}\" max=\"{{ maximo }}\" value=\"{{ card[key] }}\" oninput=\"this.nextElementSibling.value=this.value\"><output>{{ card[key] }}</output></label>\n{% endfor %}</div>\n<div class=\"admin-subtitle\">Elementos visíveis</div>\n{% for key,label in [('card_mostrar_logo','Mostrar logo'),('card_mostrar_avatar','Mostrar foto'),('card_mostrar_localizacao','Mostrar localização'),('card_mostrar_rodape','Mostrar rodapé')] %}<label class=\"check\"><input type=\"checkbox\" name=\"{{ key }}\" {% if card[key]=='1' %}checked{% endif %}>{{ label }}</label>{% endfor %}\n<label class=\"full\">Texto personalizado do rodapé<input name=\"card_rodape\" maxlength=\"180\" value=\"{{ card.card_rodape }}\" placeholder=\"Ex.: COOPEX Entregas • Desde 2002\"></label>\n\n          <div class=\"admin-subtitle\">Imagens, logo e vídeo</div>\n\n          <label>Foto principal/perfil\n            <input type=\"file\" name=\"card_foto\" accept=\"image/*\">\n            {% if card.card_foto %}\n              <span class=\"current\">Foto atual cadastrada</span>\n            {% endif %}\n          </label>\n\n          <label>Logo\n            <input type=\"file\" name=\"card_logo\" accept=\"image/*\">\n            {% if card.card_logo %}\n              <span class=\"current\">Logo atual cadastrada</span>\n            {% endif %}\n          </label>\n\n          <label>Imagem de fundo opcional\n            <input type=\"file\" name=\"card_fundo_imagem\" accept=\"image/*\">\n            {% if card.card_fundo_imagem %}\n              <span class=\"current\">Fundo atual cadastrado</span>\n            {% endif %}\n          </label>\n\n          <label>Vídeo de apresentação opcional\n            <input type=\"file\" name=\"card_video\" accept=\"video/mp4,video/webm,video/quicktime\">\n            {% if card.card_video %}\n              <span class=\"current\">Vídeo atual cadastrado</span>\n            {% endif %}\n          </label>\n\n          <label class=\"check full\">\n            <input type=\"checkbox\" name=\"card_mostrar_video\" {% if card.card_mostrar_video == '1' %}checked{% endif %}>\n            Mostrar vídeo de apresentação no card\n          </label>\n\n          <div class=\"full\">\n            <button class=\"btn primary\" type=\"submit\">Salvar configuração do card</button>\n          </div>\n        </form>\n      </div>\n    </section>\n\n    <section class=\"admin-box\">\n      <h2>Cadastrar novo botão/link</h2>\n\n      <form method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('card_link_novo') }}\" class=\"link-form\">\n        <label>Título\n          <input name=\"titulo\" placeholder=\"Ex: WhatsApp\" required>\n        </label>\n\n        <label>Subtítulo\n          <input name=\"subtitulo\" placeholder=\"Ex: Atendimento COOPEX\">\n        </label>\n\n        <label>Link/URL\n          <input name=\"url\" placeholder=\"https://wa.me/5584981110706\">\n        </label>\n\n        <label>Ordem\n          <input name=\"ordem\" type=\"number\" value=\"0\">\n        </label>\n\n        <label class=\"check\">\n          <input type=\"checkbox\" name=\"ativo\" checked>\n          Ativo\n        </label>\n\n        <label class=\"full\">Ícone ou logo do botão\n          <input name=\"icone\" type=\"file\" accept=\"image/*\">\n        </label>\n\n        <div class=\"full\">\n          <button class=\"btn primary\" type=\"submit\">Cadastrar botão</button>\n        </div>\n      </form>\n    </section>\n\n    <section class=\"admin-box\">\n      <h2>Botões/links cadastrados</h2>\n\n      <div class=\"card-link-grid\">{% for l in links|sort(attribute='ordem') %}\n        <div class=\"link-card\">\n          <div class=\"thumb\">\n            {% if l.icone %}\n              <img src=\"{{ arquivo_url(l.icone) }}\" alt=\"{{ l.titulo }}\">\n            {% else %}\n              ↗\n            {% endif %}\n          </div>\n\n          <form method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('card_link_editar', link_id=l.id) }}\" class=\"link-form\">\n            <label>Título\n              <input name=\"titulo\" value=\"{{ l.titulo }}\">\n            </label>\n\n            <label>Subtítulo\n              <input name=\"subtitulo\" value=\"{{ l.subtitulo or '' }}\">\n            </label>\n\n            <label>Link\n              <input name=\"url\" value=\"{{ l.url }}\">\n            </label>\n\n            <label>Ordem\n              <input name=\"ordem\" type=\"number\" value=\"{{ l.ordem }}\">\n            </label>\n\n            <label class=\"check\">\n              <input type=\"checkbox\" name=\"ativo\" {% if l.ativo %}checked{% endif %}>\n              Ativo\n            </label>\n\n            <label class=\"full\">Trocar ícone/logo\n              <input name=\"icone\" type=\"file\" accept=\"image/*\">\n              <span class=\"help\">Cliques: {{ l.cliques or 0 }}</span>\n            </label>\n\n            <div class=\"full\">\n              <button class=\"btn secondary small\" type=\"submit\">Salvar este botão</button>\n            </div>\n          </form>\n\n          <form method=\"post\" action=\"{{ url_for('card_link_excluir', link_id=l.id) }}\" onsubmit=\"return confirm('Excluir este botão do card?')\">\n            <button class=\"btn danger small\" type=\"submit\">Excluir</button>\n          </form>\n        </div>\n      {% else %}\n        <p class=\"help\">Nenhum botão cadastrado ainda.</p>\n      {% endfor %}</div>\n    </section>\n  </main>\n</body>\n</html>\n"
_CARD_PUBLIC = "<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n  <title>{{ card.card_nome or 'COOPEX Entregas' }}</title>\n  <meta name=\"description\" content=\"{{ card.card_bio or '' }}\">\n\n  <style>\n    :root{\n      --primary:{{ card.card_cor_primaria or '#0047B8' }};\n      --secondary:{{ card.card_cor_secundaria or '#FFFFFF' }};\n      --text:{{ card.card_cor_texto or '#FFFFFF' }};\n      --btn:{{ card.card_cor_botao or '#FFFFFF' }};\n      --btnText:{{ card.card_cor_texto_botao or '#0047B8' }};\n    }\n\n    *{box-sizing:border-box}\n\n    html,body{\n      min-height:100%;\n      margin:0;\n      font-family:Arial,Helvetica,sans-serif;\n    }\n\n    body{\n      background:var(--primary);\n      color:var(--text);\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      padding:16px;\n    }\n\n    .page{\n      width:min(430px,100%);\n      min-height:760px;\n      position:relative;\n      overflow:hidden;\n      border-radius:30px;\n      padding:28px 24px 24px;\n      background:linear-gradient(145deg,var(--primary),#002b72);\n      box-shadow:0 25px 70px rgba(0,0,0,.28);\n    }\n\n    .page::before{\n      content:\"\";\n      position:absolute;\n      inset:-25% -35% auto auto;\n      width:90%;\n      height:52%;\n      background:var(--secondary);\n      border-radius:0 0 0 80%;\n      opacity:.98;\n      transform:rotate(-8deg);\n    }\n\n    .page::after{\n      content:\"\";\n      position:absolute;\n      left:-35%;\n      bottom:-26%;\n      width:105%;\n      height:55%;\n      background:var(--secondary);\n      border-radius:0 90% 0 0;\n      opacity:.98;\n      transform:rotate(-7deg);\n    }\n\n    {% if card.card_estilo == 'limpo' %}\n    .page{\n      background:linear-gradient(180deg,var(--primary),#033b93);\n    }\n\n    .page::before,\n    .page::after{\n      opacity:.18;\n    }\n    {% endif %}\n\n    {% if card.card_estilo == 'vidro' %}\n    .page{\n      background:radial-gradient(circle at top,var(--secondary),transparent 28%),linear-gradient(145deg,var(--primary),#00245f);\n    }\n\n    .page::before,\n    .page::after{\n      filter:blur(1px);\n      opacity:.3;\n    }\n    {% endif %}\n\n    {% if card.card_fundo_imagem %}\n    .page{\n      background-image:linear-gradient(rgba(0,36,95,.72),rgba(0,36,95,.84)),url('{{ arquivo_url(card.card_fundo_imagem) }}');\n      background-size:cover;\n      background-position:center;\n    }\n    {% endif %}\n\n    .content{\n      position:relative;\n      z-index:2;\n      text-align:center;\n      min-height:700px;\n      display:flex;\n      flex-direction:column;\n    }\n\n    .top-logo{\n      height:54px;\n      margin-bottom:10px;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n    }\n\n    .top-logo img{\n      max-height:54px;\n      max-width:170px;\n      object-fit:contain;\n      filter:drop-shadow(0 8px 18px rgba(0,0,0,.25));\n    }\n\n    .avatar-wrap{\n      width:118px;\n      height:118px;\n      margin:8px auto 14px;\n      border-radius:50%;\n      padding:5px;\n      background:linear-gradient(135deg,var(--secondary),rgba(255,255,255,.5));\n      box-shadow:0 12px 26px rgba(0,0,0,.22);\n    }\n\n    .avatar{\n      width:100%;\n      height:100%;\n      border-radius:50%;\n      overflow:hidden;\n      background:rgba(255,255,255,.2);\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      color:var(--btnText);\n      font-size:42px;\n      font-weight:900;\n    }\n\n    .avatar img{\n      width:100%;\n      height:100%;\n      object-fit:cover;\n    }\n\n    .name{\n      font-family:Georgia,'Times New Roman',serif;\n      font-size:32px;\n      line-height:1.08;\n      margin:0;\n      text-shadow:0 3px 12px rgba(0,0,0,.24);\n    }\n\n    .desc{\n      margin:7px 0 0;\n      font-size:14px;\n      font-weight:700;\n      opacity:.92;\n    }\n\n    .bio{\n      margin:12px auto 8px;\n      max-width:330px;\n      font-size:14px;\n      line-height:1.45;\n      opacity:.95;\n    }\n\n    .location{\n      display:inline-flex;\n      align-items:center;\n      justify-content:center;\n      gap:7px;\n      margin:4px auto 18px;\n      padding:8px 13px;\n      border-radius:999px;\n      background:rgba(255,255,255,.14);\n      border:1px solid rgba(255,255,255,.25);\n      color:var(--text);\n      text-decoration:none;\n      font-size:13px;\n      font-weight:800;\n      backdrop-filter:blur(8px);\n    }\n\n    .links{\n      display:flex;\n      flex-direction:column;\n      gap:13px;\n      margin-top:4px;\n    }\n\n    .link-btn{\n      min-height:54px;\n      border-radius:999px;\n      background:linear-gradient(135deg,var(--btn),rgba(255,255,255,.88));\n      color:var(--btnText);\n      text-decoration:none;\n      display:grid;\n      grid-template-columns:46px 1fr 28px;\n      align-items:center;\n      padding:8px 14px;\n      box-shadow:0 12px 28px rgba(0,0,0,.20);\n      font-weight:900;\n      border:1px solid rgba(255,255,255,.45);\n      transition:.18s transform,.18s box-shadow;\n    }\n\n    .link-btn:active{\n      transform:scale(.98);\n    }\n\n    .link-icon{\n      width:38px;\n      height:38px;\n      border-radius:50%;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      background:rgba(0,71,184,.12);\n      overflow:hidden;\n      color:var(--btnText);\n      font-size:18px;\n      font-weight:900;\n    }\n\n    .link-icon img{\n      width:100%;\n      height:100%;\n      object-fit:cover;\n    }\n\n    .link-main{\n      text-align:left;\n      line-height:1.12;\n    }\n\n    .link-title{\n      display:block;\n      font-size:16px;\n    }\n\n    .link-sub{\n      display:block;\n      font-size:11px;\n      margin-top:3px;\n      opacity:.72;\n    }\n\n    .video-box{\n      margin:16px 0 0;\n      border-radius:20px;\n      overflow:hidden;\n      background:#000;\n      box-shadow:0 12px 30px rgba(0,0,0,.24);\n    }\n\n    .video-box video{\n      width:100%;\n      display:block;\n      max-height:260px;\n    }\n\n    .footer{\n      margin-top:auto;\n      padding-top:18px;\n      font-size:12px;\n      opacity:.78;\n    }\n\n    .badge{\n      position:absolute;\n      right:16px;\n      bottom:16px;\n      z-index:3;\n      width:34px;\n      height:34px;\n      border-radius:50%;\n      background:var(--secondary);\n      color:var(--btnText);\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      font-size:17px;\n      box-shadow:0 8px 18px rgba(0,0,0,.2);\n    }\n\n    @media(max-width:480px){\n      body{\n        padding:0;\n      }\n\n      .page{\n        border-radius:0;\n        width:100%;\n        min-height:100svh;\n        padding-top:30px;\n      }\n\n      .content{\n        min-height:calc(100svh - 54px);\n      }\n\n      .name{\n        font-size:29px;\n      }\n    }\n  </style>\n<style>\nbody{background:radial-gradient(ellipse at 15% 0%,#78d2ff,transparent 55%),linear-gradient(145deg,var(--primary),#062450)!important}\n.page{width:100%!important;min-height:100dvh!important;padding:clamp(16px,4vw,40px)!important;border-radius:0!important}\n.content{width:100%;max-width:1100px;margin:auto;min-height:calc(100dvh - 80px)!important}\n.name{font-family:system-ui,sans-serif!important;font-weight:850!important}.avatar-wrap{width:{{ card.card_avatar_tamanho|int }}px!important;height:{{ card.card_avatar_tamanho|int }}px!important}\n.links{display:grid!important;grid-template-columns:repeat({{ card.card_colunas|int }},minmax(0,1fr))!important;gap:14px!important}\n.link-btn{min-height:{{ card.card_altura_botao|int }}px!important;border-radius:{{ card.card_raio|int }}px!important;background:linear-gradient(138deg,color-mix(in srgb,var(--btn) {{ card.card_intensidade_vidro|int }}%,transparent),color-mix(in srgb,var(--btn) 78%,var(--primary)))!important;border:1.6px solid #fff!important;box-shadow:0 11px 23px #001b5355,inset 0 3px 4px #ffffffad,inset 0 -3px 5px #145a9f35!important;backdrop-filter:blur(12px)}\n.link-icon{border:1px solid #ffffffa0;border-radius:12px!important;box-shadow:inset 0 1px 4px #ffffff90}\n@media(max-width:680px){.links{grid-template-columns:minmax(0,1fr)!important}}\n</style></head>\n\n<body>\n  <main class=\"page\">\n    <section class=\"content\">\n\n      {% if card.card_logo and card.card_mostrar_logo == '1' %}\n        <div class=\"top-logo\">\n          <img src=\"{{ arquivo_url(card.card_logo) }}\" alt=\"Logo\">\n        </div>\n      {% endif %}\n\n      {% if card.card_mostrar_avatar == \"1\" %}<div class=\"avatar-wrap\">\n        <div class=\"avatar\">\n          {% if card.card_foto %}\n            <img src=\"{{ arquivo_url(card.card_foto) }}\" alt=\"{{ card.card_nome }}\">\n          {% else %}\n            {{ (card.card_nome or 'C')[:1] }}\n          {% endif %}\n        </div>\n      </div>\n\n      {% endif %}<h1 class=\"name\">{{ card.card_nome }}</h1>\n\n      {% if card.card_descricao %}\n        <p class=\"desc\">{{ card.card_descricao }}</p>\n      {% endif %}\n\n      {% if card.card_bio %}\n        <p class=\"bio\">{{ card.card_bio }}</p>\n      {% endif %}\n\n      {% if card.card_localizacao and card.card_mostrar_localizacao == '1' %}\n        <a class=\"location\" href=\"{{ card.card_mapa_link or '#' }}\" target=\"_blank\" rel=\"noopener\">\n          📍 {{ card.card_localizacao }}\n        </a>\n      {% endif %}\n\n      <div class=\"links\">\n        {% for l in links|sort(attribute='ordem') %}\n          {% if l.ativo %}\n            <a class=\"link-btn\" href=\"{{ url_for('card_link_ir', link_id=l.id) }}\" target=\"_blank\" rel=\"noopener\">\n              <span class=\"link-icon\">\n                {% if l.icone %}\n                  <img src=\"{{ arquivo_url(l.icone) }}\" alt=\"{{ l.titulo }}\">\n                {% else %}\n                  ↗\n                {% endif %}\n              </span>\n\n              <span class=\"link-main\">\n                <span class=\"link-title\">{{ l.titulo }}</span>\n                {% if l.subtitulo %}\n                  <span class=\"link-sub\">{{ l.subtitulo }}</span>\n                {% endif %}\n              </span>\n\n              <span>›</span>\n            </a>\n          {% endif %}\n        {% endfor %}\n      </div>\n\n      {% if card.card_mostrar_video == '1' and card.card_video %}\n        <div class=\"video-box\">\n          <video controls playsinline preload=\"metadata\" src=\"{{ arquivo_url(card.card_video) }}\"></video>\n        </div>\n      {% endif %}\n\n      {% if card.card_mostrar_rodape == \"1\" %}<div class=\"footer\">\n      {{ card.card_rodape or card.card_nome }} • <span class=\"ano-atual\"></span>\n    </div>\n\n    {% endif %}<script>\n      document.querySelectorAll(\".ano-atual\").forEach(function(el) {\n        el.textContent = new Date().getFullYear();\n      });\n    </script>\n    </section>\n\n  </main>\n</body>\n</html>\n"
# Reaplica componentes comuns que foram instalados nas versões anteriores.
_CARD_EDITOR = _CARD_EDITOR.replace("</head>", _FIN_NAV_HEAD + _SITE_FAVICON + "</head>",1)
_CARD_EDITOR = _site_re.sub(r"(<body\b[^>]*>)", lambda m:m.group(1)+_FIN_NAV_BODY,_CARD_EDITOR,count=1)
TEMPLATES["admin_card.html"] = _CARD_EDITOR
TEMPLATES["instagram_card.html"] = _CARD_PUBLIC.replace("</head>", _SITE_PUBLIC_GLASS + "<style>\nbody{background:radial-gradient(ellipse at 15% 0%,#78d2ff,transparent 55%),linear-gradient(145deg,var(--primary),#062450)!important}\n.page{width:100%!important;min-height:100dvh!important;padding:clamp(16px,4vw,40px)!important;border-radius:0!important}\n.content{width:100%;max-width:1100px;margin:auto;min-height:calc(100dvh - 80px)!important}\n.name{font-family:system-ui,sans-serif!important;font-weight:850!important}.avatar-wrap{width:{{ card.card_avatar_tamanho|int }}px!important;height:{{ card.card_avatar_tamanho|int }}px!important}\n.links{display:grid!important;grid-template-columns:repeat({{ card.card_colunas|int }},minmax(0,1fr))!important;gap:14px!important}\n.link-btn{min-height:{{ card.card_altura_botao|int }}px!important;border-radius:{{ card.card_raio|int }}px!important;background:linear-gradient(138deg,color-mix(in srgb,var(--btn) {{ card.card_intensidade_vidro|int }}%,transparent),color-mix(in srgb,var(--btn) 78%,var(--primary)))!important;border:1.6px solid #fff!important;box-shadow:0 11px 23px #001b5355,inset 0 3px 4px #ffffffad,inset 0 -3px 5px #145a9f35!important;backdrop-filter:blur(12px)}\n.link-icon{border:1px solid #ffffffa0;border-radius:12px!important;box-shadow:inset 0 1px 4px #ffffff90}\n@media(max-width:680px){.links{grid-template-columns:minmax(0,1fr)!important}}\n</style>" + _SITE_FAVICON + "</head>",1)

# A navegação administrativa já está no menu compartilhado: remover faixa redundante.
TEMPLATES["admin_dashboard.html"] = _site_re.sub(r'<header\b[^>]*class="admin-top"[^>]*>.*?</header>', '', TEMPLATES["admin_dashboard.html"], count=1, flags=_site_re.S)

# Acabamento premium mobile-first, preserva ícones e conteúdo cadastrados.
TEMPLATES["instagram_card.html"] = TEMPLATES["instagram_card.html"].replace("</head>", "<style id=\"coopex-card-crystal\">\nhtml body{background:#09284d!important;padding:0!important}\nhtml body .page{background:radial-gradient(ellipse at 12% 0%,#98d4f7 0%,transparent 42%),radial-gradient(ellipse at 100% 36%,#377fb6 0%,transparent 48%),linear-gradient(155deg,#245d92 0%,#123b69 48%,#081f3d 100%)!important;min-height:100svh!important;width:100%!important;padding:26px 18px 32px!important;isolation:isolate}\nhtml body .page:before{inset:0!important;width:100%!important;height:100%!important;border-radius:0!important;transform:none!important;opacity:1!important;background:linear-gradient(125deg,transparent 20%,rgba(213,241,255,.14) 44%,transparent 64%)!important;filter:none!important;pointer-events:none}\nhtml body .page:after{display:none!important}\nhtml body .content{max-width:420px!important;margin:auto!important;gap:0!important}\nhtml body .name{font-size:clamp(25px,7vw,32px)!important;letter-spacing:-.7px!important;font-weight:750!important;text-shadow:0 2px 12px #0a244750!important;color:#fff!important}\nhtml body .desc,html body .bio{color:#e5f3ff!important;font-size:14px!important;line-height:1.5!important}\nhtml body .avatar-wrap{background:linear-gradient(145deg,#ffffff70,#c1eaff20)!important;border:1px solid #e8f7ff99!important;box-shadow:0 12px 30px #031b4740,inset 0 1px 2px #fff9!important;backdrop-filter:blur(18px)!important}\nhtml body .location{background:#c7e8ff20!important;border:1px solid #d8eeff50!important;color:#f0f8ff!important;box-shadow:inset 0 1px 1px #fff4,0 5px 12px #00193420!important}\nhtml body .links{display:grid!important;grid-template-columns:minmax(0,1fr)!important;gap:12px!important}\nhtml body .link-btn{position:relative!important;overflow:hidden!important;min-height:72px!important;border-radius:21px!important;padding:10px 13px!important;grid-template-columns:48px minmax(0,1fr) 18px!important;gap:10px!important;background:linear-gradient(145deg,rgba(235,249,255,.32),rgba(157,205,239,.14) 52%,rgba(207,235,255,.24))!important;color:#f5fbff!important;border:1px solid rgba(222,242,255,.55)!important;box-shadow:0 9px 23px #00172e40,inset 0 1px 1px #ffffff80,inset 0 -1px 2px #b8ddfa25!important;backdrop-filter:blur(18px) saturate(125%)!important;-webkit-backdrop-filter:blur(18px) saturate(125%)!important;text-shadow:none!important}\nhtml body .link-btn:before{content:\"\";position:absolute;inset:0;pointer-events:none;background:linear-gradient(112deg,#ffffff1c,transparent 44%);border-radius:inherit}\nhtml body .link-icon{width:44px!important;height:44px!important;border-radius:13px!important;background:linear-gradient(145deg,#f0f9ff60,#b5e0ff16)!important;border:1px solid #d9f0ff66!important;box-shadow:inset 0 1px 1px #fff7,0 3px 9px #001d492a!important;color:#fff!important}\nhtml body .link-icon img{object-fit:contain!important;padding:3px!important}\nhtml body .link-title{font-size:16px!important;font-weight:750!important;letter-spacing:-.15px!important}\nhtml body .link-sub{color:#d5e9fb!important;font-size:12px!important;font-weight:500!important;opacity:1!important;line-height:1.3!important}\nhtml body .footer{color:#c1d7ed!important}\n</style>" + "</head>", 1)

# Compact mobile viewport with layered refractive glass relief; never clip extra links or video.
TEMPLATES["instagram_card.html"] = TEMPLATES["instagram_card.html"].replace("</head>", "<style id=\"card-liquid-depth\">\nhtml body .page{padding:clamp(9px,1.8svh,17px) 15px!important;min-height:100svh!important;overflow:visible!important}\nhtml body .content{min-height:calc(100svh - clamp(18px,3.6svh,34px))!important;max-width:420px!important;justify-content:center!important}\nhtml body .top-logo{height:clamp(25px,4.8svh,40px)!important;margin:0 auto 4px!important}\nhtml body .top-logo img{max-height:100%!important;max-width:130px!important}\nhtml body .avatar-wrap{width:clamp(62px,11svh,96px)!important;height:clamp(62px,11svh,96px)!important;margin:4px auto 7px!important;padding:4px!important;background:linear-gradient(150deg,#ffffffb0,#b6dfff25 45%,#81b5e945 65%,#e6f7ffad)!important;border:1px solid #f3fbffb0!important;box-shadow:inset 0 3px 3px #ffffffbc,inset 0 -4px 5px #03396e65,0 6px 15px #001b4055!important}\nhtml body .name{font-size:clamp(21px,3.6svh,28px)!important;line-height:1.1!important;margin:0!important}\nhtml body .desc{font-size:clamp(11px,1.75svh,13px)!important;margin:3px 0!important;line-height:1.2!important}\nhtml body .bio{font-size:clamp(11px,1.7svh,13px)!important;line-height:1.3!important;margin:5px auto!important;max-width:350px!important}\nhtml body .location{font-size:11px!important;padding:5px 10px!important;margin:4px auto 9px!important;min-height:25px!important}\nhtml body .links{gap:clamp(5px,1svh,9px)!important;margin:0!important}\nhtml body .link-btn{min-height:clamp(43px,7.3svh,60px)!important;padding:5px 11px!important;border-radius:17px!important;grid-template-columns:36px minmax(0,1fr) 14px!important;gap:9px!important;background:linear-gradient(180deg,rgba(238,250,255,.37),rgba(177,221,255,.13) 28%,rgba(100,173,230,.18) 73%,rgba(207,238,255,.30))!important;border:1px solid #dcf4ff99!important;box-shadow:inset 0 2px 2px #ffffffbf,inset 2px 0 3px #e1f6ff55,inset -2px 0 4px #07345d45,inset 0 -3px 3px #041e4d65,0 5px 0 #071e3d33,0 8px 13px #031a3650!important;backdrop-filter:blur(16px) saturate(145%)!important}\nhtml body .link-btn:before{inset:2px 5px auto!important;height:40%!important;border-radius:14px 14px 40% 40%!important;background:linear-gradient(180deg,#ffffff40,transparent)!important}\nhtml body .link-icon{width:35px!important;height:35px!important;border-radius:11px!important;background:linear-gradient(145deg,#effaff90,#87bce952 50%,#d4efff80)!important;border:1px solid #ffffff88!important;box-shadow:inset 0 2px 2px #ffffffb0,inset 0 -3px 3px #123d7355,0 3px 5px #00172e66!important}\nhtml body .link-title{font-size:clamp(13px,2.2svh,16px)!important;line-height:1.1!important}\nhtml body .link-sub{font-size:clamp(10px,1.5svh,11px)!important;line-height:1.15!important;margin-top:2px!important}\nhtml body .footer{margin:0!important;padding-top:clamp(6px,1.3svh,12px)!important;font-size:10px!important}\nhtml body .link-btn:active{transform:translateY(2px)!important;box-shadow:inset 0 2px 5px #00172e55!important}\n@media(max-height:650px){html body .page{padding:7px 12px!important}html body .avatar-wrap{width:58px!important;height:58px!important}html body .top-logo{height:25px!important}html body .links{gap:5px!important}html body .link-btn{min-height:43px!important}html body .bio{margin:3px auto!important}html body .location{margin-bottom:6px!important}}\n</style>" + "</head>", 1)

# Ensure the entire SomosCoop glass badge remains an interactive external link.
TEMPLATES["index.html"] = TEMPLATES["index.html"].replace("</head>", """<style>
html body .topo .container.nav a.somos-wrap{pointer-events:auto!important;cursor:pointer!important;position:relative!important;z-index:35!important;text-decoration:none!important}
html body .topo a.somos-wrap img{pointer-events:none!important}
html body a[href="https://www.somos.coop.br/"]{pointer-events:auto!important;cursor:pointer!important}
</style></head>""", 1)

# Preserve the administrator's uploaded background over the preset glass palette.
TEMPLATES["instagram_card.html"] = TEMPLATES["instagram_card.html"].replace("</head>", """{% if card.card_fundo_imagem %}<style id="card-custom-background">
html body .page{background:linear-gradient(180deg,rgba(5,22,48,.12),rgba(5,22,48,.25)),url('{{ arquivo_url(card.card_fundo_imagem) }}') center center / cover no-repeat!important}
html body .page:before{background:linear-gradient(125deg,transparent 20%,rgba(213,241,255,.07) 44%,transparent 64%)!important}
</style>{% endif %}</head>""",1)

# Responsive public home: preserve content and glass relief without clipping.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</head>', "\n<style id=\"coopex-fit-cards\">\nbody.prism.luminous #inicio .hero-copy{box-sizing:border-box!important;height:auto!important;min-height:0!important}\nbody.prism.luminous #inicio .selo-utilidade-box{flex-shrink:0!important;height:auto!important;min-height:0!important}\nbody.prism.luminous #inicio .selo-utilidade-box p{overflow:visible!important;white-space:normal!important;line-height:1.25!important}\nbody.prism.luminous #inicio .home-partners{overflow:visible!important}\nbody.luminous #inicio .partner-loop-shell{padding:0 42px!important;min-width:0!important}\nbody.luminous #inicio .loop-prev{left:0!important}\nbody.luminous #inicio .loop-next{right:0!important}\nbody.luminous #inicio .home-partner-track{padding:8px 5px 10px!important;box-sizing:border-box!important}\nbody.prism.luminous #inicio .home-partner{height:auto!important;min-height:90px!important;flex:0 0 clamp(112px,8vw,150px)!important;width:clamp(112px,8vw,150px)!important;padding:6px!important;box-sizing:border-box!important;justify-content:center!important;overflow:visible!important}\nbody.prism.luminous #inicio .home-partner img{height:42px!important;max-width:100%!important;object-fit:contain!important;flex-shrink:0!important}\nbody.prism.luminous #inicio .home-partner span{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;display:block!important;line-height:1.15!important;overflow-wrap:anywhere!important}\n@media(min-width:1050px) and (min-height:650px){\nbody.prism.luminous{height:auto!important;min-height:100dvh!important;overflow-y:auto!important}\nbody.prism.luminous main{overflow:visible!important;min-height:0!important}\nbody.prism.luminous main>#inicio.active{grid-template-rows:auto auto auto!important;overflow:visible!important;flex:0 0 auto!important}\nbody.prism.luminous #inicio .hero{height:auto!important;min-height:0!important}\nbody.prism.luminous #inicio .hero-container{height:auto!important}\nbody.prism.luminous #inicio .hero-banner{height:auto!important;min-height:clamp(370px,46vh,520px)!important;display:flex!important;align-items:center!important}\nbody.prism.luminous #inicio .hero-copy{position:relative!important;inset:auto!important;padding:18px clamp(20px,2.5vw,40px)!important;flex-shrink:0!important}\nbody.prism.luminous #inicio .hero-copy h1{font-size:clamp(26px,min(2.65vw,4.9vh),43px)!important}\nbody.prism.luminous #inicio .hero-copy>p{font-size:clamp(13px,1.7vh,16px)!important}\nbody.prism.luminous #inicio .reviews-title,body.prism.luminous #inicio .review-card{height:auto!important;min-height:105px!important;overflow:visible!important}\nbody.prism.luminous #inicio .review-card p{-webkit-line-clamp:unset!important;display:block!important;overflow:visible!important}\n}\n@media(max-width:680px){body.luminous #inicio .partner-loop-shell{padding:0 30px!important}body.luminous #inicio .loop-arrow{width:28px!important;height:28px!important;font-size:23px!important}}\n</style>" + '</head>', 1)


# Final public-home layout: compact desktop, accessible mobile, no footer brand duplication.
_home = TEMPLATES["index.html"]
_home = _site_re.sub(r'<img class="footer-logo-coopex"[^>]*>', '', _home, count=1)
_home = _home.replace('PRIVACIDADE E SEGURANÇA', 'Política de Privacidade e Segurança', 1)
_home = _site_re.sub(r'<span class="google-pill"><strong>G</strong> Avaliações no Google</span>\s*<h2>O que os clientes dizem</h2>\s*<p>.*?</p>', '''<span class="google-pill"><strong>G</strong> Avaliações no Google</span>
          <a class="google-rating" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener" aria-label="Última nota conhecida: 4,7 de 5. Consulte o Google para a nota atual."><b>4,7</b><span class="rating-stars" aria-hidden="true">★★★★★</span></a>
          <small class="rating-note">Última nota conhecida · 25/11/2026</small>
          <a class="google-source" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener">Ver avaliações no Google ↗</a>''', _home, count=1, flags=_site_re.S)
_home = _home.replace('</body>', '''<style id="coopex-home-final">
body.prism.luminous .footer-logos{display:none!important}
body.prism.luminous .footer-royal-grid{grid-template-columns:minmax(0,1fr) auto!important;gap:8px!important}
body.prism.luminous a.footer-policy{color:#0645bd!important;text-decoration:underline!important;text-underline-offset:3px;font-weight:800!important;opacity:1!important}
body.prism.luminous #inicio .review-top :is(.avatar-google,.avatar-google-img){width:36px!important;height:36px!important;min-width:36px!important;max-width:36px!important;aspect-ratio:1!important;border-radius:50%!important;object-fit:cover!important;padding:0!important;flex:0 0 36px!important;overflow:hidden!important}
body.prism.luminous #inicio .google-rating{display:flex;align-items:center;gap:8px;text-decoration:none!important;color:#071653!important;line-height:1.05;margin:4px 0}
body.prism.luminous #inicio .google-rating b{font-size:32px;font-weight:850;letter-spacing:-1px}
body.prism.luminous #inicio .rating-stars{font-size:17px;letter-spacing:1px;color:#9b6100}
body.prism.luminous #inicio .rating-note{display:block;font-size:10px;color:#314b70;line-height:1.2}
body.prism.luminous #inicio .reviews-title .google-source{display:inline-block;font-size:11px;text-decoration:underline;margin-top:5px}
@media(min-width:1050px) and (min-height:650px){
body.prism.luminous:has(#inicio.active){display:flex!important;flex-direction:column!important;height:auto!important;min-height:100dvh!important;overflow-y:auto!important}
body.prism.luminous:has(#inicio.active) .topo{flex:none!important;padding:3px 0 6px!important}
body.prism.luminous:has(#inicio.active) .topo .container.nav{min-height:54px!important;padding:3px 12px!important}
body.prism.luminous:has(#inicio.active) .topo .brand .coopex-brand-official{max-height:48px!important}
body.prism.luminous:has(#inicio.active) .topo .somos-wrap{height:42px!important}
body.prism.luminous:has(#inicio.active) main{flex:1 0 auto!important;display:flex!important;flex-direction:column!important;min-height:0!important;overflow:visible!important}
body.prism.luminous main>#inicio.active{display:grid!important;flex:1 0 auto!important;grid-template-rows:minmax(min-content,1fr) auto auto!important;gap:7px!important;overflow:visible!important;padding:0!important;margin:0!important}
body.prism.luminous #inicio .hero{padding:0!important;min-height:0!important;height:auto!important}
body.prism.luminous #inicio .hero-container{height:100%!important;min-height:0!important}
body.prism.luminous #inicio .hero-banner{height:100%!important;min-height:0!important;align-items:stretch!important}
body.prism.luminous #inicio .hero-copy{height:auto!important;min-height:0!important;position:relative!important;padding:clamp(9px,1.5vh,18px) clamp(15px,1.9vw,30px)!important;width:41%!important;justify-content:center!important;gap:0!important}
body.prism.luminous #inicio .hero-copy .tag{font-size:11px!important;padding:4px 8px!important;margin:0!important;line-height:1.15!important}
body.prism.luminous #inicio .hero-copy h1{font-size:clamp(23px,min(2.55vw,4.1vh),42px)!important;line-height:1.04!important;margin:6px 0!important}
body.prism.luminous #inicio .hero-copy>p{font-size:clamp(12px,1.65vh,15px)!important;line-height:1.25!important;margin:0 0 7px!important}
body.prism.luminous #inicio .actions{gap:7px!important;margin:0!important}
body.prism.luminous #inicio .actions .btn{min-height:32px!important;padding:5px 7px!important;font-size:12px!important;line-height:1.15!important}
body.prism.luminous #inicio .selo-utilidade-box{margin:7px 0 0!important;padding:6px 9px!important;gap:8px!important;min-height:0!important}
body.prism.luminous #inicio .selo-utilidade-box img{height:38px!important;width:38px!important;flex:none!important}
body.prism.luminous #inicio .selo-utilidade-box strong{font-size:13px!important;line-height:1.15!important}
body.prism.luminous #inicio .selo-utilidade-box p{font-size:12px!important;line-height:1.2!important;margin:2px 0 0!important;display:block!important;overflow:visible!important}
body.prism.luminous #inicio .home-reviews{padding:0!important;margin:0!important}
body.prism.luminous #inicio .reviews-grid{grid-template-columns:minmax(170px,.8fr) minmax(0,3fr)!important;gap:8px!important}
body.prism.luminous #inicio .reviews-cards{gap:8px!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}
body.prism.luminous #inicio :is(.reviews-title,.review-card){height:auto!important;min-height:104px!important;padding:8px 10px!important;overflow:visible!important;border-radius:18px!important}
body.prism.luminous #inicio .review-top{gap:7px!important;margin:0!important;min-width:0!important}
body.prism.luminous #inicio .review-top strong{font-size:12px!important;line-height:1.15!important}
body.prism.luminous #inicio .review-top small{font-size:10px!important;line-height:1.1!important}
body.prism.luminous #inicio .review-card .stars{font-size:13px!important;line-height:1!important;margin:3px 0!important}
body.prism.luminous #inicio .review-card p{font-size:12px!important;line-height:1.25!important;margin:3px 0!important;display:-webkit-box!important;-webkit-box-orient:vertical!important;-webkit-line-clamp:3!important;overflow:hidden!important}
body.prism.luminous #inicio .review-card:focus p,body.prism.luminous #inicio .review-card:hover p{-webkit-line-clamp:unset!important}
body.prism.luminous #inicio .review-date{font-size:10px!important;line-height:1.1!important}
body.prism.luminous #inicio .home-partners{margin:0 auto!important;padding:5px 13px!important}
body.prism.luminous #inicio .partners-heading{margin:0 0 3px!important;gap:8px!important}
body.prism.luminous #inicio .partners-heading h2{font-size:17px!important;line-height:1.15!important;margin:0!important}
body.prism.luminous #inicio .eyebrow{font-size:9px!important;line-height:1!important}
body.prism.luminous #inicio .see-partners{padding:4px 10px!important;min-height:26px!important;font-size:11px!important}
body.prism.luminous #inicio .home-partner-track{padding:3px 3px 5px!important}
body.prism.luminous #inicio .home-partner{min-height:65px!important;height:auto!important;aspect-ratio:auto!important;padding:4px!important;gap:2px!important}
body.prism.luminous #inicio .home-partner img{height:35px!important;width:100%!important}
body.prism.luminous #inicio .home-partner span{font-size:10px!important;line-height:1.1!important}
body.prism.luminous .footer-royal{flex:none!important;padding:5px 0!important}
body.prism.luminous .footer-royal-grid{min-height:34px!important;padding:3px 12px!important}
body.prism.luminous .footer-end .floating-delivery{min-height:30px!important;padding:4px 10px!important}
}
@media(max-width:1049px){body.prism.luminous .footer-royal-grid{grid-template-columns:1fr!important}body.prism.luminous .footer-policy{justify-self:center!important}body.prism.luminous .footer-end{grid-column:1!important;justify-content:center!important}}
</style></body>''', 1)
TEMPLATES["index.html"] = _home


# Consistent full-width public layout: same gutters for every tab.
TEMPLATES["index.html"] = TEMPLATES["index.html"].replace("</body>", """<style id="coopex-full-width">
body.prism.luminous{--site-gutter:clamp(10px,1.2vw,22px)}
body.prism.luminous main{width:100%!important;max-width:none!important;margin:0!important;padding:0!important}
body.prism.luminous main>.page-section{width:100%!important;max-width:none!important;margin-inline:0!important;box-sizing:border-box}
body.prism.luminous main .container,body.prism.luminous .footer-royal-grid,body.prism.luminous .topo .container.nav,body.prism.luminous #sobre .info-grid-site,body.prism.luminous #inicio .home-partners{width:calc(100% - 2 * var(--site-gutter))!important;max-width:none!important;margin-inline:auto!important;box-sizing:border-box}
body.prism.luminous main .container .container,body.prism.luminous main .container .info-grid-site{width:100%!important}
body.prism.luminous #servicos .seo-service-links{width:calc(100% - 2 * var(--site-gutter))!important;max-width:none!important;margin:8px auto!important;padding:10px 14px!important;box-sizing:border-box;border:1px solid #ffffffc9;border-radius:20px;background:var(--glass);box-shadow:var(--edge);gap:6px!important;flex-shrink:0}
body.prism.luminous #servicos .seo-service-links a{flex:1 1 180px;text-align:center;font-size:12px;text-decoration:none;border:1px solid #ffffffa0;background:#e4f1ffb0!important;padding:5px 8px!important}
@media(min-width:1050px){
body.prism.luminous main>.page-section:not(#inicio)>.secao{padding:8px 0!important}
body.prism.luminous #servicos .secao{display:flex!important;align-items:stretch!important;flex:1 1 auto!important}
body.prism.luminous #servicos .secao>.container{display:flex!important;flex-direction:column;gap:12px;min-height:0}
body.prism.luminous #servicos .center{margin:0 auto!important}
body.prism.luminous #servicos .center h2{font-size:clamp(28px,2.6vw,44px)!important;margin:6px 0!important}
body.prism.luminous #servicos .center p{margin:4px 0!important}
body.prism.luminous #servicos .cards{width:100%!important;max-width:none!important;flex:1 1 auto;gap:12px!important;margin:0!important;align-items:stretch!important}
body.prism.luminous #servicos .card{min-height:0!important;padding:clamp(14px,1.4vw,25px)!important}
body.prism.luminous #servicos .card-icon{width:56px!important;height:56px!important;margin-bottom:8px!important}
body.prism.luminous #servicos .service-intro{margin-bottom:8px!important}
body.prism.luminous #servicos .card ul{gap:3px!important}
body.prism.luminous #servicos .card li{padding-block:6px!important}
}
@media(max-width:680px){body.prism.luminous{--site-gutter:10px}}
</style></body>""", 1)


# Public customer access: direct navigation to the unified Financeiro/Supervisao site.
_customer_url = "https://www.financeiro.coopexentregas.com.br/cliente/"
_public = TEMPLATES["index.html"]
_customer_button = '<a class="tab-link customer-access" href="' + _customer_url + '"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21v-2a8 8 0 0 1 16 0v2"/></svg><span>Área do Cliente</span></a>'
# Scope insertion to the navigation; the brand logo also has data-page="inicio".
def _insert_customer_nav(m):
    nav = m.group(0)
    nav, count = _site_re.subn(r'(<a\b[^>]*data-page="inicio"[^>]*>.*?</a>)', lambda item: item.group(1) + _customer_button, nav, count=1, flags=_site_re.S)
    return nav
_public = _site_re.sub(r'<nav\b[^>]*id="mainNavigation"[^>]*>.*?</nav>', _insert_customer_nav, _public, count=1, flags=_site_re.S)
_public = _public.replace('onclick="abrirSolicitacao()"', 'onclick="window.location.assign(\'' + _customer_url + '\')"')
_public = _public.replace("</body>", """<style id="coopex-customer-access">
body.prism.luminous .topo .links a.customer-access{background:linear-gradient(155deg,#70d9ff,#1677ee 42%,#0829bc 90%)!important;color:#fff!important;border:1.5px solid #a4eaff!important;box-shadow:0 5px 13px #002eae66,inset 0 2px 3px #ffffff8c,inset 0 -3px 5px #002b9b55!important;font-weight:800!important;text-decoration:none!important}
body.prism.luminous .topo .links a.customer-access:hover{filter:brightness(1.09)}
@media(min-width:1180px){body.prism.luminous .topo .container.nav{grid-template-columns:minmax(140px,15%) minmax(76px,8%) minmax(0,1fr)!important;gap:clamp(5px,.8vw,14px)!important}body.prism.luminous .topo .links .tab-link{gap:5px!important;padding-inline:clamp(5px,.55vw,12px)!important;font-size:clamp(10px,.77vw,14px)!important;min-width:0!important}}
</style></body>""", 1)
TEMPLATES["index.html"] = _public


# External links must not be handled as internal page tabs.
_public = TEMPLATES["index.html"]
_public = _public.replace('class="tab-link customer-access"', 'class="customer-access"')
_public = _public.replace("</body>", """<style id="customer-direct-link">
body.prism.luminous .topo .links a.customer-access{display:flex!important;flex:1 1 auto;align-items:center;justify-content:center;gap:5px;min-height:clamp(38px,5.5vh,55px);padding:8px 12px!important;border-radius:999px!important;white-space:nowrap!important;cursor:pointer!important;pointer-events:auto!important;position:relative;z-index:2;font-size:clamp(11px,.8vw,14px)!important}
body.prism.luminous .topo .links a.customer-access svg{width:20px;height:20px;flex:none}
</style><script>
document.addEventListener('click',function(e){const link=e.target.closest('a.customer-access');if(!link)return;e.preventDefault();e.stopImmediatePropagation();window.location.href=link.href;},true);
</script></body>""",1)
TEMPLATES["index.html"] = _public


# Embedded customer portal: keep institutional navigation and footer visible.
_public = TEMPLATES["index.html"]
_public = _public.replace('onclick="window.location.assign(\'' + _customer_url + '\')"', 'onclick="abrirClienteIntegrado()"')
_public = _public.replace("window.location.href=link.href;", "abrirClienteIntegrado();")
_public = _public.replace("</main>", '''<section id="cliente-integrado" class="page-section customer-page" hidden aria-label="Área do Cliente">
<div class="customer-embed-shell"><iframe id="customer-embed-frame" title="Área do Cliente COOPEX — cadastro, login e pedidos" data-src="https://www.financeiro.coopexentregas.com.br/cliente/" allow="geolocation; clipboard-write" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
</section></main>''', 1)
_public = _public.replace("</body>", """<style id="customer-embedded-layout">
body.prism.luminous #cliente-integrado[hidden]{display:none!important}
body.prism.luminous.customer-embedded main>.page-section{display:none!important}
body.prism.luminous.customer-embedded{display:flex!important;flex-direction:column!important;min-height:100dvh!important;height:auto!important}
body.prism.luminous.customer-embedded main{flex:1 0 auto!important;display:flex!important;flex-direction:column!important;overflow:visible!important;min-height:0!important}
body.prism.luminous.customer-embedded #cliente-integrado{display:flex!important;flex:1 0 auto;flex-direction:column;width:100%;min-width:0;padding:8px var(--site-gutter,12px);box-sizing:border-box}
body.prism.luminous .customer-embed-shell{flex:1;min-width:0;border-radius:22px;overflow:hidden;border:1px solid #fff;background:var(--glass);box-shadow:var(--edge)}
body.prism.luminous #customer-embed-frame{display:block;width:100%;height:max(420px,calc(100dvh - 150px));border:0;background:transparent}
body.prism.luminous.customer-embedded .topo .links .tab-link.active{background:var(--glass)!important;color:#102d65!important;box-shadow:var(--edge)!important}
body.prism.luminous.customer-embedded .footer-royal{flex:none!important}
@media(max-width:680px){body.prism.luminous #customer-embed-frame{height:max(450px,calc(100dvh - 155px))}body.prism.luminous .customer-embed-shell{border-radius:14px}}
</style><script>
function abrirClienteIntegrado(){
 const section=document.getElementById('cliente-integrado'),frame=document.getElementById('customer-embed-frame');
 if(!section||!frame)return;
 if(document.body.classList.contains('customer-embedded'))return;
 if(!frame.getAttribute('src'))frame.src=frame.dataset.src;
 document.querySelectorAll('main > .page-section').forEach(p=>{if(p!==section){p.dataset.customerWasActive=p.classList.contains('active')?'1':'0';p.classList.remove('active');p.hidden=true;p.style.setProperty('display','none','important');}});
 section.hidden=false;section.classList.add('active');section.style.setProperty('display','flex','important');
 document.body.classList.add('customer-embedded');
 document.body.classList.remove('menu-open');
 const link=document.querySelector('a.customer-access');if(link)link.setAttribute('aria-current','page');
 window.scrollTo({top:0,left:0,behavior:'instant'});
 document.documentElement.scrollTop=0;document.body.scrollTop=0;
}
function fecharClienteIntegrado(){
 const section=document.getElementById('cliente-integrado');if(section){section.hidden=true;section.classList.remove('active');section.style.removeProperty('display');}
 document.querySelectorAll('main > .page-section[data-customer-was-active]').forEach(p=>{p.hidden=false;p.style.removeProperty('display');p.classList.toggle('active',p.dataset.customerWasActive==='1');delete p.dataset.customerWasActive;});
 document.body.classList.remove('customer-embedded');
 const link=document.querySelector('a.customer-access');if(link)link.removeAttribute('aria-current');
}
document.addEventListener('click',function(e){if(e.target.closest('#mainNavigation a[data-page]'))fecharClienteIntegrado();},true);
</script></body>""",1)
TEMPLATES["index.html"] = _public

# Desktop header: explicitly bound the icons and keep all seven pills inside the nav.
_public = TEMPLATES["index.html"]
_public = _public.replace("</body>", """<style id="customer-header-fixed">
body.prism.luminous #mainNavigation>a{box-sizing:border-box;min-width:0!important;white-space:nowrap!important}
body.prism.luminous #mainNavigation>a>svg{width:20px!important;height:20px!important;max-width:20px!important;max-height:20px!important;flex:0 0 20px!important;display:block!important}
body.prism.luminous #mainNavigation>a>span{min-width:0;line-height:1.15!important}
@media(min-width:1180px){
body.prism.luminous .topo .container.nav{grid-template-columns:minmax(100px,13%) minmax(75px,8%) minmax(0,1fr)!important;gap:8px!important;min-height:65px!important}
body.prism.luminous #mainNavigation{grid-column:3!important;grid-row:1!important;display:flex!important;flex-wrap:nowrap!important;gap:4px!important;min-width:0!important;width:100%!important}
body.prism.luminous #mainNavigation>a{display:flex!important;flex:1 1 auto!important;align-items:center!important;justify-content:center!important;gap:4px!important;padding:8px clamp(4px,.45vw,9px)!important;font-size:clamp(10px,.76vw,14px)!important;min-height:40px!important}
}
</style></body>""",1)
TEMPLATES["index.html"] = _public

# Customer tab is a single viewport workspace, not a section appended below home.
_public = TEMPLATES["index.html"]
_public = _public.replace("</body>", """<style id="customer-tab-viewport">
html:has(body.customer-embedded){height:100%;overflow:hidden!important}
body.prism.luminous.customer-embedded{height:100dvh!important;min-height:0!important;max-height:100dvh!important;overflow:hidden!important;display:flex!important;flex-direction:column!important}
body.prism.luminous.customer-embedded>.topo,body.prism.luminous.customer-embedded>.footer-royal{flex:0 0 auto!important;position:relative!important;inset:auto!important}
body.prism.luminous.customer-embedded>main{flex:1 1 0!important;min-height:0!important;height:auto!important;overflow:hidden!important;display:flex!important;flex-direction:column!important}
body.prism.luminous.customer-embedded>main>:not(#cliente-integrado){display:none!important}
body.prism.luminous.customer-embedded>main>#cliente-integrado.active{display:flex!important;flex:1 1 0!important;height:auto!important;min-height:0!important;overflow:hidden!important;padding:6px var(--site-gutter,12px)!important}
body.prism.luminous.customer-embedded .customer-embed-shell{display:flex!important;flex:1 1 0!important;min-height:0!important;overflow:hidden!important}
body.prism.luminous.customer-embedded #customer-embed-frame{flex:1 1 0!important;min-height:0!important;height:100%!important;width:100%!important}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Allocate real viewport space to the customer tab, including header/footer.
_public = TEMPLATES["index.html"]
_public = _public.replace("</body>", """<style id="customer-viewport-final">
html:has(body.customer-embedded),html:has(body.customer-embedded) body{margin:0!important;padding:0!important;overflow:hidden!important;height:100%!important;scroll-behavior:auto!important}
html body.prism.luminous.customer-embedded{display:grid!important;grid-template-rows:auto minmax(0,1fr) auto!important;grid-template-columns:minmax(0,1fr)!important;gap:0!important;box-sizing:border-box!important;width:100%!important;height:100dvh!important;min-height:0!important;max-height:100dvh!important;overflow:hidden!important}
html body.prism.luminous.customer-embedded>.topo,html body.prism.luminous.customer-embedded>.footer-royal{position:relative!important;inset:auto!important;width:100%!important;height:auto!important;min-height:0!important;margin:0!important;padding:4px 0!important;box-sizing:border-box!important}
html body.prism.luminous.customer-embedded>.topo .container.nav{min-height:0!important;margin-block:0!important}
html body.prism.luminous.customer-embedded>.footer-royal .footer-royal-grid{margin-block:0!important;min-height:0!important}
html body.prism.luminous.customer-embedded>main{display:block!important;position:relative!important;width:100%!important;height:100%!important;min-height:0!important;max-height:100%!important;overflow:hidden!important;margin:0!important;padding:0!important;box-sizing:border-box!important}
html body.prism.luminous.customer-embedded>main>#cliente-integrado.active{position:absolute!important;inset:0!important;display:block!important;width:100%!important;height:100%!important;min-height:0!important;max-height:100%!important;margin:0!important;padding:4px var(--site-gutter,12px)!important;box-sizing:border-box!important;overflow:hidden!important;animation:none!important}
html body.prism.luminous.customer-embedded .customer-embed-shell{display:block!important;position:relative!important;width:100%!important;height:100%!important;min-height:0!important;max-height:100%!important;margin:0!important;padding:0!important;box-sizing:border-box!important;overflow:hidden!important}
html body.prism.luminous.customer-embedded #customer-embed-frame{display:block!important;position:absolute!important;inset:0!important;width:100%!important;height:100%!important;min-height:0!important;max-height:100%!important;margin:0!important;padding:0!important;border:0!important}
@media(max-width:680px){html body.prism.luminous.customer-embedded>.footer-royal .footer-royal-grid{gap:3px!important;padding:3px 8px!important}html body.prism.luminous.customer-embedded>.footer-royal .footer-end{flex-direction:row!important;gap:5px!important}html body.prism.luminous.customer-embedded>.footer-royal .floating-delivery{width:auto!important;min-height:30px!important}}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Footer: icon-only delivery shortcut and bold copyright.
_public = TEMPLATES["index.html"]
_public = _site_re.sub(r'(<button\b[^>]*class="floating-delivery"[^>]*>\s*<span>.*?</span>)\s*<strong>Solicitar entrega</strong>', lambda m: m.group(1), _public, count=1, flags=_site_re.S)
_public = _public.replace('aria-label="Solicitar entrega">', 'aria-label="Solicitar entrega" title="Solicitar entrega">', 1)
_public = _public.replace("</body>", """<style id="coopex-footer-icon-only">
html body.prism.luminous .footer-royal .footer-copy{font-weight:800!important}
html body.prism.luminous .footer-royal .footer-end .floating-delivery{display:inline-flex!important;align-items:center!important;justify-content:center!important;flex:0 0 44px!important;width:44px!important;min-width:44px!important;max-width:44px!important;height:44px!important;min-height:44px!important;max-height:44px!important;padding:0!important;border-radius:50%!important}
html body.prism.luminous .footer-royal .footer-end .floating-delivery span{margin:0!important;display:grid!important;place-items:center!important;font-size:20px!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important}
html body.prism.luminous .footer-royal .footer-end .floating-delivery strong{display:none!important}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Remove the redundant footer delivery shortcut; preserve header and hero actions.
_public = TEMPLATES["index.html"]
_public = _site_re.sub(r'<button\b[^>]*class="floating-delivery"[^>]*>.*?</button>', '', _public, count=1, flags=_site_re.S)
_public = _public.replace("</body>", """<style id="coopex-footer-no-delivery">
html body.prism.luminous .footer-royal .floating-delivery{display:none!important}
html body.prism.luminous .footer-royal .footer-copy{font-weight:800!important}
html body.prism.luminous .footer-royal .footer-end{justify-content:flex-end!important}
@media(max-width:680px){html body.prism.luminous .footer-royal .footer-end{justify-content:center!important}}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Contact form and dedicated commercial WhatsApp.
_public = TEMPLATES["index.html"]
_public = _site_re.sub(r'<button\b[^>]*>Solicitar entrega agora</button>', '<a class="btn primary full" href="https://wa.me/5584981110706?text=Ol%C3%A1%2C%20gostaria%20de%20solicitar%20uma%20proposta%20comercial%20da%20COOPEX." target="_blank" rel="noopener noreferrer">Solicitar proposta comercial</a>', _public, count=1)
_contact_form = '''<form id="site-contact-form" class="contato-card contact-message" action="/contato/enviar" method="post">
<h3>Envie uma mensagem</h3>
<p>Elogios, reclamações, sugestões e dúvidas.</p>
<div class="contact-fields">
<label>Nome completo<input name="nome" required maxlength="120" autocomplete="name"></label>
<label>E-mail<input name="email" type="email" required maxlength="250" autocomplete="email"></label>
<label>Telefone / WhatsApp<input name="telefone" type="tel" maxlength="30" autocomplete="tel"></label>
<fieldset class="contact-topics contact-full"><legend>Qual o motivo do contato?</legend><div class="topic-options"><label><input type="radio" name="assunto" value="Elogio" required><span>☺ Elogio</span></label><label><input type="radio" name="assunto" value="Reclamação"><span>! Reclamação</span></label><label><input type="radio" name="assunto" value="Sugestão"><span>✦ Sugestão</span></label><label><input type="radio" name="assunto" value="Dúvida"><span>? Dúvida</span></label><label><input type="radio" name="assunto" value="Outros assuntos"><span>… Outros assuntos</span></label></div></fieldset>
<label class="contact-full">Mensagem<textarea name="mensagem" required minlength="5" maxlength="4000" rows="3"></textarea></label>
</div><div hidden aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"></div>
<button class="btn primary full" type="submit">Enviar mensagem</button>
<p id="site-contact-feedback" role="status" aria-live="polite"></p>
</form>'''
_public = _public.replace('<div class="mapa-card">', _contact_form+'<div class="mapa-card">', 1)
_public = _public.replace("</body>", """<style id="coopex-contact-message">
body.prism.luminous #contato .contact-message{padding:14px!important;min-width:0;display:flex;flex-direction:column;gap:7px}
body.prism.luminous #contato .contact-message h3,body.prism.luminous #contato .contact-message p{margin:0!important}
.contact-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
.contact-fields label{display:flex;flex-direction:column;gap:4px;font-size:12px;font-weight:700;color:#173763}
.contact-fields :is(input,select,textarea){width:100%;min-width:0;box-sizing:border-box;border:1px solid #fff;border-radius:10px;background:linear-gradient(145deg,#c4dff9,#edf7ff);padding:8px 10px;font:inherit;color:#173763}
.contact-fields textarea{resize:vertical;min-height:66px}
.contact-full{grid-column:1/-1}
body.prism.luminous #contato .contact-message .btn{min-height:36px!important;margin:0!important}
#site-contact-feedback:empty{display:none}
@media(min-width:1050px){body.prism.luminous #contato .contato-grid{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr) minmax(0,1.1fr)!important;align-items:stretch!important;gap:10px!important}body.prism.luminous #contato .contact-message{grid-column:3;grid-row:1/3}body.prism.luminous #contato .mapa-card{grid-column:1/3!important}body.prism.luminous #contato .mapa-card iframe{height:clamp(140px,24vh,250px)!important}}
@media(max-width:680px){.contact-fields{grid-template-columns:1fr}}
</style><script>
document.getElementById('site-contact-form')?.addEventListener('submit',async function(e){
 e.preventDefault();const btn=this.querySelector('button[type=submit]'),out=document.getElementById('site-contact-feedback');btn.disabled=true;out.textContent='Enviando...';
 try{const r=await fetch(this.action,{method:'POST',body:new FormData(this)});const j=await r.json();out.textContent=j.mensagem||'Não foi possível enviar.';if(r.ok&&j.ok)this.reset();}
 catch(e){out.textContent='Não foi possível enviar. Utilize nosso WhatsApp.';}finally{btn.disabled=false;}
});
</script></body>""",1)
TEMPLATES["index.html"] = _public


# Curriculum form: identity and contact fields for the six-month renewal rule.
_public = TEMPLATES["index.html"]
_public = _public.replace('<label>Data de nascimento', '''<div class="candidate-identity"><label>CPF<input name="cpf" required inputmode="numeric" autocomplete="off" maxlength="14" placeholder="000.000.000-00"></label>
<label>Telefone / WhatsApp<input name="telefone" type="tel" required autocomplete="tel" maxlength="15" placeholder="(84) 99999-9999"></label></div>
<label>Data de nascimento''', 1)
_public = _public.replace('O sistema bloqueia envio para menor de 21 anos ou sem atividade remunerada marcada.', 'Envie uma única vez. Você poderá renovar sua candidatura após seis meses. Arquivo de até 4 MB. É necessário ter 21 anos ou mais e atividade remunerada na CNH.',1)
_public = _public.replace("</body>", """<style id="candidate-identity-fields">
.candidate-identity{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.candidate-identity label{min-width:0}
body.prism.luminous #trabalhe .work-form{gap:8px!important}
body.prism.luminous #trabalhe .work-form .form-note{line-height:1.3!important}
@media(max-width:520px){.candidate-identity{grid-template-columns:1fr}}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Explicit contact grid: each card owns its area, including the map.
_public = TEMPLATES["index.html"]
_public = _public.replace("</body>", """<style id="contact-grid-no-overlap">
html body.prism.luminous #contato .contato-grid{display:grid!important;grid-template-areas:"channels commercial message" "channels map message"!important;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,1.15fr)!important;grid-template-rows:auto minmax(0,1fr)!important;gap:12px!important;align-items:stretch!important}
html body.prism.luminous #contato .contato-grid>div:first-child{grid-area:channels!important;position:relative!important;inset:auto!important;margin:0!important;padding:18px!important;min-width:0!important;min-height:0!important}
html body.prism.luminous #contato .contato-grid>div.contato-card{grid-area:commercial!important;position:relative!important;inset:auto!important;margin:0!important;padding:16px!important;min-height:0!important}
html body.prism.luminous #contato .contato-grid>.mapa-card{grid-area:map!important;position:relative!important;inset:auto!important;margin:0!important;padding:8px!important;min-height:0!important;display:flex!important}
html body.prism.luminous #contato .mapa-card iframe{display:block!important;width:100%!important;height:clamp(155px,26vh,270px)!important;min-height:0!important;align-self:stretch!important}
html body.prism.luminous #contato .contato-grid>.contact-message{grid-area:message!important;position:relative!important;inset:auto!important;margin:0!important;padding:16px!important;min-height:0!important}
html body.prism.luminous #contato .contact-topics{margin:0;padding:0;border:0;min-width:0}
html body.prism.luminous #contato .contact-topics legend{font-size:12px;font-weight:800;color:#173763;margin-bottom:6px}
html body.prism.luminous #contato .topic-options{display:flex;flex-wrap:wrap;gap:5px}
html body.prism.luminous #contato .topic-options label{position:relative;display:inline-flex;cursor:pointer;flex:0 1 auto}
html body.prism.luminous #contato .topic-options input{position:absolute;opacity:0;width:1px;height:1px;padding:0}
html body.prism.luminous #contato .topic-options span{padding:7px 9px;border:1px solid #fff;border-radius:13px;background:linear-gradient(145deg,#eef8ff,#b7d7fa);color:#153f79;font-size:12px;font-weight:700;box-shadow:0 2px 5px #123c7022}
html body.prism.luminous #contato .topic-options input:checked+span{background:linear-gradient(155deg,#2499f4,#063bbf);color:white;box-shadow:0 2px 6px #0c47c955}
html body.prism.luminous #contato .topic-options input:focus-visible+span{outline:2px solid #094ac8;outline-offset:2px}
@media(max-width:1049px){html body.prism.luminous #contato .contato-grid{grid-template-areas:"channels commercial" "message map"!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;grid-template-rows:auto auto!important}}
@media(max-width:680px){html body.prism.luminous #contato .contato-grid{grid-template-areas:"channels" "commercial" "message" "map"!important;grid-template-columns:minmax(0,1fr)!important;grid-template-rows:auto auto auto auto!important}}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Footer matches the supplied SVG reference, with live accessible text and link.
_public = TEMPLATES["index.html"]
_footer_reference = '''<footer class="footer-royal footer-reference">
<div class="container footer-royal-grid">
<span class="footer-reference-brand">COOPEX Entregas · Desde 2002</span>
<a class="footer-reference-policy" href="{{ url_for('politica_privacidade') }}"><svg viewBox="0 0 20 24" width="18" height="22" aria-hidden="true" fill="none" stroke="#1251b8" stroke-width="1.4"><path d="M2 4 L10 1 L18 4 V12 Q18 18 10 22 Q2 18 2 12 Z"/><path d="M6 11 L9 14 L14 7"/></svg><span>Política de Privacidade e Segurança</span></a>
<span class="footer-reference-copy">© 2026 · Todos os direitos reservados</span>
</div></footer>'''
_public = _site_re.sub(r'<footer\b[^>]*class="[^"]*\bfooter-royal\b[^"]*"[^>]*>.*?</footer>', lambda m: _footer_reference, _public, count=1, flags=_site_re.S)
_public = _public.replace("</body>", """<style id="footer-svg-reference">
html body.prism.luminous footer.footer-reference{background:none!important;border:0!important;box-shadow:none!important;padding:5px var(--site-gutter,12px) 7px!important;margin:0!important;min-height:0!important;box-sizing:border-box!important}
html body.prism.luminous footer.footer-reference .footer-royal-grid{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr) minmax(0,1fr)!important;align-items:center!important;justify-items:stretch!important;gap:12px!important;width:100%!important;max-width:none!important;min-height:36px!important;height:auto!important;margin:0!important;padding:6px 16px!important;box-sizing:border-box!important;border:1px solid #c4d7ed!important;border-radius:12px!important;background:linear-gradient(180deg,#ffffff 0%,#dbeafa 100%)!important;box-shadow:0 2px 5px #396da633!important;font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif!important}
html body.prism.luminous footer.footer-reference .footer-reference-brand{font-size:11px!important;font-weight:700!important;color:#16386c!important;text-align:left!important;line-height:1.3!important}
html body.prism.luminous footer.footer-reference .footer-reference-policy{display:flex!important;align-items:center!important;justify-content:center!important;gap:8px!important;background:none!important;box-shadow:none!important;border:0!important;padding:0!important;margin:0!important;color:#124ebe!important;text-decoration:none!important;font-size:10.5px!important;font-weight:600!important;line-height:1.3!important}
html body.prism.luminous footer.footer-reference .footer-reference-policy span{text-decoration:underline!important}
html body.prism.luminous footer.footer-reference .footer-reference-policy svg{display:block!important;flex:0 0 18px!important;width:18px!important;height:22px!important}
html body.prism.luminous footer.footer-reference .footer-reference-copy{font-size:10px!important;font-weight:400!important;color:#405979!important;text-align:right!important;line-height:1.3!important}
@media(max-width:600px){html body.prism.luminous footer.footer-reference .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:5px!important;padding:8px!important}html body.prism.luminous footer.footer-reference .footer-reference-brand,html body.prism.luminous footer.footer-reference .footer-reference-copy{text-align:center!important}}
</style></body>""",1)
TEMPLATES["index.html"] = _public


# Contact shortcuts: keep all existing channels and use remaining viewport.
_public = TEMPLATES["index.html"]
_contact_tools = '''
<div class="cx-contact-tools" aria-label="Mais informações e serviços">
<button type="button" class="cx-contact-tile" data-contact-dialog="cx-contact-hours"><span class="cx-contact-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/></svg></span><span><strong>Horários de atendimento</strong><small>Saiba quando falar conosco</small></span><span aria-hidden="true" class="cx-contact-arrow">›</span></button>
<button type="button" class="cx-contact-tile" data-contact-dialog="cx-contact-help"><span class="cx-contact-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 13v-2a8 8 0 0 1 16 0v2M4 12H3v5h4v-5H4Zm16 0h1v5h-4v-5h3ZM20 17c0 4-4 4-7 4"/></svg></span><span><strong>Central de ajuda</strong><small>Encontre respostas rápidas</small></span><span aria-hidden="true" class="cx-contact-arrow">›</span></button>
<button type="button" class="cx-contact-tile" data-contact-dialog="cx-contact-region"><span class="cx-contact-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 10c0 6-8 11-8 11S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></svg></span><span><strong>Região de atendimento</strong><small>Conheça nossa área de atuação</small></span><span aria-hidden="true" class="cx-contact-arrow">›</span></button>
<button type="button" class="cx-contact-tile" id="cx-contact-track"><span class="cx-contact-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M7 14l4-5 3 3 3-4M7 17h10"/></svg></span><span><strong>Acompanhe sua entrega</strong><small>Acesse seus pedidos e rastreamento</small></span><span aria-hidden="true" class="cx-contact-arrow">›</span></button>
</div>
'''
_public = _site_re.sub(r'(<section id="contato"[^>]*>.*?)(</div>\s*</div>\s*</section>)', lambda m: m.group(1)+_contact_tools+m.group(2), _public, count=1, flags=_site_re.S)
_contact_dialogs = '''
<dialog id="cx-contact-hours" class="cx-contact-dialog" aria-labelledby="cx-hours-title"><div class="cx-contact-dialog-head"><h2 id="cx-hours-title">Horários de atendimento</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">×</button></div><p>{{ cfg.horario_atendimento }}</p><p>Para confirmar atendimento aos domingos e feriados, fale com nossa equipe pelo WhatsApp.</p><a class="btn primary full" href="https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}" target="_blank" rel="noopener">Consultar atendimento</a></dialog>
<dialog id="cx-contact-help" class="cx-contact-dialog" aria-labelledby="cx-help-title"><div class="cx-contact-dialog-head"><h2 id="cx-help-title">Central de ajuda</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">×</button></div><details><summary>Como solicitar uma entrega?</summary><p>Entre na Área do Cliente, informe os endereços de coleta e entrega e consulte o valor antes de confirmar.</p></details><details><summary>Como acompanhar meu pedido?</summary><p>Acesse a Área do Cliente e consulte o histórico de pedidos e o acompanhamento disponível.</p></details><details><summary>Como pagar pela entrega?</summary><p>As opções de pagamento disponíveis são apresentadas na solicitação do pedido.</p></details><details><summary>Como contratar um entregador fixo?</summary><p>Use o botão Solicitar proposta comercial na página de contato para conversar com nossa equipe.</p></details><button type="button" class="btn primary full cx-go-customer">Acessar Área do Cliente</button></dialog>
<dialog id="cx-contact-region" class="cx-contact-dialog" aria-labelledby="cx-region-title"><div class="cx-contact-dialog-head"><h2 id="cx-region-title">Região de atendimento</h2><button type="button" class="cx-dialog-close" aria-label="Fechar">×</button></div><p>Atendemos todo o Rio Grande do Norte. As entregas em Natal, Grande Natal e destinos a até 200 km de Natal fazem parte da nossa operação habitual. Para distâncias maiores, consulte nossa equipe e solicite uma cotação.</p><div id="cx-region-map" role="region" aria-label="Limite estadual da região atendida"></div><p id="cx-region-status" role="status">Carregando limite estadual…</p><div class="cx-region-legend"><span></span> Todo o RN atendido · limite estadual IBGE</div><button type="button" class="btn primary full cx-go-customer">Consultar valor da entrega</button></dialog>
'''
_public = _public.replace("</body>", _contact_dialogs+"""<style id="cx-contact-tools-style">
html body.prism.luminous #contato .contact-list a[href^="mailto:"]{min-width:0!important}
html body.prism.luminous #contato .contact-list a[href^="mailto:"] small{grid-column:1/-1!important;width:100%!important;min-width:0!important;max-width:none!important;font-size:clamp(10px,.76vw,14px)!important;overflow-wrap:anywhere!important;word-break:normal!important;white-space:normal!important;letter-spacing:-.2px!important}
html body.prism.luminous #contato .contato-grid>.cx-contact-tools{grid-area:tools!important;display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;padding:0!important;margin:0!important;min-width:0!important;background:none!important;box-shadow:none!important;border:0!important}
html body.prism.luminous #contato .cx-contact-tile{display:flex;align-items:center;text-align:left;gap:12px;min-width:0;min-height:100px;padding:16px;border:1px solid #fff;border-radius:22px;color:#12376b;background:linear-gradient(145deg,#f7fbffe8,#a9cef5a8 60%,#e1f6ff);box-shadow:inset 0 2px 4px #fff,inset 0 -2px 3px #8eeaff88,0 6px 14px #17549a35;cursor:pointer;transition:transform .18s,box-shadow .18s}
html body.prism.luminous #contato .cx-contact-tile:hover{transform:translateY(-2px);box-shadow:inset 0 2px 4px #fff,0 8px 18px #17549a55}
.cx-contact-tile>span:nth-child(2){flex:1;min-width:0}.cx-contact-tile strong{display:block;font-size:clamp(13px,1vw,17px);line-height:1.3}.cx-contact-tile small{display:block;color:#3c5e86;font-size:12px;line-height:1.35;margin-top:5px}
.cx-contact-icon{display:grid;place-items:center;flex:0 0 48px;height:48px;border-radius:16px;color:#fff;background:linear-gradient(145deg,#45baff,#0d56c6 50%,#09288c);box-shadow:inset 0 1px 3px #d6f5ff,0 4px 9px #1a58a83d}.cx-contact-icon svg{width:27px;height:27px}.cx-contact-arrow{font-size:25px;color:#1757b7}
html body.prism.luminous #contato .contato-grid{grid-template-areas:"channels commercial message" "channels map message" "tools tools tools"!important;grid-template-rows:auto minmax(0,1fr) auto!important}
@media(min-width:1050px) and (min-height:740px){html body.prism.luminous #contato .mapa-card iframe{height:clamp(200px,29vh,340px)!important}html body.prism.luminous #contato .contact-fields textarea{min-height:clamp(80px,12vh,135px)}}
@media(max-width:1049px){html body.prism.luminous #contato .contato-grid{grid-template-areas:"channels commercial" "message map" "tools tools"!important;grid-template-rows:auto auto auto!important}html body.prism.luminous #contato .contato-grid>.cx-contact-tools{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:680px){html body.prism.luminous #contato .contato-grid{grid-template-areas:"channels" "commercial" "message" "map" "tools"!important;grid-template-rows:auto!important}html body.prism.luminous #contato .contato-grid>.cx-contact-tools{gap:8px}html body.prism.luminous #contato .cx-contact-tile{flex-direction:column;align-items:flex-start;gap:8px;padding:12px;min-height:125px}.cx-contact-arrow{display:none}.cx-contact-tile small{font-size:11px}}
.cx-contact-dialog{box-sizing:border-box;width:min(600px,calc(100% - 28px));max-height:85dvh;overflow:auto;padding:24px;border:1px solid #fff;border-radius:24px;color:#16386c;background:linear-gradient(145deg,#f8fcff,#d1e7fb);box-shadow:0 16px 55px #08265866,inset 0 2px 4px white;font-family:system-ui,sans-serif}.cx-contact-dialog::backdrop{background:#102a5666;backdrop-filter:blur(5px)}.cx-contact-dialog-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px}.cx-contact-dialog h2{font-size:22px;margin:0;color:#102e67}.cx-dialog-close{width:34px;height:34px;flex:none;border-radius:50%;border:1px solid white;background:#d7eaff;color:#164ba5;font-size:24px;cursor:pointer}.cx-contact-dialog p{line-height:1.55;margin:10px 0;color:#355782}.cx-contact-dialog details{padding:13px;margin:9px 0;background:#f3f8ff;border:1px solid white;border-radius:12px}.cx-contact-dialog summary{cursor:pointer;font-weight:700}.cx-contact-dialog iframe{width:100%;height:250px;border:0;border-radius:12px;margin:10px 0}.cx-contact-dialog .btn{margin-top:12px}
</style><script>
document.querySelectorAll('[data-contact-dialog]').forEach(b=>b.addEventListener('click',()=>{const d=document.getElementById(b.dataset.contactDialog);if(!d)return;const frame=d.querySelector('iframe[data-src]');if(frame&&!frame.getAttribute('src'))frame.src=frame.dataset.src;d.showModal()}));
document.querySelectorAll('.cx-contact-dialog').forEach(d=>{d.querySelector('.cx-dialog-close').addEventListener('click',()=>d.close());d.addEventListener('click',e=>{if(e.target===d){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()}})});
function cxContactCustomer(){document.querySelectorAll('.cx-contact-dialog[open]').forEach(d=>d.close());if(typeof abrirClienteIntegrado==='function')abrirClienteIntegrado();}
document.getElementById('cx-contact-track')?.addEventListener('click',cxContactCustomer);
document.querySelectorAll('.cx-go-customer').forEach(b=>b.addEventListener('click',cxContactCustomer));
</script></body>""",1)
TEMPLATES["index.html"] = _public

# Mapa regional: seis limites municipais IBGE, carregados somente ao abrir.
_public = TEMPLATES["index.html"]
_public = _public.replace("</body>", """<style>
#cx-region-map{height:clamp(235px,39vh,360px);width:100%;border-radius:14px;border:1px solid #79b5ef;background:#dcecfb;overflow:hidden}
#cx-region-status{font-size:12px;margin:5px 0}.cx-region-legend{display:flex;align-items:center;gap:7px;color:#244c85;font-size:12px;margin:8px 0}.cx-region-legend span{width:17px;height:12px;background:#1874dc55;border:2px solid #1260c6;border-radius:3px}
#cx-contact-region{width:min(760px,calc(100% - 24px))}
</style><script>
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
 document.querySelector('[data-contact-dialog="cx-contact-region"]')?.addEventListener('click',()=>requestAnimationFrame(carregar));
})();
</script></body>""",1)
TEMPLATES["index.html"] = _public

# Approved public royal liquid glass theme; isolated from admin templates.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', "<style id=\"coopex-royal-approved\">\nhtml body.coopex-liquid.prism.luminous{--royal-approved:linear-gradient(165deg,#176de2 0%,#063ea9 32%,#061d78 76%,#075cce 100%);--pearl-approved:linear-gradient(170deg,#fff 0%,#f7fbff 38%,#dceaff 100%);--royal-shadow:0 7px 16px #052b8540,inset 0 1px 2px #ffffffa6,inset 0 -2px 3px #37b9ff99}\nhtml body.prism.luminous .topo .container.nav{background:var(--royal-approved)!important;border:1px solid #73c8ff!important;box-shadow:var(--royal-shadow)!important;border-radius:999px!important;gap:clamp(5px,.6vw,12px)!important;padding:5px 9px!important}\nhtml body.prism.luminous .topo .brand{background:var(--pearl-approved)!important;border:1px solid #fff!important;border-radius:999px!important;box-shadow:0 3px 9px #001b6855,inset 0 1px 2px #fff!important;justify-content:center!important;padding:4px 12px!important;min-width:0!important}\nhtml body.prism.luminous .topo .brand .coopex-brand-official{width:100%!important;max-width:245px!important;max-height:52px!important;mix-blend-mode:normal!important;filter:none!important}\nhtml body.prism.luminous .topo .somos-wrap,html body.prism.luminous .topo .links .tab-link.active,html body.prism.luminous .btn.primary{background:var(--royal-approved)!important;color:#fff!important;border:1px solid #8bdcff!important;box-shadow:var(--royal-shadow)!important;border-radius:999px!important}\nhtml body.prism.luminous .topo .links .tab-link:not(.active){background:var(--pearl-approved)!important;color:#09266c!important;border:1px solid #fff!important;box-shadow:0 3px 7px #001c6355,inset 0 1px 2px #fff!important;border-radius:999px!important}\nhtml body.prism.luminous .topo .links .tab-link:hover{filter:brightness(1.06)}\nhtml body.prism.luminous .topo .links .tab-link:focus-visible{outline:2px solid #fff;outline-offset:2px}\nhtml body.prism.luminous :is(.home-partners,.home-partner,.reviews-title,.review-card,#sobre .two-col>div:first-child,#sobre .info-grid-site article,#servicos .card,#trabalhe .work-info,#trabalhe .work-form,#anuncie .bau-ad-card,#anuncie .anuncio-info-grid article,.contato-card,.mapa-card,.cx-contact-tile){background:var(--pearl-approved)!important;border:1px solid #c3dfff!important;box-shadow:0 7px 19px #153c8720,inset 0 1px 2px #fff!important}\nhtml body.prism.luminous footer.footer-royal .footer-royal-grid{background:var(--royal-approved)!important;border:1px solid #73c8ff!important;border-radius:22px!important;box-shadow:var(--royal-shadow)!important;color:white!important}\nhtml body.prism.luminous footer.footer-reference .footer-royal-grid :is(.footer-reference-brand,.footer-reference-policy,.footer-reference-copy),html body.prism.luminous footer.footer-royal :is(.footer-copy,.footer-policy){color:#fff!important}\nhtml body.prism.luminous footer.footer-reference .footer-reference-policy svg{stroke:#fff!important}\n@media(min-width:1050px){html body.prism.luminous .topo .container.nav{grid-template-columns:minmax(125px,16%) minmax(70px,8%) minmax(0,1fr)!important}html body.prism.luminous .topo .somos-wrap{width:100%!important;min-width:0!important}html body.prism.luminous .topo .links .tab-link{gap:4px!important;padding:7px clamp(3px,.55vw,10px)!important;font-size:clamp(10px,.82vw,15px)!important}html body.prism.luminous .topo .links .tab-link svg{width:clamp(13px,1.15vw,22px)!important;height:clamp(13px,1.15vw,22px)!important}}\n@media(max-width:1049px){html body.prism.luminous .topo .container.nav{border-radius:24px!important;grid-template-columns:minmax(0,1fr) auto auto!important}html body.prism.luminous .topo .brand{width:auto!important;max-width:100%!important;justify-self:start!important}html body.prism.luminous.menu-open .topo .links{background:var(--royal-approved)!important}}\n</style></body>", 1)

# Improve official brand contrast without changing the navigation.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', "<style id=\"coopex-brand-contrast\">\nhtml body.coopex-liquid.prism.luminous .topo .container.nav .brand{background:linear-gradient(165deg,#183a72 0%,#071b40 60%,#102d60 100%)!important;border:1px solid #88b8ed!important;box-shadow:inset 0 1px 3px #ffffff45,0 3px 9px #00133366!important;padding:2px 8px!important}\nhtml body.coopex-liquid.prism.luminous .topo .container.nav .brand img.coopex-brand-official{display:block!important;width:min(100%,270px)!important;height:58px!important;max-height:58px!important;max-width:270px!important;object-fit:contain!important;mix-blend-mode:normal!important;filter:drop-shadow(0 1px 1px #ffffff80)!important}\n@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav .brand img.coopex-brand-official{width:min(100%,190px)!important;height:45px!important;max-height:45px!important}}\n</style></body>", 1)

# Approved light-blue option 3; preserve footer content and layout.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', "<style id=\"coopex-light-blue-option-3\">\nhtml body.coopex-liquid.prism.luminous{--coopex-sky-glass:linear-gradient(175deg,#dff5ff 0%,#aedfff 25%,#8bcaf3 60%,#bceaff 100%);--coopex-sky-edge:#e2faff;--coopex-sky-shadow:0 5px 13px #257bb447,inset 0 2px 3px #ffffffd9,inset 0 -2px 4px #59b9eb7a}\nhtml body.coopex-liquid.prism.luminous .topo .container.nav,html body.coopex-liquid.prism.luminous .topo .container.nav .brand,html body.coopex-liquid.prism.luminous footer.footer-royal .footer-royal-grid{background:var(--coopex-sky-glass)!important;border-color:var(--coopex-sky-edge)!important;box-shadow:var(--coopex-sky-shadow)!important}\nhtml body.coopex-liquid.prism.luminous .topo .container.nav .brand img.coopex-brand-official{filter:drop-shadow(0 1px 1px #14386b55)!important;mix-blend-mode:normal!important}\nhtml body.coopex-liquid.prism.luminous footer.footer-royal .footer-royal-grid,html body.coopex-liquid.prism.luminous footer.footer-reference .footer-royal-grid :is(.footer-reference-brand,.footer-reference-policy,.footer-reference-copy),html body.coopex-liquid.prism.luminous footer.footer-royal :is(.footer-copy,.footer-policy){color:#12386b!important}\nhtml body.coopex-liquid.prism.luminous footer.footer-reference .footer-reference-policy svg{stroke:#12386b!important}\n@media(max-width:1049px){html body.coopex-liquid.prism.luminous.menu-open .topo .links{background:var(--coopex-sky-glass)!important;border-color:var(--coopex-sky-edge)!important;box-shadow:var(--coopex-sky-shadow)!important}}\n</style></body>", 1)

# Administração oficial de avaliações do Google e apresentação vinculada ao D1.
_google_admin_panel = r'''<section class="admin-box google-reviews-admin" id="avaliacoes-google">
  <div class="google-admin-heading"><div><span class="google-admin-eyebrow">Integração oficial</span><h2>Avaliações do Google</h2>
    <p class="admin-help">Conecte o Perfil da Empresa da COOPEX, selecione os depoimentos e aprove os que poderão aparecer no site.</p></div>
    <span class="google-admin-badge">Google Business Profile</span></div>
  <div class="google-admin-status"><strong>{% if google_reviews_connected %}Conta Google conectada{% else %}Conta Google não conectada{% endif %}</strong>
    {% if google_reviews_profile %}<span>Perfil selecionado: {{ google_reviews_profile }}</span>{% endif %}
    {% if google_reviews_ready %}<span>{{ google_reviews_total or '—' }} avaliações · nota {{ google_reviews_average or '—' }}</span>{% endif %}
  </div>
  <div class="google-admin-actions">
    <a class="btn primary" href="/admin-coopex/google/conectar">{% if google_reviews_connected %}Reconectar conta Google{% else %}Conectar ao Google{% endif %}</a>
    {% if google_reviews_connected %}<button class="btn secondary" id="googleLoadProfiles" type="button">Carregar perfis da empresa</button>{% endif %}
  </div>
  {% if google_reviews_connected %}
  <div class="google-profile-picker"><label for="googleProfileSelect">Perfil da Empresa</label>
    <select id="googleProfileSelect">{% if google_reviews_location_name %}<option value="{{ google_reviews_location_name }}">{{ google_reviews_profile }}</option>{% else %}<option value="">Clique em “Carregar perfis da empresa”</option>{% endif %}</select>
    <button class="btn secondary" id="googleSaveProfile" type="button">Salvar perfil</button>
    <button class="btn primary" id="googleSyncReviews" type="button">Importar / atualizar avaliações</button>
    <small>O Google autoriza cache temporário por até 30 dias. A COOPEX atualiza os dados e remove conteúdo expirado; novas avaliações entram ocultas até aprovação.</small>
  </div>
  {% endif %}
  <p id="googleAdminMessage" class="google-admin-message" role="status" aria-live="polite"></p>
  {% if google_imported_reviews %}
  <div class="google-review-toolbar"><label>Filtrar por estrelas
    <select id="googleReviewFilter"><option value="0">Todas</option><option value="5">5 estrelas</option><option value="4">4 estrelas</option><option value="3">3 estrelas</option><option value="2">2 estrelas</option><option value="1">1 estrela</option></select>
  </label><small>A ordem numérica controla a posição dos destaques. Os dados originais do Google não são editáveis aqui.</small></div>
  <div class="google-review-admin-list">
    {% for a in google_imported_reviews %}
    <article class="google-review-admin-card" data-google-stars="{{ a.nota }}">
      <div class="google-review-admin-person"><strong>{{ a.nome }}</strong><span>{{ a.nota }} de 5 estrelas · {{ a.data_avaliacao or '' }}</span>
        <p>{{ a.comentario }}</p></div>
      <form class="google-review-admin-control" data-google-review-form action="/admin-coopex/google/avaliacao/{{ a.id }}" method="post">
        <input type="hidden" name="csrf_token" value="{{ google_csrf }}">
        <label class="check"><input name="ativo" type="checkbox" value="1" {% if a.ativo %}checked{% endif %}> Exibir no site</label>
        <label>Ordem<input name="ordem" type="number" min="0" max="99999" value="{{ a.ordem }}"></label>
        <button class="btn secondary small" type="submit">Salvar seleção</button>
      </form>
    </article>
    {% endfor %}
  </div>
  {% else %}<p class="admin-help">Nenhuma avaliação do Google importada ainda. Clique em Importar / atualizar avaliações.</p>{% endif %}
</section>
<script>
(() => {
 const msg=document.getElementById('googleAdminMessage');
 const select=document.getElementById('googleProfileSelect');
 const csrf={{ google_csrf|tojson }};
 const tell=(text,ok=false)=>{if(msg){msg.textContent=text;msg.dataset.kind=ok?'ok':'error'}};
 const post=async(url,data)=>{data.set('csrf_token',csrf);const r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:data.toString(),credentials:'same-origin'});const raw=await r.text();try{return JSON.parse(raw)}catch(_){throw new Error('Falha na solicitação (HTTP '+r.status+'). Atualize a página e tente novamente.')}};
 document.getElementById('googleLoadProfiles')?.addEventListener('click',async()=>{try{tell('Buscando perfis autorizados…',true);const r=await fetch('/admin-coopex/google/perfis',{credentials:'same-origin'});const d=await r.json();if(!d.ok)throw new Error(d.error||'Não foi possível buscar os perfis.');select.replaceChildren();for(const p of d.profiles){const o=document.createElement('option');o.value=p.name;o.textContent=p.title+' — '+p.account;if(p.name==={{ google_reviews_location_name|tojson }})o.selected=true;select.appendChild(o)}if(!d.profiles.length)throw new Error('A conta conectada não tem perfis disponíveis.');tell(d.profiles.length+' perfil(is) encontrado(s). Selecione o da COOPEX.',true)}catch(e){tell(e.message)}});
 document.getElementById('googleSaveProfile')?.addEventListener('click',async()=>{try{const d=await post('/admin-coopex/google/perfil',new URLSearchParams({location_name:select.value||''}));if(!d.ok)throw new Error(d.error);tell('Perfil salvo. Agora importe as avaliações.',true)}catch(e){tell(e.message)}});
 document.getElementById('googleSyncReviews')?.addEventListener('click',async e=>{const button=e.currentTarget;try{button.disabled=true;tell('Importando todas as páginas de avaliações…',true);const d=await post('/admin-coopex/google/sincronizar',new URLSearchParams());if(!d.ok)throw new Error(d.error);tell('Importação concluída. '+d.imported+' avaliações atualizadas ou recebidas. As novas estão ocultas.',true);location.reload()}catch(e){tell(e.message)}finally{button.disabled=false}});
 document.getElementById('googleReviewFilter')?.addEventListener('change',e=>{for(const card of document.querySelectorAll('.google-review-admin-card'))card.hidden=e.target.value!=='0'&&card.dataset.googleStars!==e.target.value});
 document.querySelectorAll('[data-google-review-form]').forEach(form=>form.addEventListener('submit',async e=>{e.preventDefault();try{const d=await post(form.action,new URLSearchParams(new FormData(form)));if(!d.ok)throw new Error(d.error);tell('Seleção da avaliação salva.',true)}catch(err){tell(err.message)}}));
})();
</script>'''

_admin = TEMPLATES['admin_dashboard.html']
_manual_start = _admin.index('<section class="admin-box">\n      <h2>Avaliações estilo Google</h2>')
_manual_end = _admin.index('</section>', _manual_start) + len('</section>')
_admin = _admin[:_manual_start] + _google_admin_panel + _admin[_manual_end:]
TEMPLATES['admin_dashboard.html'] = _admin.replace('</head>', '''<style id="google-reviews-admin-style">
.google-reviews-admin{border:1px solid #c8def7!important;background:linear-gradient(145deg,#ffffffed,#edf6ffed)!important;box-shadow:0 14px 36px #16529c18,inset 0 1px 0 #fff!important;border-radius:22px!important;padding:clamp(16px,2vw,26px)!important}
.google-admin-heading,.google-admin-status,.google-admin-actions,.google-review-toolbar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.google-admin-eyebrow{font-size:11px;font-weight:900;letter-spacing:.11em;text-transform:uppercase;color:#2676c9}.google-admin-heading h2{margin:4px 0!important;color:#123b70}.google-admin-badge{border:1px solid #c7dcf5;border-radius:999px;padding:8px 12px;background:#fff;color:#245b9a;font-size:12px;font-weight:800}
.google-admin-status{justify-content:flex-start;background:#eef6ff;border:1px solid #d7e8fa;border-radius:14px;padding:12px 14px;margin:14px 0;color:#254b76;font-size:13px}.google-admin-status strong{color:#104c95}.google-admin-actions{justify-content:flex-start;margin:12px 0}
.google-profile-picker{display:grid;grid-template-columns:minmax(180px,1fr) auto auto;gap:9px;align-items:end;padding:14px;border-radius:16px;background:#ffffffb8;border:1px solid #dceafa}.google-profile-picker label{grid-column:1/-1;font-weight:800;color:#19477c}.google-profile-picker select,.google-profile-picker button{min-height:42px;border-radius:11px}.google-profile-picker small{grid-column:1/-1;color:#536b87;line-height:1.45}.google-admin-message{min-height:20px;color:#135a9e;font-weight:700}.google-admin-message[data-kind="error"]{color:#b42318}.google-admin-message[data-kind="ok"]{color:#13734c}
.google-review-toolbar{justify-content:flex-start;margin:18px 0 10px;color:#355578}.google-review-toolbar label{display:grid;gap:5px;font-weight:800}.google-review-toolbar select{min-height:36px;border:1px solid #cbdcf0;border-radius:9px;padding:5px 10px}.google-review-admin-list{display:grid;gap:10px}.google-review-admin-card{display:grid;grid-template-columns:minmax(0,1fr) minmax(150px,220px);gap:14px;padding:14px;border:1px solid #d8e7f7;border-radius:16px;background:#ffffffc9;box-shadow:0 6px 18px #174d8810}.google-review-admin-card[hidden]{display:none}.google-review-admin-person strong{display:block;color:#153f74}.google-review-admin-person span{font-size:12px;color:#56708d}.google-review-admin-person p{margin:8px 0 0;line-height:1.5;white-space:pre-wrap;overflow-wrap:anywhere;color:#263b54}.google-review-admin-control{display:grid;align-content:start;gap:9px}.google-review-admin-control label:not(.check){display:grid;gap:4px;font-size:12px;font-weight:800;color:#31577c}.google-review-admin-control input[type=number]{width:100%;min-height:34px;border:1px solid #cbdcf0;border-radius:9px;padding:5px 8px}
@media(max-width:650px){.google-profile-picker{grid-template-columns:1fr}.google-profile-picker label,.google-profile-picker small{grid-column:1}.google-admin-status{align-items:flex-start;flex-direction:column}.google-review-admin-card{grid-template-columns:1fr}}
</style></head>''',1)

_public = TEMPLATES['index.html']
_public = _public.replace('avaliacoes[:3]', 'avaliacoes[:6]', 1)
_public = _public.replace('aria-label="Última nota conhecida: 4,7 de 5. Consulte o Google para a nota atual."><b>4,7</b>', 'aria-label="Nota média atual do Perfil da Empresa no Google"><b>{% if google_average %}{{ "%.1f"|format(google_average|float) }}{% else %}—{% endif %}</b>', 1)
_public = _public.replace('<small class="rating-note">Última nota conhecida · 25/11/2026</small>', '<small class="rating-note">{% if google_total %}{{ google_total }} avaliações no Google{% else %}Dados oficiais ainda não sincronizados{% endif %}</small>', 1)
_public = _public.replace('href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener" aria-label="Nota média atual do Perfil da Empresa no Google"', 'href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener" aria-label="Nota média atual do Perfil da Empresa no Google"', 1)
_public = _public.replace('<a class="google-source" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener">Ver avaliações no Google ↗</a>', '<a class="google-source" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener">Ver avaliações no Google ↗</a>', 1)
_public = _public.replace('</section>', '</section>', 1)
TEMPLATES['index.html'] = _public


# Compact Google review showcase, using the approved visual reference.
import re as _review_re
_google_g_svg = """<svg viewBox="0 0 48 48" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path fill="#4285F4" d="M43.61 24.46c0-1.38-.12-2.7-.35-3.98H24v7.54h11.02a9.42 9.42 0 0 1-4.08 6.18v5.14h6.61c3.87-3.57 6.06-8.83 6.06-14.88Z"/><path fill="#34A853" d="M24 44c5.51 0 10.13-1.83 13.51-4.96l-6.61-5.14c-1.83 1.23-4.17 1.97-6.9 1.97-5.33 0-9.85-3.6-11.47-8.45H5.71v5.3A20.4 20.4 0 0 0 24 44Z"/><path fill="#FBBC05" d="M12.53 27.42a12.16 12.16 0 0 1 0-7.84v-5.3H5.71a20 20 0 0 0 0 18.44l6.82-5.3Z"/><path fill="#EA4335" d="M24 11.13c3 0 5.69 1.03 7.81 3.06l5.86-5.86C34.11 5.02 29.49 3 24 3A20.4 20.4 0 0 0 5.71 14.28l6.82 5.3C14.15 14.73 18.67 11.13 24 11.13Z"/></svg>"""
_review_showcase = r'''<section id="avaliacoesGoogle" class="home-reviews coopex-review-showcase" aria-label="Avaliações dos clientes no Google">
<div class="container cxg-layout">
  <a class="cxg-score" href="https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN" target="_blank" rel="noopener noreferrer">
    <div class="cxg-score-brand"><span class="cxg-google">__GOOGLE_G__</span><strong>Avaliações no<br><b>Google</b></strong></div>
    {% if google_average %}
    <div class="cxg-score-number">{{ ("%.1f"|format(google_average|float)).replace('.', ',') }}<small>/5</small></div>
    <div class="cxg-score-stars" role="img" aria-label="{{ "%.1f"|format(google_average|float) }} de 5 estrelas"><span>★★★★★</span><span style="width:{{ [100, [0, (google_average|float * 20)]|max]|min }}%">★★★★★</span></div>
    <div class="cxg-total">{{ google_total }} avaliações</div>
    {% else %}<div class="cxg-total">Consulte as avaliações no Google</div>{% endif %}
    <span class="cxg-google-link">Ver avaliações no Google <span aria-hidden="true">↗</span></span>
  </a>
  <div class="cxg-grid">
    {% for a in avaliacoes[:6] %}
    <article class="cxg-review">
      <header class="cxg-person">
        <span class="cxg-avatar"><span aria-hidden="true">{{ a.nome[:1].upper() }}</span>{% if a.foto and a.foto.startswith('https://') %}<img src="{{ a.foto }}" alt="" referrerpolicy="no-referrer" loading="lazy" decoding="async" onerror="this.remove()">{% endif %}</span>
        <div class="cxg-person-info"><strong title="{{ a.nome }}">{{ a.nome }}</strong><small>{{ a.data_avaliacao or 'Avaliação do Google' }}</small></div>
        <span class="cxg-mini-google" aria-label="Google">__GOOGLE_G__</span>
      </header>
      <div class="cxg-stars" aria-label="{{ a.nota }} de 5 estrelas"><span>★★★★★</span><span style="width:{{ a.nota * 20 }}%">★★★★★</span></div>
      {% set original_comment = (a.comentario or '').split('(Translated by Google)', 1)[0].split('(Traduzido pelo Google)', 1)[0].strip() %}
      <p class="cxg-comment">{{ original_comment or a.comentario or 'Avaliação sem comentário.' }}</p>
      <button class="cxg-more" type="button" hidden aria-haspopup="dialog">Ler mais</button>
    </article>
    {% endfor %}
  </div>
</div>
<dialog class="cxg-dialog" id="cxg-review-dialog" aria-labelledby="cxg-dialog-name">
  <button class="cxg-close" type="button" aria-label="Fechar">×</button>
  <strong id="cxg-dialog-name"></strong><div class="cxg-dialog-stars"></div><p class="cxg-dialog-comment"></p>
  <small class="cxg-dialog-date"></small>
</dialog>
<style id="cxg-reference-style">
#avaliacoesGoogle.coopex-review-showcase{background:transparent!important;padding:6px 0!important;margin:0!important}
#avaliacoesGoogle .cxg-layout{display:grid!important;grid-template-columns:minmax(185px,18%) minmax(0,1fr)!important;gap:10px!important;align-items:stretch!important}
#avaliacoesGoogle .cxg-grid{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;grid-auto-rows:145px!important;gap:10px!important;min-width:0}
#avaliacoesGoogle :is(.cxg-score,.cxg-review){box-sizing:border-box;background:linear-gradient(145deg,#f7fbff 0%,#e6f0fb 60%,#cee4fb 100%)!important;border:1.5px solid #64ccff!important;border-radius:19px!important;box-shadow:0 3px 10px #005baa27,inset 0 1px 0 #fff!important;color:#09265e!important;min-width:0}
#avaliacoesGoogle .cxg-score{padding:16px 14px!important;text-decoration:none!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:9px!important;text-align:center!important}
#avaliacoesGoogle .cxg-score-brand{display:flex;align-items:center;justify-content:center;gap:9px;text-align:left;line-height:1.02;font-size:clamp(15px,1.4vw,25px);font-weight:800}
#avaliacoesGoogle .cxg-score-brand b{font-size:1.45em;color:#09265e}
#avaliacoesGoogle .cxg-google{width:clamp(34px,3.5vw,64px);height:auto;flex-shrink:0}
#avaliacoesGoogle .cxg-google svg,#avaliacoesGoogle .cxg-mini-google svg{display:block;width:100%;height:100%}
#avaliacoesGoogle .cxg-score-number{font-size:clamp(45px,5vw,88px);line-height:.95;letter-spacing:-.06em;font-weight:900;color:#09265e;margin:7px 0 0}
#avaliacoesGoogle .cxg-score-number small{font-size:.57em;letter-spacing:-.035em}
#avaliacoesGoogle :is(.cxg-score-stars,.cxg-stars){display:inline-block;position:relative;width:max-content;white-space:nowrap;font-family:Arial,sans-serif;color:#b7cce5;line-height:1.05;letter-spacing:1px}
#avaliacoesGoogle :is(.cxg-score-stars,.cxg-stars)>span:last-child{position:absolute;left:0;top:0;overflow:hidden;color:#ffb600}
#avaliacoesGoogle .cxg-score-stars{font-size:clamp(25px,3vw,46px)}
#avaliacoesGoogle .cxg-total{font-size:clamp(13px,1.18vw,20px);font-weight:800;line-height:1.2}
#avaliacoesGoogle .cxg-google-link{background:#f2f8ffb0;border:1px solid #fff;border-radius:999px;padding:8px 12px;font-size:clamp(11px,.9vw,15px);font-weight:800;color:#123e7a;display:block}
#avaliacoesGoogle .cxg-review{height:145px!important;min-height:0!important;max-height:145px!important;padding:11px 15px!important;display:flex!important;flex-direction:column!important;gap:5px!important;overflow:hidden!important}
#avaliacoesGoogle .cxg-person{display:flex;align-items:center;gap:10px;min-width:0}
#avaliacoesGoogle .cxg-avatar{position:relative;display:grid;place-items:center;width:42px;height:42px;flex:0 0 42px;overflow:hidden;border-radius:50%;background:#cee2f8;color:#174b85;font-weight:800;font-size:17px}
#avaliacoesGoogle .cxg-avatar img{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover!important;border-radius:50%;display:block}
#avaliacoesGoogle .cxg-person-info{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px;line-height:1.1}
#avaliacoesGoogle .cxg-person-info strong{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:clamp(12px,1.12vw,19px);font-weight:800;color:#09265e}
#avaliacoesGoogle .cxg-person-info small{font-size:clamp(10px,.86vw,14px);color:#527398}
#avaliacoesGoogle .cxg-mini-google{width:34px;height:34px;flex:0 0 34px;border-radius:50%;background:#fff;display:grid;place-items:center;padding:4px;box-sizing:border-box}
#avaliacoesGoogle .cxg-stars{font-size:19px}
#avaliacoesGoogle .cxg-comment{margin:0!important;font-size:clamp(12px,.96vw,16px)!important;line-height:1.27!important;color:#09265e!important;font-weight:600;display:-webkit-box!important;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden!important;overflow-wrap:anywhere;min-height:0!important}
#avaliacoesGoogle .cxg-more{align-self:flex-start;border:0;background:transparent;color:#115fb3;font:inherit;font-size:11px;font-weight:800;text-decoration:underline;padding:0;cursor:pointer;margin-top:auto}
#avaliacoesGoogle .cxg-more[hidden]{display:none!important}
#avaliacoesGoogle .cxg-dialog{width:min(520px,90vw);max-height:80vh;overflow:auto;box-sizing:border-box;padding:28px;border:1px solid #64ccff;border-radius:20px;background:#f0f7ff;color:#09265e;box-shadow:0 20px 60px #05295c55}
#avaliacoesGoogle .cxg-dialog::backdrop{background:#061c4780}
#avaliacoesGoogle .cxg-dialog strong{font-size:20px;padding-right:24px;display:block}
#avaliacoesGoogle .cxg-close{position:absolute;right:12px;top:9px;background:transparent;border:0;color:#09265e;font-size:28px;cursor:pointer}
#avaliacoesGoogle .cxg-dialog-stars{color:#ffb600;font-size:22px;margin:8px 0}
#avaliacoesGoogle .cxg-dialog-comment{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.5}
#avaliacoesGoogle .cxg-dialog-date{color:#527398}
@media(max-width:1000px){ #avaliacoesGoogle .cxg-layout{grid-template-columns:165px minmax(0,1fr)!important}#avaliacoesGoogle .cxg-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media(max-width:640px){ #avaliacoesGoogle .cxg-layout{grid-template-columns:1fr!important}#avaliacoesGoogle .cxg-grid{grid-template-columns:1fr!important;grid-auto-rows:145px!important}#avaliacoesGoogle .cxg-score{gap:7px!important;padding:15px!important}#avaliacoesGoogle .cxg-score-brand{font-size:18px}#avaliacoesGoogle .cxg-score-number{font-size:52px}#avaliacoesGoogle .cxg-person-info strong{font-size:16px}#avaliacoesGoogle .cxg-comment{font-size:14px!important}}

/* Match the rating card to exactly two compact review rows. */
#avaliacoesGoogle .cxg-layout{--cxg-row:132px;--cxg-gap:10px;gap:var(--cxg-gap)!important;align-items:start!important}
#avaliacoesGoogle .cxg-grid{grid-auto-rows:var(--cxg-row)!important;gap:var(--cxg-gap)!important;align-content:start!important}
#avaliacoesGoogle .cxg-score{height:calc(2 * var(--cxg-row) + var(--cxg-gap))!important;min-height:0!important;max-height:calc(2 * var(--cxg-row) + var(--cxg-gap))!important;padding:10px 12px!important;gap:5px!important;justify-content:space-evenly!important;overflow:hidden!important}
#avaliacoesGoogle .cxg-score-brand{font-size:clamp(14px,1.2vw,21px)!important}
#avaliacoesGoogle .cxg-google{width:clamp(32px,3vw,49px)!important}
#avaliacoesGoogle .cxg-score-number{font-size:clamp(42px,4vw,64px)!important;margin:0!important}
#avaliacoesGoogle .cxg-score-stars{font-size:clamp(23px,2.6vw,37px)!important}
#avaliacoesGoogle .cxg-total{font-size:clamp(12px,1vw,17px)!important}
#avaliacoesGoogle .cxg-google-link{padding:6px 10px!important;font-size:12px!important}
#avaliacoesGoogle .cxg-review{height:var(--cxg-row)!important;max-height:var(--cxg-row)!important;padding:8px 12px!important;gap:3px!important}
#avaliacoesGoogle .cxg-person,#avaliacoesGoogle .cxg-stars,#avaliacoesGoogle .cxg-more{flex-shrink:0!important}
#avaliacoesGoogle .cxg-avatar{width:38px;height:38px;flex-basis:38px}
#avaliacoesGoogle .cxg-comment{flex-shrink:0!important;line-height:1.2!important;font-size:clamp(12px,.9vw,15px)!important;max-height:2.4em!important}
#avaliacoesGoogle .cxg-more{line-height:1.1!important;margin-top:0!important}
@media(max-width:1000px){ #avaliacoesGoogle .cxg-score{height:calc(3 * var(--cxg-row) + 2 * var(--cxg-gap))!important;max-height:none!important;justify-content:center!important;gap:12px!important}}
@media(max-width:640px){ #avaliacoesGoogle .cxg-score{height:auto!important;max-height:none!important;padding:14px!important;gap:6px!important}#avaliacoesGoogle .cxg-score-number{font-size:52px!important}#avaliacoesGoogle .cxg-review{height:var(--cxg-row)!important}#avaliacoesGoogle .cxg-grid{grid-auto-rows:var(--cxg-row)!important}}
</style>
<script>
(()=>{const root=document.getElementById('avaliacoesGoogle');if(!root)return;const dialog=root.querySelector('.cxg-dialog');const cards=[...root.querySelectorAll('.cxg-review')];const measure=()=>{for(const card of cards){const p=card.querySelector('.cxg-comment');const b=card.querySelector('.cxg-more');if(p.clientHeight)b.hidden=p.scrollHeight<=p.clientHeight+1}};for(const card of cards){card.querySelector('.cxg-more').addEventListener('click',()=>{dialog.querySelector('#cxg-dialog-name').textContent=card.querySelector('.cxg-person-info strong').textContent;dialog.querySelector('.cxg-dialog-stars').textContent=card.querySelector('.cxg-stars').getAttribute('aria-label');dialog.querySelector('.cxg-dialog-comment').textContent=card.querySelector('.cxg-comment').textContent;dialog.querySelector('.cxg-dialog-date').textContent=card.querySelector('.cxg-person-info small').textContent;dialog.showModal()})}dialog.querySelector('.cxg-close').addEventListener('click',()=>dialog.close());dialog.addEventListener('click',e=>{if(e.target===dialog){const b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close()}});requestAnimationFrame(measure);window.addEventListener('load',measure);window.addEventListener('resize',measure);if(window.ResizeObserver){const ro=new ResizeObserver(measure);ro.observe(root)}})();
</script>
</section>'''.replace('__GOOGLE_G__', _google_g_svg)
TEMPLATES['index.html'], _review_count = _review_re.subn(r'<section\b[^>]*\bid="avaliacoesGoogle"[^>]*>.*?</section>', lambda _: _review_showcase, TEMPLATES['index.html'], count=1, flags=_review_re.S)
if _review_count != 1:
    raise RuntimeError('Seção de avaliações não encontrada')


# Full-bleed institutional footer; isolated from header and home layout.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-full-bleed-footer">
html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference{position:relative!important;inset:auto!important;flex:0 0 auto!important;align-self:stretch!important;width:100%!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;border-radius:0!important;background:#0b2450!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference .footer-royal-grid{width:100%!important;max-width:none!important;margin:0!important;padding:18px clamp(16px,3vw,48px)!important;min-height:56px!important;height:auto!important;background:transparent!important;border:0!important;border-radius:0!important;box-shadow:none!important;backdrop-filter:none!important}
html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference .footer-royal-grid :is(.footer-reference-brand,.footer-reference-policy,.footer-reference-copy){color:#fff!important;font-size:12px!important;text-shadow:none!important}
html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference .footer-reference-policy svg{stroke:#fff!important}
html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference .footer-reference-policy:focus-visible{outline:2px solid white;outline-offset:4px}
@media(max-width:680px){html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:10px!important;padding:18px 14px!important}html body.coopex-liquid.prism.luminous footer.footer-royal.footer-reference :is(.footer-reference-brand,.footer-reference-copy){text-align:center!important}}
</style></body>''', 1)


# Refine the proven original layout without changing hero geometry or behavior.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-institutional-refined">
html body.coopex-liquid.prism.luminous{--site-gutter:clamp(10px,1.05vw,20px);--glass:#f3f7fc;--edge:0 3px 12px #183e7010}
html body.coopex-liquid.prism.luminous:not(.customer-embedded){background:#edf3fa!important}
html body.coopex-liquid.prism.luminous:not(.customer-embedded)::before,html body.coopex-liquid.prism.luminous:not(.customer-embedded)::after{display:none!important}
html body.coopex-liquid.prism.luminous .topo{background:#f7fbff!important;box-shadow:0 1px 0 #cbdbea!important;border:0!important;border-radius:0!important}
html body.coopex-liquid.prism.luminous .topo .container.nav{background:transparent!important;border:0!important;border-radius:0!important;box-shadow:none!important;padding:5px 0!important;gap:10px!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .brand{background:transparent!important;box-shadow:none!important;border:0!important;border-radius:0!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .brand img.coopex-brand-official{filter:none!important}
html body.coopex-liquid.prism.luminous .topo .somos-wrap{background:#12366a!important;border:0!important;border-radius:9px!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous .topo #mainNavigation>a{background:transparent!important;color:#14345e!important;border:1px solid transparent!important;border-radius:8px!important;box-shadow:none!important;text-shadow:none!important;font-weight:650!important}
html body.coopex-liquid.prism.luminous .topo #mainNavigation>a.active{background:#e1edfa!important;color:#0755b8!important}
html body.coopex-liquid.prism.luminous .topo #mainNavigation>a.customer-access{background:#0755c9!important;color:#fff!important;border:1px solid #0755c9!important;border-radius:9px!important;box-shadow:0 3px 8px #0755c91a!important}
html body.coopex-liquid.prism.luminous .topo #mainNavigation>a:hover{background:#e5effb!important;color:#0755b8!important;filter:none!important}
html body.coopex-liquid.prism.luminous .topo #mainNavigation>a.customer-access:hover{background:#0648ab!important;color:#fff!important}
html body.coopex-liquid.prism.luminous.menu-open .topo #mainNavigation{background:#f7fbff!important;border:1px solid #cbdbea!important;box-shadow:0 8px 24px #14345e20!important;border-radius:12px!important}
html body.coopex-liquid.prism.luminous #inicio .hero-banner{border:1px solid #d3e2f1!important;box-shadow:0 4px 14px #163d7014!important;border-radius:16px!important}
html body.coopex-liquid.prism.luminous #inicio .hero-prism-ribbon{opacity:.63!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous #inicio .hero-copy h1{text-shadow:none!important;font-weight:750!important}
html body.coopex-liquid.prism.luminous #inicio .actions .btn{border-radius:9px!important;box-shadow:none!important;text-shadow:none!important}
html body.coopex-liquid.prism.luminous #inicio .actions .btn.primary{background:#0755c9!important;color:#fff!important;border-color:#0755c9!important}
html body.coopex-liquid.prism.luminous #inicio .actions .btn.secondary{background:#f7fbff!important;color:#14345e!important;border-color:#c2d5eb!important}
html body.coopex-liquid.prism.luminous #inicio .selo-utilidade-box{border-radius:10px!important;box-shadow:none!important;border:1px solid #c6d9ed!important;background:#f5f9ffb8!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle :is(.cxg-score,.cxg-review){background:linear-gradient(150deg,#fff,#f2f7fd)!important;border:1px solid #d1e0ef!important;border-radius:13px!important;box-shadow:0 2px 8px #17365d0a!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-person-info strong{font-weight:650!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-comment{font-weight:400!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-google-link{background:#eaf2fc!important;border:1px solid #dbe6f3!important;border-radius:8px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners{background:#fff!important;border:1px solid #d1e0ef!important;border-radius:13px!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous #inicio .home-partner{background:#f7faff!important;border:1px solid #e2eaf4!important;border-radius:8px!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous #inicio :is(.loop-arrow,.see-partners){background:#eaf2fc!important;color:#0755b8!important;border:1px solid #d1e0ef!important;box-shadow:none!important}
</style></body>''', 1)


# Compact desktop finish; keep the institutional mark clickable without a button.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-compact-finish">
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{background:transparent!important;border:0!important;border-radius:0!important;box-shadow:none!important;backdrop-filter:none!important;padding:0!important;cursor:pointer!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap::before,html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap::after{display:none!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap img{filter:none!important;object-fit:contain!important;max-height:42px!important;image-rendering:auto!important;mix-blend-mode:normal!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap:hover{opacity:.85!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap:focus-visible{outline:2px solid #0755c9!important;outline-offset:4px}
@media(min-width:1050px) and (min-height:650px){
html body.coopex-liquid.prism.luminous:has(#inicio.active):not(.customer-embedded) .topo .container.nav{padding:2px 0!important;min-height:50px!important}
html body.coopex-liquid.prism.luminous:has(#inicio.active):not(.customer-embedded) .topo .container.nav .brand img.coopex-brand-official{max-height:44px!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-layout{--cxg-row:116px;--cxg-gap:8px}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-review{padding:7px 12px!important;gap:2px!important}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-avatar{width:34px;height:34px;flex-basis:34px}
html body.coopex-liquid.prism.luminous #inicio #avaliacoesGoogle .cxg-score-number{font-size:clamp(40px,3.6vw,60px)!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners{padding:4px 12px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partner-track{padding-block:2px!important}
html body.coopex-liquid.prism.luminous:has(#inicio.active):not(.customer-embedded) footer.footer-royal.footer-reference .footer-royal-grid{min-height:36px!important;padding:7px clamp(16px,3vw,48px)!important}
}
</style>
</body>''', 1)


# Logo-first partner showcase: compact heading and full logo area.
_partner_home = TEMPLATES['index.html']
def _compact_partner_showcase(m):
    section = m.group(0)
    section = section.replace('<span class="eyebrow">CONEXÕES QUE GERAM CONFIANÇA</span>', '')
    section = section.replace('Empresas que caminham com a COOPEX', 'Empresas parceiras')
    section = section.replace('title="{{ p.nome }}">', 'title="{{ p.nome }}" aria-label="{{ p.nome }}">')
    section = section.replace('{% else %}<strong>{{ p.nome[:2].upper() }}</strong>{% endif %}<span>{{ p.nome }}</span>', '{% else %}<strong class="partner-name-fallback">{{ p.nome }}</strong>{% endif %}')
    return section
_partner_home = _site_re.sub(r'<section\b[^>]*class="home-partners container"[^>]*>.*?</section>', _compact_partner_showcase, _partner_home, count=1, flags=_site_re.S)
TEMPLATES['index.html'] = _partner_home.replace('</body>', r'''<style id="coopex-logo-first-partners">
html body.coopex-liquid.prism.luminous #inicio .home-partners{padding:5px 12px 7px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .partners-heading{margin:0 0 4px!important;min-height:0!important;align-items:center!important;gap:6px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .partners-heading h2{font-size:14px!important;line-height:1.2!important;margin:0!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .partners-heading .eyebrow{display:none!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .see-partners{min-height:24px!important;padding:3px 9px!important;font-size:11px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner{display:flex!important;align-items:center!important;justify-content:center!important;height:76px!important;min-height:76px!important;max-height:76px!important;padding:5px!important;gap:0!important;overflow:hidden!important;background:#fff!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner img{display:block!important;width:100%!important;height:100%!important;max-width:100%!important;max-height:100%!important;min-height:0!important;object-fit:contain!important;flex:0 1 auto!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner>span{display:none!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .partner-name-fallback{font-size:12px!important;text-align:center!important;line-height:1.2!important;overflow-wrap:anywhere}
@media(max-width:680px){html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner{height:72px!important;min-height:72px!important;max-height:72px!important}}
</style></body>''', 1)


# Normalize blank outer margins in carousel images without modifying stored originals.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-partner-logo-visibility">
html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner{flex:0 0 clamp(112px,8.5vw,155px)!important;width:clamp(112px,8.5vw,155px)!important;padding:3px!important}
html body.coopex-liquid.prism.luminous #inicio .home-partners .home-partner img{width:100%!important;height:100%!important;max-width:100%!important;max-height:100%!important;object-fit:contain!important}
</style><script>
(()=>{const selector='#inicio .home-partners .home-partner img',cache=new Map(),bound=new WeakSet(),done=new WeakMap();
function crop(im){
 if(!im.complete||!im.naturalWidth)return;
 const src=im.currentSrc||im.src;
 if(!src||done.get(im)===src)return;
 if(cache.has(src)){const out=cache.get(src);done.set(im,out);if(src!==out)im.src=out;return}
 try{
 const c=document.createElement('canvas'),scale=Math.min(1,1200/Math.max(im.naturalWidth,im.naturalHeight));
 const w=c.width=Math.max(1,Math.round(im.naturalWidth*scale)),h=c.height=Math.max(1,Math.round(im.naturalHeight*scale));
 const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0,w,h);
 const p=ctx.getImageData(0,0,w,h).data;
 let l=w,t=h,r=-1,b=-1;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4;
 if(p[i+3]<32)continue;
 const mn=Math.min(p[i],p[i+1],p[i+2]),mx=Math.max(p[i],p[i+1],p[i+2]);
 if(mn>=240&&mx-mn<=15)continue;
 l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);}
 if(r<l||b<t){done.set(im,src);return}
 const pad=Math.max(2,Math.round(Math.max(r-l+1,b-t+1)*.035));
 l=Math.max(0,l-pad);r=Math.min(w-1,r+pad);t=Math.max(0,t-pad);b=Math.min(h-1,b+pad);
 if((r-l+1)>=w*.95&&(b-t+1)>=h*.95){cache.set(src,src);done.set(im,src);return}
 const out=document.createElement('canvas');out.width=r-l+1;out.height=b-t+1;out.getContext('2d').drawImage(c,l,t,out.width,out.height,0,0,out.width,out.height);
 const url=out.toDataURL('image/png');cache.set(src,url);cache.set(url,url);done.set(im,url);im.src=url;
 }catch(e){done.set(im,src)}
}
function bind(im){if(bound.has(im))return;bound.add(im);im.addEventListener('load',()=>crop(im));crop(im)}
function scan(){document.querySelectorAll(selector).forEach(bind)}
function init(){scan();const root=document.querySelector('#inicio .home-partners .loop-belt');if(root)new MutationObserver(scan).observe(root,{childList:true,subtree:true})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
</script></body>''', 1)



# Use the animated mascot in the existing SomosCoop header position; no legacy footer injection.
def _coopex_mascot_header(m):
    return m.group(1) + '<img class="somos-mascote-animado" src="data:image/gif;base64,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" alt="Mascote Somos Coop" decoding="async">' + m.group(2)
TEMPLATES['index.html'] = _site_re.sub(r'(<a\b[^>]*class="somos-wrap"[^>]*>\s*)<img\b[^>]*>(\s*</a>)', _coopex_mascot_header, TEMPLATES['index.html'], count=1)
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-somos-mascot-final">
html body.coopex-liquid.prism.luminous .topo .container.nav{overflow:visible!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{height:42px!important;width:72px!important;min-width:48px!important;position:relative!important;overflow:visible!important;align-self:center!important;background:none!important;border:0!important;box-shadow:none!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap img.somos-mascote-animado{position:absolute!important;left:50%!important;top:50%!important;transform:translate(-50%,-46%)!important;height:64px!important;width:64px!important;max-height:none!important;max-width:none!important;object-fit:contain!important;filter:none!important;opacity:1!important;mix-blend-mode:normal!important;z-index:40!important}
@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{width:45px!important;min-width:35px!important}html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap img.somos-mascote-animado{width:46px!important;height:46px!important}}
</style></body>''', 1)



# Seat the mascot at the lower edge of the header and align with the actual brand.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-mascot-seat-v2">
html body.coopex-liquid.prism.luminous .topo{overflow:visible!important;z-index:45!important}
html body.coopex-liquid.prism.luminous .topo .container.nav{position:relative!important;overflow:visible!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{position:absolute!important;left:var(--mascot-seat-x,180px)!important;top:auto!important;bottom:-24px!important;width:104px!important;height:104px!important;min-width:0!important;transform:none!important;z-index:40!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap img.somos-mascote-animado{position:static!important;width:100%!important;height:100%!important;transform:none!important;max-width:none!important;max-height:none!important;object-fit:contain!important}
@keyframes coopexMascotBrandGlow{0%,100%{filter:brightness(1)}50%{filter:brightness(1.24) drop-shadow(0 0 5px #80bcff)}}
.topo .coopex-brand-official.mascot-glow{animation:coopexMascotBrandGlow 650ms ease-in-out 2!important}
@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{width:66px!important;height:66px!important;bottom:-13px!important}}
@media(prefers-reduced-motion:reduce){.topo .coopex-brand-official.mascot-glow{animation:none!important}}
</style><script>
(()=>{const nav=document.querySelector('.topo .container.nav'),mascot=nav?.querySelector('a.somos-wrap'),logo=nav?.querySelector('.coopex-brand-official');if(!mascot||!logo)return;
function align(){const n=nav.getBoundingClientRect(),l=logo.getBoundingClientRect();nav.style.setProperty('--mascot-seat-x',Math.round(Math.max(0,l.right-n.left-8))+'px')}
align();window.addEventListener('load',align,{once:true});window.addEventListener('resize',align,{passive:true});if(document.fonts)document.fonts.ready.then(align);
})();
</script></body>''', 1)

# Smoothly blend the original mascot poses; synchronize the brand glow to the pointing pose.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-mascot-pose-motion">
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap img.somos-mascote-animado{visibility:hidden!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
</style><script>
(()=>{const wrap=document.querySelector('.topo .container.nav a.somos-wrap'),logo=document.querySelector('.topo .coopex-brand-official'),original=wrap?.querySelector('img.somos-mascote-animado');if(!original||!logo)return;
const sources=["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"];
const canvas=document.createElement('canvas');canvas.width=216;canvas.height=216;canvas.setAttribute('aria-hidden','true');const ctx=canvas.getContext('2d');wrap.appendChild(canvas);
const poses=sources.map(src=>{const im=new Image();im.src='data:image/gif;base64,'+src;return im});
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
Promise.all(poses.map(im=>im.decode())).then(()=>{const seq=[[0,0],[1000,0],[1400,1],[1800,2],[2200,3],[2600,4],[3100,5],[4600,5],[5100,6],[5600,0],[7500,0]];let start=null,glowing=false;
function draw(now){if(start===null)start=now;const t=reduced?0:(now-start)%7500;let j=0;while(j<seq.length-2&&t>=seq[j+1][0])j++;const [a,p]=seq[j],[b,q]=seq[j+1];let k=Math.max(0,Math.min(1,(t-a)/(b-a)));k=k*k*(3-2*k);ctx.clearRect(0,0,216,216);ctx.globalAlpha=1;ctx.drawImage(poses[p],0,0);if(p!==q){ctx.globalAlpha=k;ctx.drawImage(poses[q],0,0);ctx.globalAlpha=1}const point=!reduced&&t>=3100&&t<4600;if(point!==glowing){logo.classList.toggle('mascot-glow',point);glowing=point}if(!reduced)requestAnimationFrame(draw)}
requestAnimationFrame(draw);
}).catch(()=>{canvas.remove();original.style.setProperty('visibility','visible','important')});
})();
</script></body>''', 1)
