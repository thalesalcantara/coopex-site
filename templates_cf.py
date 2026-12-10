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
TEMPLATES['index.html'] = "<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><meta name=\"theme-color\" content=\"#edf6ff\"><link rel=\"canonical\" href=\"https://www.coopexentregas.com.br{{ canonical_path|default('/') }}\"><meta property=\"og:type\" content=\"website\"><meta property=\"og:title\" content=\"COOPEX Entregas | Natal/RN\"><meta property=\"og:description\" content=\"Cooperativa de entregas desde 2002. Soluções profissionais de motofrete para empresas e estabelecimentos em Natal/RN.\"><script type=\"application/ld+json\">{\"@context\":\"https://schema.org\",\"@type\":\"Organization\",\"name\":\"COOPEX Entregas\",\"url\":\"https://www.coopexentregas.com.br/\",\"foundingDate\":\"2002\",\"areaServed\":{\"@type\":\"City\",\"name\":\"Natal\"}}</script>\n  <title>{{ cfg.nome_cooperativa }} Entregas</title>\n  <meta name=\"description\" content=\"Site institucional da COOPEX Entregas. Soluções de entrega para empresas, restaurantes, farmácias e estabelecimentos.\">\n  <link rel=\"stylesheet\" href=\"{{ url_for('static', filename='style.css') }}\">\n</head>\n<body class=\"coopex-liquid crystal-light prism luminous\">\n  <header class=\"topo\">\n    <div class=\"container nav\">\n      <a class=\"brand tab-link{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\" href=\"/\" data-page=\"inicio\" aria-label=\"COOPEX Entregas\">\n        <img class=\"coopex-brand-official\" src=\"/static/img/coopex-oficial-v2.webp\" alt=\"COOPEX Entregas\" fetchpriority=\"high\" decoding=\"async\">\n      </a>\n\n      <div class=\"somos-wrap\">\n        <img src=\"/static/img/somos-coop-v2.png\" alt=\"Somos Coop\" decoding=\"async\">\n      </div>\n\n      <button class=\"menu-btn\" type=\"button\" onclick=\"document.body.classList.toggle('menu-open')\" aria-label=\"Abrir menu\" aria-controls=\"mainNavigation\" aria-expanded=\"false\">☰</button>\n\n      <nav class=\"links\" id=\"mainNavigation\" aria-label=\"Menu principal\">\n        <a class=\"tab-link{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\" href=\"/\" data-page=\"inicio\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"m3 10 9-7 9 7M5 9v12h5v-7h4v7h5V9\"/></svg><span>Início</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'sobre' %} active{% endif %}\" href=\"/sobre\" data-page=\"sobre\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><circle cx=\"12\" cy=\"9\" r=\"3\"/><path d=\"M5 19a7 7 0 0 1 14 0\"/></svg><span>Sobre</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'servicos' %} active{% endif %}\" href=\"/servicos\" data-page=\"servicos\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/></svg><span>Serviços</span></a>\n        \n        <a class=\"tab-link{% if pagina|default('inicio') == 'anuncie' %} active{% endif %}\" href=\"/anuncie\" data-page=\"anuncie\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"4\" y=\"7\" width=\"16\" height=\"14\" rx=\"2\"/><path d=\"M9 7V4h6v3m-3 11 4-5-4-2-4 2z\"/></svg><span>Divulgue sua marca</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'trabalhe' %} active{% endif %}\" href=\"/trabalhe\" data-page=\"trabalhe\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"7\" r=\"4\"/><path d=\"M4 21v-3a8 8 0 0 1 16 0v3z\"/></svg><span>Trabalhe conosco</span></a>\n        <a class=\"tab-link{% if pagina|default('inicio') == 'contato' %} active{% endif %}\" href=\"/contato\" data-page=\"contato\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 3h5l2 6-3 2a15 15 0 0 0 5 5l2-3 6 2v5c-9 4-21-8-17-17Z\"/></svg><span>Contato</span></a>\n      </nav>\n    </div>\n  </header>\n\n  <main>\n    {% with messages = get_flashed_messages(with_categories=true) %}\n      {% if messages %}\n      <div class=\"container site-flashes\">\n        {% for cat, msg in messages %}<div class=\"flash {{ cat }}\">{{ msg }}</div>{% endfor %}\n      </div>\n      {% endif %}\n    {% endwith %}\n\n    <section id=\"inicio\" class=\"page-section{% if pagina|default('inicio') == 'inicio' %} active{% endif %}\">\n      <div class=\"hero\">\n        <div class=\"container hero-container\">\n          <div class=\"hero-banner\">\n            {% if cfg.imagem_destaque %}\n              <img class=\"hero-bg\" src=\"{{ arquivo_url(cfg.imagem_destaque) }}\" alt=\"Imagem principal COOPEX\" fetchpriority=\"high\" decoding=\"async\">\n            {% else %}\n              <div class=\"hero-bg hero-placeholder-bg\">\n                <strong>Espaço para imagem principal grande</strong>\n                <span>Use no painel uma imagem horizontal de boa qualidade, de preferência 1600x900 ou maior.</span>\n              </div>\n            {% endif %}\n\n            <div class=\"hero-shade\"></div><div class=\"hero-prism-ribbon\" aria-hidden=\"true\"></div>\n\n            <div class=\"hero-copy\">\n              <span class=\"tag\">Cooperativa desde 2002 • Natal/RN</span>\n              <h1>{{ cfg.titulo_principal }}</h1>\n              <p>{{ cfg.subtitulo_principal }}</p>\n              <div class=\"actions\">\n                <button class=\"btn primary\" type=\"button\" onclick=\"abrirSolicitacao()\">Solicitar entrega</button>\n                <a class=\"btn secondary\" target=\"_blank\" rel=\"noopener\" href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\">Falar no WhatsApp</a>\n              </div>\n\n              <div class=\"selo-utilidade-box\">\n                <img src=\"{{ url_for('static', filename='selo.png') }}\" alt=\"Selo de Utilidade Pública Natal RN\">\n                <div>\n                  <strong>Utilidade Pública</strong>\n                  <p>A primeira cooperativa de motofretistas de Natal a obter o título de Utilidade Pública.</p>\n                </div>\n              </div>\n            </div>\n          </div>\n        </div>\n      </div>\n    <section id=\"avaliacoesGoogle\" class=\"home-reviews\" aria-label=\"Avaliações dos clientes\">\n      <div class=\"container reviews-grid\">\n        <div class=\"reviews-title\">\n          <span class=\"google-pill\"><strong>G</strong> Avaliações no Google</span>\n          <h2>O que os clientes dizem</h2>\n          <p>Conheça a experiência de quem utiliza nossos serviços. <a class=\"google-source\" href=\"https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN\" target=\"_blank\" rel=\"noopener\">Consultar nota e avaliações no Google ↗</a></p>\n        </div>\n\n        <div class=\"reviews-cards\">\n          {% if avaliacoes %}\n            {% for a in avaliacoes[:3] %}\n            <a class=\"review-card\" {% if a.link and a.link != '#' %}href=\"{{ a.link }}\" target=\"_blank\" rel=\"noopener\"{% else %}href=\"javascript:void(0)\"{% endif %}>\n              <div class=\"review-top\">\n                {% if a.foto %}\n                <img class=\"avatar-google-img\" src=\"{{ arquivo_url(a.foto) }}\" alt=\"{{ a.nome }}\">\n                {% else %}\n                <div class=\"avatar-google\">{{ a.nome[:1].upper() }}</div>\n                {% endif %}\n                <div>\n                  <strong>{{ a.nome }}</strong>\n                  {% if a.empresa %}<small>{{ a.empresa }}</small>{% endif %}\n                </div>\n                <span class=\"g-mark\">G</span>\n              </div>\n              <div class=\"stars\">\n                {% for i in range(a.nota) %}★{% endfor %}{% for i in range(5 - a.nota) %}☆{% endfor %}\n              </div>\n              <p>{{ a.comentario }}</p>\n              {% if a.data_avaliacao %}<small class=\"review-date\">{{ a.data_avaliacao }}</small>{% endif %}\n            </a>\n            {% endfor %}\n          {% else %}\n            <a class=\"review-card\" href=\"https://www.google.com/maps/search/?api=1&amp;query=COOPEX%20Entregas%20Natal%20RN\" target=\"_blank\" rel=\"noopener\"><strong>Consulte nosso perfil no Google</strong><p>Confira as avaliações diretamente na fonte.</p></a>\n          {% endif %}\n        </div>\n      </div>\n    </section>\n{% if parceiros %}<section class=\"home-partners container\" aria-label=\"Empresas parceiras\"><div class=\"partners-heading\"><div><span class=\"eyebrow\">CONEXÕES QUE GERAM CONFIANÇA</span><h2>Empresas que caminham com a COOPEX</h2></div><button type=\"button\" class=\"see-partners\" onclick=\"document.getElementById('allPartners').showModal()\">Todos os parceiros ↗</button></div><div class=\"partner-loop-shell\"><button class=\"loop-arrow loop-prev\" type=\"button\" aria-label=\"Parceiro anterior\">‹</button><div class=\"home-partner-track\" tabindex=\"0\" aria-label=\"Vitrine de parceiros, deslize para ver mais\"><div class=\"loop-belt\"><div class=\"loop-set\">{% for p in parceiros %}<a class=\"home-partner\" href=\"{{ url_for('parceiro_ir', partner_id=p.id) }}\" target=\"_blank\" rel=\"noopener\" title=\"{{ p.nome }}\">{% if p.logo %}<img class=\"partner-transparent\" src=\"{{ arquivo_url(p.logo) }}\" alt=\"{{ p.nome }}\" loading=\"lazy\" decoding=\"async\">{% else %}<strong>{{ p.nome[:2].upper() }}</strong>{% endif %}<span>{{ p.nome }}</span></a>{% endfor %}</div></div></div><button class=\"loop-arrow loop-next\" type=\"button\" aria-label=\"Próximo parceiro\">›</button></div></section>{% endif %}\n    </section>\n\n    <section id=\"sobre\" class=\"page-section{% if pagina|default('inicio') == 'sobre' %} active{% endif %}\">\n      <div class=\"secao\">\n        <div class=\"container two-col\">\n          <div>\n            <span class=\"tag azul\">Quem somos</span>\n            <h2>Mais de 20 anos atuando com entregas</h2>\n            <div class=\"texto-sobre-admin\">{{ cfg.texto_sobre }}</div><button class=\"about-open\" type=\"button\" aria-label=\"Ler história completa da COOPEX\" onclick=\"document.getElementById('historiaCompleta').showModal()\">Ler história completa</button>\n          </div>\n          <div class=\"stats stats-modern\">\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">🏛️</span>\n              <strong>Desde 2002</strong>\n              <small>Mais de 20 anos de atuação em Natal/RN</small>\n            </div>\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">🛵</span>\n              <strong>100 cooperados</strong>\n              <small>Quadro social formado por motofretistas cooperados</small>\n            </div>\n            <div class=\"stat-card\">\n              <span class=\"stat-icon\">⭐</span>\n              <strong>Utilidade Pública</strong>\n              <small>Reconhecimento institucional em Natal/RN</small>\n            </div>\n          </div>\n        </div>\n\n        <div class=\"info-grid-site\">\n          <article>\n            <h3>Fardamento</h3>\n            <p>{{ cfg.fardamento_info }}</p>\n          </article>\n          <article>\n            <h3>Horário de atendimento</h3>\n            <p>{{ cfg.horario_atendimento }}</p>\n          </article>\n          <article>\n            <h3>Quadro social</h3>\n            <p>{{ cfg.quadro_social }}</p>\n          </article>\n        </div>\n      </div>\n    </section>\n\n    <dialog id=\"historiaCompleta\" class=\"glass-dialog\" aria-label=\"História completa da COOPEX\">\n      <div class=\"glass-dialog-top\"><strong>História da COOPEX</strong><button type=\"button\" onclick=\"document.getElementById('historiaCompleta').close()\" aria-label=\"Fechar\">✕</button></div>\n      <div class=\"glass-dialog-content\">{{ cfg.texto_sobre }}</div>\n    </dialog>\n\n    <section id=\"servicos\" class=\"page-section{% if pagina|default('inicio') == 'servicos' %} active{% endif %}\">\n      <div class=\"secao soft\">\n        <div class=\"container\">\n          <div class=\"center\">\n            <span class=\"tag verde\">Soluções</span>\n            <h2>Serviços profissionais</h2>\n            <p>Serviços de motofrete profissional para empresas, restaurantes, farmácias e escritórios em Natal e Grande Natal.</p>\n          </div>\n          <div class=\"cards\">\n            <article class=\"card\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><rect x=\"10\" y=\"7\" width=\"28\" height=\"34\" rx=\"5\"/><path d=\"M17 16h14M17 23h14M17 30h8\"/><path d=\"m29 7 9 9\"/></svg></div>\n              <h3>Serviço Office</h3><p class=\"service-intro\">Documentos, coleta de malotes e demandas empresariais com atendimento organizado.</p>\n              <ul>\n                <li>Bancários, cartórios e escritórios</li>\n                <li>Coleta de malotes e documentos</li>\n                <li>Serviços empresariais</li>\n                <li>Serviços avulsos em geral</li>\n              </ul>\n            </article>\n            <article class=\"card\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><circle cx=\"12\" cy=\"35\" r=\"6\"/><circle cx=\"36\" cy=\"35\" r=\"6\"/><path d=\"M12 35l8-16h8l8 16M15 19h13M28 19l-4-9h8M19 35h11\"/><rect x=\"5\" y=\"10\" width=\"12\" height=\"9\" rx=\"2\"/></svg></div>\n              <h3>Serviço Delivery</h3><p class=\"service-intro\">Entregas comerciais para estabelecimentos, com opções avulsas e contratos.</p>\n              <ul>\n                <li>Pizzarias e hamburguerias</li>\n                <li>Restaurantes e farmácias</li>\n                <li>Mercados e bancos de sangue</li>\n                <li>Distribuidoras e empresas</li>\n              </ul>\n            </article>\n            <article class=\"card destaque\">\n              <div class=\"card-icon\"><svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.3\"><path d=\"M24 5 40 12v12c0 10-7 16-16 20C15 40 8 34 8 24V12Z\"/><path d=\"m15 24 6 6 12-13\"/></svg></div>\n              <h3>Por que contratar?</h3><p class=\"service-intro\">A estrutura cooperativa oferece organização, identificação e apoio operacional.</p>\n              <ul>\n                <li>Cooperados fardados</li>\n                <li>Suporte operacional</li>\n                <li>Substituição em caso de ausência</li>\n                <li>Entregador fixo ou entrega avulsa</li>\n              </ul>\n            </article>\n          </div>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"anuncie\" class=\"page-section{% if pagina|default('inicio') == 'anuncie' %} active{% endif %}\">\n      <div class=\"secao soft anuncie-section\">\n        <div class=\"container\">\n          <div class=\"center\">\n            <span class=\"tag verde\">Publicidade nos baús</span>\n            <h2>{{ cfg.anuncio_titulo }}</h2>\n            <p>{{ cfg.anuncio_texto }}</p>\n          </div>\n\n          <div class=\"bau-ads-grid\">\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_frente %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_frente) }}\" alt=\"Baú frente\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Esquerda</div>\n              {% endif %}\n              <strong>Lateral esquerda do baú</strong>\n            </article>\n\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_lado %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_lado) }}\" alt=\"Baú lateral\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Traseira</div>\n              {% endif %}\n              <strong>Traseira do baú</strong>\n            </article>\n\n            <article class=\"bau-ad-card\">\n              {% if cfg.anuncio_bau_traseira %}\n                <img src=\"{{ arquivo_url(cfg.anuncio_bau_traseira) }}\" alt=\"Baú traseira\">\n              {% else %}\n                <div class=\"bau-ad-placeholder\">Foto do baú - Direita</div>\n              {% endif %}\n              <strong>Lateral direita do baú</strong>\n            </article>\n          </div>\n\n          <div class=\"anuncio-info-grid\">\n            <article>\n              <h3>Dimensões do adesivo</h3>\n              <p>{{ cfg.anuncio_dimensoes }}</p>\n            </article>\n            <article>\n              <h3>Pontos mensais</h3>\n              <p>{{ cfg.anuncio_pontos_mensais }}</p>\n            </article>\n            <article>\n              <h3>Abrangência da propaganda</h3>\n              <p>{{ cfg.anuncio_abrangencia }}</p>\n            </article>\n          </div>\n\n          <div class=\"anuncio-cta\">\n            <h3>Coloque sua marca em movimento</h3>\n            <p>A COOPEX pode divulgar sua empresa nos baús dos cooperados, aumentando a exposição da sua marca nas rotas de entrega.</p>\n            <a class=\"btn primary\" target=\"_blank\" rel=\"noopener\" href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\">Quero anunciar minha marca</a>\n          </div>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"trabalhe\" class=\"page-section{% if pagina|default('inicio') == 'trabalhe' %} active{% endif %}\">\n      <div class=\"secao\">\n        <div class=\"container trabalhe-grid\">\n          <div class=\"work-info\"><div class=\"work-intro\">\n            <span class=\"tag azul\">Trabalhe conosco</span>\n            <h2>Envie seu currículo para a COOPEX</h2>\n            <p>Para realizar o cadastro, o candidato deve ter <strong>21 anos ou mais</strong> e possuir <strong>CNH definitiva há, no mínimo, 2 anos</strong>, com observação de <strong>atividade remunerada (EAR)</strong>. <strong>Não serão aceitas permissões para dirigir.</strong></p>\n\n            </div><div class=\"bau-box\">\n              <h3>Baú recomendado</h3><span class=\"bau-subtitle\">Fibra branca de 95 litros, conforme o padrão da COOPEX.</span>\n              {% if cfg.foto_bau %}\n                <img class=\"bau-img\" src=\"{{ arquivo_url(cfg.foto_bau) }}\" alt=\"Foto do baú recomendado\">\n              {% else %}\n                <div class=\"bau-placeholder\">Espaço para foto do baú</div>\n              {% endif %}\n              <div class=\"bau-details\">\n                <p><strong>Dimensões:</strong> {{ cfg.bau_dimensoes }}</p>\n                <p><strong>Cor:</strong> {{ cfg.bau_cor }}</p>\n              </div>\n            </div>\n\n            <details class=\"docs-box\" open>\n              <summary>Documentos necessários para entrevista <span>Ver lista completa</span></summary>\n              <ul class=\"docs-list\">\n                {% set docs = cfg.documentos_entrevista.replace(';', '\\n') %}\n                {% for doc in docs.split('\\n') if doc.strip() %}\n                  <li>{{ doc.strip() }}</li>\n                {% endfor %}\n              </ul>\n            </details>\n          </div>\n\n          <form class=\"work-form\" method=\"post\" enctype=\"multipart/form-data\" action=\"{{ url_for('enviar_curriculo') }}\">\n            <h3><span class=\"form-symbol\" aria-hidden=\"true\">♙</span> Cadastro do candidato</h3>\n\n            <label>Nome completo\n              <input name=\"nome_completo\" required autocomplete=\"name\">\n            </label>\n\n            <label>Data de nascimento\n              <input name=\"data_nascimento\" type=\"date\" required>\n            </label>\n\n            <label>Grau de escolaridade\n              <select name=\"escolaridade\" required>\n                <option value=\"\">Selecione</option>\n                <option>Ensino fundamental incompleto</option>\n                <option>Ensino fundamental completo</option>\n                <option>Ensino médio incompleto</option>\n                <option>Ensino médio completo</option>\n                <option>Ensino superior incompleto</option>\n                <option>Ensino superior completo</option>\n              </select>\n            </label>\n\n            <label>E-mail\n              <input name=\"email\" type=\"email\" required autocomplete=\"email\">\n            </label>\n\n            <label>Currículo\n              <input name=\"curriculo\" type=\"file\" accept=\".pdf,.doc,.docx,image/*\" required>\n            </label>\n\n            <label class=\"check-line\">\n              <input name=\"atividade_remunerada\" type=\"checkbox\" required>\n              <span>Confirmo que possuo atividade remunerada na CNH.</span>\n            </label>\n\n            <button class=\"btn primary full\" type=\"submit\">Enviar currículo</button>\n            <small class=\"form-note\">O sistema bloqueia envio para menor de 21 anos ou sem atividade remunerada marcada.</small>\n          </form>\n        </div>\n      </div>\n    </section>\n\n    <section id=\"contato\" class=\"page-section{% if pagina|default('inicio') == 'contato' %} active{% endif %}\">\n      <div class=\"secao contato\">\n        <div class=\"container contato-grid\">\n          <div>\n            <span class=\"tag azul\">Contato</span>\n            <h2>Fale com a COOPEX</h2>\n            <p>Todos os canais ficam organizados para o cliente entrar em contato rapidamente.</p>\n            <div class=\"contact-list\">\n              <a href=\"https://wa.me/55{{ cfg.whatsapp|replace(' ', '')|replace('(', '')|replace(')', '')|replace('-', '') }}\" target=\"_blank\" rel=\"noopener\"><span>☎</span><strong>WhatsApp</strong><small>{{ cfg.telefone }}</small></a>\n              <a href=\"https://instagram.com/{{ cfg.instagram|replace('@','') }}\" target=\"_blank\" rel=\"noopener\"><span>◎</span><strong>Instagram</strong><small>@{{ cfg.instagram|replace('@','') }}</small></a>\n              <a href=\"mailto:{{ cfg.email }}\"><span>✉</span><strong>E-mail</strong><small>{{ cfg.email }}</small></a>\n              <div><span>📍</span><strong>Endereço</strong><small>{{ cfg.endereco }}</small></div>\n            </div>\n          </div>\n          <div class=\"contato-card\">\n            <h3>Atendimento comercial</h3>\n            <p>Solicite uma proposta para contratação de entregador fixo, entregas e operações personalizadas.</p>\n            <button class=\"btn primary full\" type=\"button\" onclick=\"abrirSolicitacao()\">Solicitar entrega agora</button>\n          </div>\n\n          <div class=\"mapa-card\">\n            <iframe\n              src=\"{{ cfg.mapa_embed_url }}\"\n              loading=\"lazy\"\n              referrerpolicy=\"no-referrer-when-downgrade\"\n              title=\"Mapa da COOPEX\">\n            </iframe>\n          </div>\n        </div>\n      </div>\n    </section>\n  </main><dialog class=\"glass-dialog all-partners-dialog\" id=\"allPartners\"><div class=\"glass-dialog-top\"><strong>Empresas parceiras COOPEX</strong><button type=\"button\" onclick=\"this.closest('dialog').close()\" aria-label=\"Fechar\">✕</button></div><div class=\"home-partner-track\" tabindex=\"0\" aria-label=\"Vitrine de parceiros, deslize para ver mais\">{% for p in parceiros %}<a class=\"home-partner\" href=\"{{ url_for('parceiro_ir', partner_id=p.id) }}\" target=\"_blank\" rel=\"noopener\" title=\"{{ p.nome }}\">{% if p.logo %}<img class=\"partner-transparent\" src=\"{{ arquivo_url(p.logo) }}\" alt=\"{{ p.nome }}\" loading=\"lazy\" decoding=\"async\">{% else %}<strong>{{ p.nome[:2].upper() }}</strong>{% endif %}<span>{{ p.nome }}</span></a>{% endfor %}</div></dialog>\n\n  \n\n  <div id=\"modalSolicitacao\" class=\"modal-solicitacao\" aria-hidden=\"true\">\n    <div class=\"modal-card\">\n      <div class=\"iframe-top\">\n        <strong>Sistema de solicitação COOPEX</strong>\n        <div>\n          <a class=\"mini-link\" target=\"_blank\" rel=\"noopener\" href=\"{{ cfg.link_solicitar_entrega }}\">Abrir em nova aba</a>\n          <button class=\"mini-btn\" type=\"button\" onclick=\"fecharSolicitacao()\">Fechar</button>\n        </div>\n      </div>\n      <iframe id=\"iframeSolicitacao\" data-src=\"{{ cfg.link_solicitar_entrega }}\" title=\"Solicitar entrega COOPEX\"></iframe>\n    </div>\n  </div>\n\n  <footer class=\"footer-royal\">\n    <div class=\"container footer-royal-grid\">\n      <a class=\"footer-policy\" href=\"{{ url_for('politica_privacidade') }}\">\n        PRIVACIDADE E SEGURANÇA\n      </a>\n\n      <div class=\"footer-logos\">\n        <img class=\"footer-logo-coopex\" src=\"/static/img/coopex-oficial-v2.webp\" alt=\"COOPEX Entregas\">\n        <img class=\"footer-logo-somos\" src=\"/static/img/somos-coop-v2.png\" alt=\"Somos Coop\">\n      </div>\n\n      <div class=\"footer-end\"><span class=\"footer-copy\">© COOPEX Entregas • Desde 2002<br>Todos os direitos reservados</span><button class=\"floating-delivery\" type=\"button\" onclick=\"abrirSolicitacao()\" aria-label=\"Solicitar entrega\">\n    <span>🛵</span>\n    <strong>Solicitar entrega</strong>\n  </button></div>\n    </div>\n  </footer>\n\n  <script src=\"{{ url_for('static', filename='site.js') }}\"></script>\n\n  <style>\n\n\n\n    .texto-sobre-admin{\n      text-align:justify;\n      text-justify:inter-word;\n      white-space:pre-line;\n      line-height:1.78;\n      color:#40546f;\n      font-size:18px;\n      max-width:780px;\n    }\n\n    .texto-sobre-admin::first-line{\n      font-weight:900;\n      color:#062a59;\n    }\n\n    .stats-modern{\n      display:grid;\n      gap:16px;\n    }\n\n    .stats-modern .stat-card{\n      position:relative;\n      overflow:hidden;\n      min-height:128px;\n      border-radius:28px;\n      padding:22px 22px 20px 86px;\n      background:linear-gradient(135deg,#ffffff 0%,#f2f8ff 100%);\n      border:1px solid #d7e8ff;\n      box-shadow:0 16px 34px rgba(3,37,92,.10);\n    }\n\n    .stats-modern .stat-card::before{\n      content:\"\";\n      position:absolute;\n      inset:0 auto 0 0;\n      width:7px;\n      background:linear-gradient(180deg,#0047b8,#00b86b);\n    }\n\n    .stats-modern .stat-icon{\n      position:absolute;\n      left:22px;\n      top:24px;\n      width:46px;\n      height:46px;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      border-radius:16px;\n      background:#e8f2ff;\n      color:#0047b8;\n      font-size:25px;\n      box-shadow:inset 0 0 0 1px #d7e8ff;\n    }\n\n    .stats-modern .stat-card strong{\n      display:block;\n      font-size:25px;\n      line-height:1.1;\n      color:#0047b8;\n      margin-bottom:7px;\n      letter-spacing:-.3px;\n    }\n\n    .stats-modern .stat-card small{\n      display:block;\n      color:#4b6382;\n      font-size:15px;\n      line-height:1.42;\n      font-weight:800;\n    }\n\n\n    .footer-royal{\n      background:linear-gradient(90deg,#003c9e,#0057d9);\n      color:#fff;\n      border-top:1px solid rgba(255,255,255,.18);\n      padding:14px 0;\n      box-shadow:0 -8px 24px rgba(3,37,92,.16);\n    }\n\n    .footer-royal-grid{\n      display:grid;\n      grid-template-columns:1fr auto 1fr;\n      align-items:center;\n      gap:18px;\n      min-height:54px;\n    }\n\n    .footer-policy{\n      justify-self:start;\n      color:#fff;\n      font-weight:800;\n      font-size:12px;\n      text-align:left;\n      line-height:1.25;\n      opacity:.96;\n    }\n\n    .footer-policy:hover{\n      text-decoration:underline;\n    }\n\n    .footer-logos{\n      justify-self:center;\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      gap:16px;\n    }\n\n    .footer-logo-somos{\n      height:34px;\n      width:auto;\n      object-fit:contain;\n      display:block;\n      filter:drop-shadow(0 3px 8px rgba(0,0,0,.22));\n    }\n\n    .footer-logo-coopex{\n      height:42px;\n      width:auto;\n      object-fit:contain;\n      display:block;\n      filter:drop-shadow(0 4px 8px rgba(0,0,0,.28));\n    }\n\n    .footer-copy{\n      justify-self:end;\n      color:#fff;\n      font-size:13px;\n      font-weight:700;\n      text-align:right;\n      white-space:nowrap;\n      opacity:.96;\n    }\n\n    .selo-utilidade-box{\n      margin-top:22px;\n      display:flex;\n      align-items:center;\n      gap:14px;\n      width:min(100%,560px);\n      padding:14px 16px;\n      border-radius:22px;\n      background:rgba(255,255,255,.86);\n      border:1px solid rgba(0,71,184,.14);\n      box-shadow:0 16px 32px rgba(3,37,92,.12);\n      backdrop-filter:blur(7px);\n    }\n\n    .selo-utilidade-box img{\n      width:92px;\n      height:92px;\n      object-fit:contain;\n      flex:0 0 auto;\n      filter:drop-shadow(0 8px 12px rgba(0,0,0,.18));\n    }\n\n    .selo-utilidade-box strong{\n      display:block;\n      color:#003c9e;\n      font-size:18px;\n      line-height:1.1;\n      font-weight:900;\n      text-transform:uppercase;\n      letter-spacing:.4px;\n      margin-bottom:5px;\n    }\n\n    .selo-utilidade-box p{\n      margin:0;\n      color:#0b2d5d;\n      font-size:15px;\n      line-height:1.35;\n      font-weight:800;\n    }\n\n    .partner-carousel-area{\n      position:relative;\n      display:grid;\n      grid-template-columns:60px minmax(0,1fr) 60px;\n      align-items:center;\n      gap:12px;\n      margin-top:24px;\n      width:100%;\n    }\n\n    .partner-carousel{\n      overflow-x:auto !important;\n      overflow-y:hidden !important;\n      scroll-behavior:smooth;\n      scrollbar-width:none;\n      -ms-overflow-style:none;\n      padding:30px 18px !important;\n      cursor:grab;\n      user-select:none;\n    }\n\n    .partner-carousel::-webkit-scrollbar{\n      display:none;\n    }\n\n    .partner-carousel.dragging{\n      cursor:grabbing;\n      scroll-behavior:auto;\n    }\n\n    .partner-carousel .partner-track{\n      animation:none !important;\n      transform:none !important;\n      display:flex !important;\n      flex-wrap:nowrap !important;\n      gap:30px !important;\n      width:max-content !important;\n      min-width:max-content !important;\n    }\n\n    .partner-carousel .partner{\n      flex:0 0 380px !important;\n      width:380px !important;\n      min-width:380px !important;\n      min-height:280px !important;\n      padding:30px !important;\n      border-radius:30px !important;\n      display:flex !important;\n      align-items:center !important;\n      justify-content:center !important;\n      box-shadow:0 16px 34px rgba(3,37,92,.14) !important;\n      transition:transform .18s ease, box-shadow .18s ease;\n    }\n\n    .partner-carousel .partner:hover{\n      transform:translateY(-5px) scale(1.02);\n      box-shadow:0 24px 48px rgba(3,37,92,.20) !important;\n    }\n\n    .partner-carousel .partner img{\n      max-width:320px !important;\n      max-height:170px !important;\n      width:auto !important;\n      height:auto !important;\n      object-fit:contain !important;\n      pointer-events:none;\n    }\n\n    .partner-carousel .partner-placeholder{\n      width:150px !important;\n      height:150px !important;\n      border-radius:32px !important;\n      font-size:44px !important;\n      pointer-events:none;\n    }\n\n    .partner-carousel .partner span{\n      font-size:18px !important;\n      font-weight:900 !important;\n      margin-top:12px;\n      text-align:center;\n      pointer-events:none;\n    }\n\n    .partner-arrow{\n      width:56px;\n      height:56px;\n      border-radius:50%;\n      border:1px solid #dbeafe;\n      background:#fff;\n      color:#0047b8;\n      font-size:40px;\n      line-height:1;\n      font-weight:900;\n      cursor:pointer;\n      box-shadow:0 12px 28px rgba(3,37,92,.16);\n      display:flex;\n      align-items:center;\n      justify-content:center;\n      z-index:20;\n      transition:transform .15s ease, background .15s ease, color .15s ease;\n    }\n\n    .partner-arrow:hover{\n      background:#0047b8;\n      color:#fff;\n      transform:scale(1.07);\n    }\n\n    @media(max-width:760px){\n\n\n      .texto-sobre-admin{\n        font-size:16px;\n        line-height:1.68;\n      }\n\n      .stats-modern .stat-card{\n        min-height:auto;\n        padding:18px 18px 18px 74px;\n      }\n\n      .stats-modern .stat-icon{\n        left:18px;\n        top:18px;\n        width:42px;\n        height:42px;\n        font-size:22px;\n      }\n\n      .stats-modern .stat-card strong{\n        font-size:21px;\n      }\n\n      .stats-modern .stat-card small{\n        font-size:14px;\n      }\n\n\n      .footer-royal-grid{\n        grid-template-columns:1fr;\n        justify-items:center;\n        text-align:center;\n        gap:10px;\n      }\n\n      .footer-policy{\n        justify-self:center;\n        text-align:center;\n        font-size:11px;\n      }\n\n      .footer-logos{\n        justify-self:center;\n        justify-content:center;\n        min-width:0;\n      }\n\n      .footer-logo-somos{\n        height:30px;\n      }\n\n      .footer-logo-coopex{\n        height:38px;\n      }\n\n      .footer-copy{\n        justify-self:center;\n        text-align:center;\n        white-space:normal;\n        font-size:12px;\n      }\n\n\n      .selo-utilidade-box{\n        align-items:flex-start;\n        padding:12px;\n        gap:10px;\n      }\n\n      .selo-utilidade-box img{\n        width:70px;\n        height:70px;\n      }\n\n      .selo-utilidade-box strong{\n        font-size:15px;\n      }\n\n      .selo-utilidade-box p{\n        font-size:13px;\n      }\n\n      .partner-carousel-area{\n        grid-template-columns:44px minmax(0,1fr) 44px;\n        gap:6px;\n      }\n\n      .partner-carousel{\n        padding:20px 8px !important;\n      }\n\n      .partner-carousel .partner{\n        flex-basis:260px !important;\n        width:260px !important;\n        min-width:260px !important;\n        min-height:210px !important;\n        padding:20px !important;\n      }\n\n      .partner-carousel .partner img{\n        max-width:220px !important;\n        max-height:120px !important;\n      }\n\n      .partner-carousel .partner span{\n        font-size:15px !important;\n      }\n\n      .partner-arrow{\n        width:42px;\n        height:42px;\n        font-size:30px;\n      }\n    }\n  </style>\n\n  <script>\n    (function(){\n      let autoParceiros = null;\n\n      function carousel(){\n        return document.getElementById('partnerCarousel');\n      }\n\n      function track(){\n        return document.getElementById('partnerTrack');\n      }\n\n      function passo(){\n        const car = carousel();\n        if (!car) return 420;\n\n        const card = car.querySelector('.partner');\n        if (!card) return 420;\n\n        const gap = parseFloat(getComputedStyle(track()).columnGap) || 13;\n        return card.getBoundingClientRect().width + gap;\n      }\n\n      function mover(direcao){\n        const car = carousel();\n        if (!car) return;\n\n        pararAuto();\n        car.scrollBy({\n          left: direcao * passo(),\n          behavior: 'smooth'\n        });\n\n        setTimeout(iniciarAuto, 2500);\n      }\n\n      function pararAuto(){\n        if (autoParceiros) {\n          clearInterval(autoParceiros);\n          autoParceiros = null;\n        }\n      }\n\n      function iniciarAuto(){\n        const car = carousel();\n        const tr = track();\n        if (!car || !tr || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;\n\n        pararAuto();\n\n        autoParceiros = setInterval(function(){\n          if (document.hidden || !car.closest('.page-section').classList.contains('active') || car.matches(':hover') || car.contains(document.activeElement)) return;\n          const metade = tr.scrollWidth / 2;\n\n          if (metade > 0 && car.scrollLeft >= metade) {\n            car.scrollLeft = car.scrollLeft - metade;\n          } else {\n            car.scrollLeft += 1;\n          }\n        }, 35);\n      }\n\n      function iniciarArraste(){\n        const car = carousel();\n        if (!car) return;\n\n        let down = false;\n        let startX = 0;\n        let startScroll = 0;\n        let moved = false;\n\n        car.addEventListener('mousedown', function(e){\n          down = true;\n          moved = false;\n          startX = e.pageX;\n          startScroll = car.scrollLeft;\n          car.classList.add('dragging');\n          pararAuto();\n        });\n\n        window.addEventListener('mousemove', function(e){\n          if (!down) return;\n          const dx = e.pageX - startX;\n          if (Math.abs(dx) > 5) moved = true;\n          car.scrollLeft = startScroll - dx;\n        });\n\n        window.addEventListener('mouseup', function(){\n          if (!down) return;\n          down = false;\n          car.classList.remove('dragging');\n          setTimeout(iniciarAuto, 2500);\n        });\n\n        car.addEventListener('click', function(e){\n          if (moved) {\n            e.preventDefault();\n            e.stopPropagation();\n          }\n        }, true);\n\n        car.addEventListener('mouseenter', pararAuto);\n        car.addEventListener('mouseleave', iniciarAuto);\n      }\n\n      document.addEventListener('DOMContentLoaded', function(){\n        const left = document.querySelector('.partner-arrow-left');\n        const right = document.querySelector('.partner-arrow-right');\n\n        if (left) {\n          left.addEventListener('click', function(e){\n            e.preventDefault();\n            e.stopPropagation();\n            mover(-1);\n          });\n        }\n\n        if (right) {\n          right.addEventListener('click', function(e){\n            e.preventDefault();\n            e.stopPropagation();\n            mover(1);\n          });\n        }\n\n        iniciarArraste();\n        iniciarAuto();\n      });\n    })();\n  </script>\n\n<script>\ndocument.addEventListener('DOMContentLoaded', () => {\n  const navigation = document.querySelector('#mainNavigation');\n  document.querySelectorAll('.tab-link').forEach(link => link.addEventListener('click', () => {\n    document.body.classList.remove('menu-open');\n  }));\n  document.addEventListener('click', event => {\n    if (document.body.classList.contains('menu-open') && !event.target.closest('.nav')) {\n      document.body.classList.remove('menu-open');\n    }\n  });\n  document.addEventListener('keydown', event => {\n    if (event.key === 'Escape') document.body.classList.remove('menu-open');\n  });\n});\n</script>\n<style id=\"coopex-premium-glass-2026\">\n\n/* COOPEX Liquid Glass – design editorial 2026; preserva conteúdo e recursos originais */\n:root{--ink:#0b2850;--sub:#4b688b;--royal:#0752b7;--emerald:#04b678;--mist:#eff7ff;--pane:rgba(255,255,255,.76);--hair:rgba(255,255,255,.91);--shadow:0 22px 64px rgba(15,68,127,.10)}\nhtml{scroll-behavior:smooth}\nbody{background:radial-gradient(ellipse at 3% 12%,rgba(99,181,243,.18),transparent 35%),radial-gradient(ellipse at 95% 25%,rgba(20,189,139,.12),transparent 29%),linear-gradient(135deg,#f6fbff,#eaf5ff 65%,#f4fdfb);font-family:Inter,system-ui,-apple-system,\"Segoe UI\",sans-serif;color:var(--ink);overflow-x:hidden}\nbody:before{position:fixed;inset:0;pointer-events:none;background:linear-gradient(130deg,transparent 20%,rgba(255,255,255,.15) 49%,transparent 70%);content:\"\";z-index:-1}\n.topo{position:sticky;top:0;z-index:100;background:rgba(255,255,255,.74)!important;border-bottom:1px solid rgba(255,255,255,.95);box-shadow:0 6px 30px rgba(16,74,131,.075)!important;backdrop-filter:blur(26px) saturate(170%);-webkit-backdrop-filter:blur(26px) saturate(170%)}\n.container{width:min(1500px,calc(100% - 56px))}\n.nav{min-height:72px!important;display:grid!important;grid-template-columns: minmax(160px,235px) minmax(90px,125px) minmax(0,1fr);gap:14px;align-items:center;padding:6px 0!important}\n.brand{min-width:0!important;justify-content:start!important;background:transparent!important}\n.brand img{height:55px!important;width:auto!important;max-width:210px!important;filter:drop-shadow(0 6px 12px rgba(13,68,120,.12))!important;object-fit:contain!important}\n.somos-wrap{position:static!important;transform:none!important;left:auto!important;top:auto!important;pointer-events:none!important;justify-self:center}\n.somos-wrap img{height:44px!important;width:auto!important;max-width:115px!important;filter:none!important}\n.links{padding:0!important;margin:0!important;gap:2px!important;min-width:0;display:flex;justify-content:flex-end}\n.links :is(button,a){border:1px solid transparent!important;border-radius:12px!important;background:transparent!important;color:#284c77!important;font-weight:700!important;font-size:clamp(11px,.82vw,13px)!important;line-height:1.2!important;padding:11px 9px!important;white-space:nowrap;transition:background .18s,box-shadow .18s}\n.links :is(button,a):hover,.links :is(button,a).active{background:rgba(255,255,255,.97)!important;border-color:#dae9fa!important;color:#0751b5!important;box-shadow:0 4px 14px rgba(11,77,140,.08)}\n.menu-btn{background:rgba(255,255,255,.83)!important;color:#0b4eac!important;border:1px solid #dae8f7!important}\nmain{min-height:0}\n.page-section{min-height:0!important}\n.secao,.hero,.home-reviews{background:transparent!important;padding:clamp(15px,2vw,26px) 0!important}\n.hero{padding:14px 0 5px!important}\n.hero-banner{height:clamp(360px,57vh,650px)!important;min-height:0!important;border:1px solid rgba(255,255,255,.95)!important;border-radius:29px!important;box-shadow:var(--shadow)!important;overflow:hidden}\n.hero-shade{background:linear-gradient(90deg,rgba(246,251,255,.99),rgba(246,251,255,.95) 27%,rgba(242,250,255,.66) 51%,rgba(242,250,255,.07) 80%)!important}\n.hero-copy{width:min(600px,53%)!important;height:100%!important;min-height:0!important;justify-content:center!important;padding:clamp(22px,3vw,46px)!important}\n.hero-copy h1{font-size:clamp(31px,3.3vw,54px)!important;letter-spacing:-1.7px!important;line-height:1.05!important;margin:11px 0!important;font-weight:820}\n.hero-copy>p{font-size:clamp(13px,1.02vw,16px)!important;line-height:1.48!important;margin-bottom:16px!important;max-width:510px}\n.tag{background:rgba(255,255,255,.75)!important;border:1px solid rgba(198,219,242,.75)!important;font-weight:700!important;color:#0b55ae!important}\n.btn{border-radius:14px!important;min-height:44px!important;padding:11px 18px!important;font-weight:750!important;transition:transform .18s,box-shadow .18s}\n.btn:hover{transform:translateY(-2px)}\n.btn.primary{background:linear-gradient(145deg,#02bb81,#059e70)!important;box-shadow:0 11px 25px rgba(0,163,115,.16)!important}\n.btn.secondary{background:rgba(255,255,255,.86)!important;border-color:#d4e5f8!important}\n.selo-utilidade-box{margin-top:17px!important;border-radius:17px!important;padding:9px 13px!important;gap:12px!important;max-width:480px!important;background:rgba(255,255,255,.81)!important;border:1px solid #fff!important;backdrop-filter:blur(15px);box-shadow:0 8px 21px rgba(11,68,121,.10)!important}\n.selo-utilidade-box img{width:59px!important;height:59px!important;filter:none!important}\n.selo-utilidade-box strong{font-size:13px!important;margin-bottom:2px!important}\n.selo-utilidade-box p{font-size:11.5px!important;line-height:1.3!important}\n.home-reviews{padding:6px 0 14px!important}\n.reviews-grid{grid-template-columns:minmax(200px,.75fr) minmax(0,3fr)!important;gap:12px!important}\n.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.partner,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card{border-radius:20px!important;background:rgba(255,255,255,.76)!important;border:1px solid rgba(255,255,255,.92)!important;backdrop-filter:blur(18px) saturate(148%);-webkit-backdrop-filter:blur(18px) saturate(148%);box-shadow:0 13px 34px rgba(17,75,133,.09)!important}\n.reviews-title,.review-card{padding:13px 15px!important;min-height:0!important}\n.reviews-title h2{font-size:20px!important;margin:10px 0 8px!important;line-height:1.1!important}\n.reviews-title p{font-size:12px!important;line-height:1.3!important}\n.reviews-cards{gap:10px!important}\n.review-card p{font-size:12px!important;line-height:1.32!important;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}\n.review-card{min-height:150px!important}\n.review-top strong{font-size:13px!important}\n.review-date{font-size:10px}\n.avatar-google-img{height:33px!important;width:33px!important}\n.footer-royal{padding:8px 0!important;background:linear-gradient(115deg,#05397b,#0d56a7)!important;box-shadow:none!important}\n.footer-royal-grid{min-height:42px!important}\n.footer-logo-coopex{height:37px!important;filter:none!important}\n.footer-logo-somos{height:31px!important;filter:none!important}\n.footer-policy,.footer-copy{font-size:11px!important}\n.two-col{display:grid!important;grid-template-columns:minmax(0,1.25fr) minmax(290px,.77fr)!important;align-items:start!important;gap:22px!important}\n.two-col h2,.center h2,.work-info h2,.contato h2{font-size:clamp(28px,2.7vw,41px)!important;letter-spacing:-1.15px!important;line-height:1.08!important;margin:9px 0 16px!important}\n.two-col p,.center p,.work-info p,.contato p{font-size:14px!important;line-height:1.5!important}\n.texto-sobre-admin{font-size:14px!important;line-height:1.55!important;text-align:left!important;white-space:pre-line!important;display:-webkit-box;-webkit-line-clamp:10;-webkit-box-orient:vertical;overflow:hidden}\n.about-open{border:1px solid #d5e6f7;background:rgba(255,255,255,.75);color:#0a57b7;border-radius:12px;padding:10px 15px;margin-top:12px;font-weight:750;cursor:pointer}\n.glass-dialog{border:1px solid #fff;background:rgba(247,252,255,.96);border-radius:22px;box-shadow:0 25px 80px rgba(10,36,78,.23);max-width:680px;width:calc(100% - 30px);max-height:78vh;padding:24px;backdrop-filter:blur(22px);color:var(--ink)}\n.glass-dialog::backdrop{background:rgba(9,29,60,.48);backdrop-filter:blur(4px)}\n.glass-dialog-top{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #d5e7f8;padding-bottom:14px}\n.glass-dialog-top button{background:white;border:1px solid #d6e7fb;padding:8px 12px;border-radius:12px;cursor:pointer}\n.glass-dialog-content{margin-top:14px;white-space:pre-line;overflow-y:auto;max-height:55vh;line-height:1.75;font-size:15px}\n.stats-modern{gap:9px!important}\n.stats-modern .stat-card{min-height:0!important;padding:15px 14px 14px 62px!important;border-radius:18px!important}\n.stats-modern .stat-icon{left:14px!important;top:15px!important;width:35px!important;height:35px!important;border-radius:11px!important;font-size:17px!important}\n.stats-modern .stat-card strong{font-size:18px!important;margin-bottom:3px!important}\n.stats-modern .stat-card small{font-size:12px!important;line-height:1.28!important}\n.info-grid-site{margin-top:17px!important;gap:12px!important}\n.info-grid-site article{padding:16px!important}\n.info-grid-site h3{font-size:16px!important;margin:0 0 7px!important}\n.info-grid-site p{font-size:12.5px!important;line-height:1.42!important;margin:0!important}\n#servicos .center{margin-bottom:25px!important}\n#servicos .cards{gap:15px!important}\n#servicos .card{position:relative;overflow:hidden;min-height:370px!important;padding:26px!important;transition:transform .2s}\n#servicos .card:before{content:\"\";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,#1364d5,#42d6a6)}\n#servicos .card:hover{transform:translateY(-4px)}\n#servicos .card-icon{font-size:30px!important;height:42px}\n#servicos .card h3{font-size:23px!important;letter-spacing:-.55px!important}\n#servicos .card ul{padding-left:21px!important}\n#servicos .card li{font-size:15px!important;line-height:2!important;color:#365980}\n.service-intro{font-size:14px!important;color:#547294!important;line-height:1.45!important;min-height:44px;margin:10px 0 14px!important}\n.partner-carousel-area{grid-template-columns:40px minmax(0,1fr) 40px!important;gap:8px!important;margin-top:20px!important}\n.partner-arrow{width:39px!important;height:39px!important;font-size:28px!important;box-shadow:none!important;background:rgba(255,255,255,.9)!important}\n.partner-carousel{padding:14px 8px!important}\n.partner-carousel .partner-track{gap:14px!important}\n.partner-carousel .partner{flex:0 0 220px!important;min-width:220px!important;width:220px!important;min-height:167px!important;padding:19px!important;border-radius:19px!important;box-shadow:0 8px 23px rgba(14,69,117,.08)!important;transition:transform .18s}\n.partner-carousel .partner img{max-height:100px!important;max-width:175px!important;object-fit:contain!important}\n.partner-carousel .partner span{font-size:13px!important;line-height:1.25!important}\n.bau-ads-grid,.anuncio-info-grid{gap:13px!important}\n.bau-ad-card{padding:12px!important}\n.bau-ad-card img,.bau-ad-placeholder{height:clamp(140px,24vh,220px)!important;object-fit:contain!important;border-radius:14px!important}\n.bau-ad-card strong{font-size:13px!important}\n.anuncio-info-grid{margin-top:13px!important}\n.anuncio-info-grid article,.anuncio-cta{padding:15px!important}\n.anuncio-info-grid h3{font-size:16px!important;margin:0 0 7px!important}\n.anuncio-info-grid p,.anuncio-cta p{font-size:12px!important;line-height:1.4!important}\n.anuncio-cta{margin-top:13px!important}\n.anuncio-cta h3{font-size:17px!important;margin:0 0 6px!important}\n.trabalhe-grid{grid-template-columns:minmax(0,.98fr) minmax(0,1.02fr)!important;gap:16px!important;align-items:start!important}\n.work-info,.work-form{padding:19px!important}\n.work-info h2{font-size:30px!important;margin:8px 0 12px!important}\n.work-info>p{font-size:13px!important;line-height:1.42!important}\n.bau-box,.docs-box{margin-top:10px!important;padding:12px!important;border-radius:15px!important;background:rgba(245,251,255,.7)!important}\n.bau-box h3{font-size:15px!important}\n.bau-subtitle{font-size:12px;color:#547294}\n.bau-img{height:145px!important;width:100%!important;object-fit:contain!important}\n.bau-details p{font-size:12px!important;line-height:1.4!important;margin:5px 0!important}\n.docs-box>summary{display:flex;align-items:center;justify-content:space-between;cursor:pointer;font-size:14px;font-weight:750;color:#0c3975;list-style:none}\n.docs-box>summary span{font-size:12px;color:#0c62bb}\n.docs-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:5px!important;list-style:none!important;padding:7px 0 0!important;margin:0!important}\n.docs-list li{border:1px solid #e1effb;border-radius:9px;background:#fff;padding:6px 9px!important;font-size:11px!important}\n.work-form h3{font-size:18px!important}\n.work-form label{font-size:13px!important;margin-bottom:9px!important}\n.work-form input:not([type=checkbox]),.work-form select{min-height:39px!important;padding:8px 10px!important;border-radius:10px!important;font-size:14px!important}\n.work-form .form-note{font-size:11px!important}\n.contato-grid{gap:14px!important}\n.contact-list{gap:10px!important}\n.contact-list a,.contact-list>div{padding:12px!important}\n.contact-list strong{font-size:14px!important}\n.contact-list small{font-size:12px!important}\n.contato-card{padding:19px!important}\n.mapa-card{padding:10px!important}\n.mapa-card iframe{height:clamp(210px,37vh,370px)!important;border-radius:16px!important}\n.floating-delivery{border-radius:17px!important;box-shadow:0 9px 22px rgba(2,150,103,.18)!important}\n@media(min-width:1100px){\n  .page-section.active{min-height:0!important}\n  #sobre .secao,#anuncie .secao,#trabalhe .secao,#contato .secao,#parceiros .secao{padding:clamp(13px,2vh,28px) 0!important}\n  #inicio .hero-banner{height:clamp(340px,54vh,625px)!important}\n  #inicio .reviews-grid{min-height:0}\n  #sobre .two-col{gap:18px!important}\n}\n@media(min-width:1100px) and (max-height:800px){\n  #inicio .hero-banner{height:51vh!important}\n  #inicio .hero-copy{padding:24px 32px!important}\n  #inicio .hero-copy h1{font-size:clamp(28px,3vw,46px)!important}\n  #inicio .selo-utilidade-box{margin-top:10px!important}\n  #sobre .texto-sobre-admin{-webkit-line-clamp:7}\n  #sobre .stats-modern .stat-card{padding-top:10px!important;padding-bottom:9px!important}\n  #sobre .info-grid-site article{padding:11px!important}\n  #anuncie .bau-ad-card img{height:18vh!important}\n  #trabalhe .bau-img{height:95px!important}\n  #trabalhe .work-form label{margin-bottom:6px!important}\n  #trabalhe .work-info>p{font-size:12px!important}\n}\n@media(max-width:1150px){\n  .container{width:calc(100% - 36px)}\n  .nav{display:flex!important;justify-content:space-between;flex-wrap:wrap}\n  .brand img{height:48px!important}\n  .somos-wrap{display:flex!important;position:static!important;transform:none!important}\n  .somos-wrap img{height:37px!important}\n  .links{padding:0!important}\n  .links :is(button,a){font-size:11px!important;padding:9px 6px!important}\n}\n@media(max-width:980px){\n  .nav{display:grid!important;grid-template-columns:minmax(0,1fr) auto auto;gap:9px}\n  .brand img{height:44px!important;max-width:min(190px,46vw)!important}\n  .somos-wrap img{height:32px!important;max-width:92px!important}\n  .menu-btn{display:block!important;padding:8px 12px!important}\n  .links{display:none!important;position:absolute;left:0;right:0;top:calc(100% + 6px);z-index:60;padding:12px!important;background:rgba(247,252,255,.96)!important;border:1px solid white;border-radius:20px;box-shadow:0 17px 43px rgba(6,51,112,.2);backdrop-filter:blur(22px)}\n  body.menu-open .links{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px!important}\n  .links :is(button,a){font-size:13px!important;white-space:normal!important;min-height:47px}\n  .hero-banner{height:auto!important;min-height:0!important}\n  .hero-copy{min-height:440px!important;width:min(660px,75%)!important}\n  .two-col{grid-template-columns:1fr!important}\n  .texto-sobre-admin{-webkit-line-clamp:unset;display:block;overflow:visible}\n  .about-open{display:none}\n  .stats-modern{grid-template-columns:repeat(3,1fr)!important}\n  .info-grid-site{grid-template-columns:repeat(2,1fr)!important}\n  .trabalhe-grid,.contato-grid{grid-template-columns:1fr!important}\n  .contact-list{grid-template-columns:repeat(2,1fr)!important}\n}\n@media(max-width:650px){\n  .container{width:calc(100% - 24px)}\n  .nav{min-height:64px!important}\n  .brand img{height:39px!important;max-width:170px!important}\n  .somos-wrap img{height:26px!important;max-width:72px!important}\n  .hero{padding:11px 0 4px!important}\n  .hero-banner{min-height:0!important;border-radius:21px!important;height:auto!important}\n  .hero-shade{background:linear-gradient(180deg,rgba(246,252,255,.98),rgba(246,252,255,.92) 55%,rgba(246,252,255,.75))!important}\n  .hero-copy{width:100%!important;min-height:0!important;padding:25px 19px 19px!important}\n  .hero-copy h1{font-size:clamp(29px,8vw,39px)!important;line-height:1.08!important;letter-spacing:-.8px!important}\n  .hero-copy>p{font-size:14px!important}\n  .actions{flex-direction:column!important}\n  .actions .btn{width:100%}\n  .selo-utilidade-box{margin-top:13px!important}\n  .selo-utilidade-box img{height:52px!important;width:52px!important}\n  .reviews-grid,.reviews-cards,.cards,.info-grid-site,.stats-modern,.anuncio-info-grid,.bau-ads-grid,.contact-list{grid-template-columns:1fr!important}\n  .home-reviews{padding:12px 0!important}\n  .reviews-title,.review-card{padding:15px!important}\n  .review-card p{-webkit-line-clamp:unset}\n  .two-col h2,.center h2,.work-info h2,.contato h2{font-size:29px!important}\n  .secao{padding:20px 0!important}\n  #servicos .card{min-height:0!important;padding:21px!important}\n  .service-intro{min-height:0}\n  .partner-carousel-area{grid-template-columns:34px minmax(0,1fr) 34px!important}\n  .partner-arrow{width:33px!important;height:35px!important;font-size:23px!important}\n  .partner-carousel .partner{flex-basis:180px!important;min-width:180px!important;width:180px!important}\n  .docs-list{grid-template-columns:1fr!important}\n  .bau-ad-card img{height:190px!important}\n  .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:8px!important}\n  .footer-policy,.footer-copy{justify-self:center!important;text-align:center!important}\n  .floating-delivery{bottom:12px!important;right:12px!important}\n  .floating-delivery strong{display:none}\n}\n@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;animation-duration:.01ms!important;transition-duration:.01ms!important}}\n\n\n/* Preserva os arquivos originais da identidade visual e apresenta símbolo e nome lado a lado */\n.brand{display:flex!important;align-items:center!important;gap:0!important}\n.coopex-brand-icon{position:relative;display:block;flex:0 0 53px;width:53px;height:55px;overflow:hidden}\n.coopex-brand-icon img{position:absolute!important;width:135px!important;height:135px!important;max-width:none!important;left:-40px!important;top:-10px!important;object-fit:contain!important;filter:none!important}\n.brand .coopex-brand-word{width:165px!important;height:auto!important;max-width:165px!important;object-fit:contain!important}\n@media(max-width:650px){\n .coopex-brand-icon{flex-basis:38px;width:38px;height:41px}\n .coopex-brand-icon img{width:98px!important;height:98px!important;left:-29px!important;top:-8px!important}\n .brand .coopex-brand-word{width:min(131px,31vw)!important;max-width:min(131px,31vw)!important;height:auto!important}\n}\n\n.brand .coopex-brand-official{display:block!important;width:min(240px,100%)!important;max-width:240px!important;height:auto!important;max-height:68px!important;object-fit:contain!important;mix-blend-mode:multiply;filter:none!important}\n.footer-logos .footer-logo-coopex{height:auto!important;width:120px!important;max-height:52px!important;object-fit:contain!important;background:rgba(255,255,255,.94)!important;border-radius:8px!important;padding:2px 4px!important;filter:none!important}\n@media(max-width:650px){.brand .coopex-brand-official{width:min(167px,43vw)!important;max-height:52px!important}}\n</style>\n<style id=\"coopex-aurora-glass-2026\">\n\n/* COOPEX | Aurora Glass — public site only. Existing content, images and endpoints are unchanged. */\n.coopex-liquid{\n --lg-bg:#061a2d;--lg-deep:#041321;--lg-white:#f3faff;--lg-muted:#c0d5e8;\n --lg-blue:#58b9ff;--lg-green:#63edaa;--lg-border:rgba(194,226,255,.23);\n --lg-panel:linear-gradient(151deg,rgba(166,218,255,.15) 0%,rgba(77,137,189,.10) 48%,rgba(20,55,89,.29) 100%);\n --lg-shadow:0 14px 38px rgba(0,8,25,.23),inset 0 1px 0 rgba(255,255,255,.13);\n --azul-escuro:#f3faff;--texto:#eef8ff;--muted:#c0d5e8;--borda:rgba(195,225,255,.20);\n min-height:100vh;min-height:100svh;display:flex;flex-direction:column;\n font-family:Inter,-apple-system,BlinkMacSystemFont,\"Segoe UI\",Arial,sans-serif;\n color:var(--lg-white);background:\n radial-gradient(ellipse at 93% 6%,rgba(8,129,126,.24),transparent 42%),\n radial-gradient(ellipse at 6% 15%,rgba(25,104,209,.29),transparent 46%),\n linear-gradient(145deg,#071c32 0%,#0c2942 48%,#051523 100%) !important;\n background-attachment:fixed!important;\n overflow-x:hidden;font-size:15px;line-height:1.52;\n}\n.coopex-liquid:before{display:none!important}\n.coopex-liquid *{box-sizing:border-box}\n.coopex-liquid main{flex:1 0 auto;display:flex;flex-direction:column;min-height:0;width:100%;padding:0}\n.coopex-liquid .container{width:calc(100% - clamp(28px,4vw,72px))!important;max-width:none!important;margin-inline:auto!important;min-width:0}\n.coopex-liquid main>.page-section{display:none!important;min-height:0!important;width:100%}\n.coopex-liquid main>.page-section.active{display:flex!important;flex:1 0 auto;flex-direction:column;animation:coopexAppear .28s ease-out both}\n.coopex-liquid main>.page-section>.secao{width:100%;flex:1;min-width:0;padding:clamp(24px,4.4vh,46px) 0!important;background:transparent!important}\n@keyframes coopexAppear{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}\n.coopex-liquid :is(a,button,input,select,summary):focus-visible{outline:3px solid #60d8ff!important;outline-offset:4px}\n.coopex-liquid button{touch-action:manipulation}\n.coopex-liquid img{max-width:100%}\n.coopex-liquid .topo{position:sticky!important;top:0!important;z-index:100!important;padding:10px 0 6px!important;background:linear-gradient(180deg,rgba(5,21,39,.90),rgba(5,21,39,.34))!important;border:0!important;box-shadow:none!important;backdrop-filter:none!important}\n.coopex-liquid .topo .container.nav{\n width:calc(100% - clamp(20px,2.6vw,48px))!important;display:grid!important;\n grid-template-columns:minmax(175px,clamp(175px,17vw,248px)) minmax(70px,clamp(70px,8vw,112px)) minmax(0,1fr)!important;\n min-height:76px!important;align-items:center!important;justify-content:normal!important;gap:clamp(8px,1.1vw,18px)!important;\n padding:8px clamp(12px,1.7vw,26px)!important;position:relative!important;\n border:1px solid rgba(255,255,255,.95)!important;border-radius:24px!important;\n background:linear-gradient(150deg,rgba(255,255,255,.98),rgba(222,240,255,.92) 60%,rgba(226,251,244,.96))!important;\n box-shadow:0 10px 34px rgba(0,9,26,.30),inset 0 1px 1px #fff,inset 0 -3px 9px rgba(89,155,207,.10)!important;\n -webkit-backdrop-filter:blur(22px) saturate(150%);backdrop-filter:blur(22px) saturate(150%)\n}\n.coopex-liquid .topo .brand{display:flex!important;align-items:center!important;min-width:0!important;width:100%!important;border:0!important;background:transparent!important;box-shadow:none!important;padding:0!important;justify-content:flex-start!important}\n.coopex-liquid .topo .brand .coopex-brand-official{\n display:block!important;width:min(100%,246px)!important;height:auto!important;max-height:65px!important;\n max-width:100%!important;object-fit:contain!important;mix-blend-mode:multiply!important;filter:none!important\n}\n.coopex-liquid .topo .somos-wrap{display:flex!important;position:static!important;transform:none!important;justify-self:center!important;align-self:center!important;min-width:0!important}\n.coopex-liquid .topo .somos-wrap img{height:clamp(32px,3.3vw,46px)!important;max-width:100%!important;width:auto!important;object-fit:contain!important;filter:none!important}\n.coopex-liquid .topo .links{position:static!important;display:flex!important;align-items:center!important;justify-content:flex-end!important;min-width:0!important;gap:4px!important;margin:0!important;padding:0!important;background:transparent!important;box-shadow:none!important;border:0!important;white-space:normal!important}\n.coopex-liquid .topo .links :is(button,a){\n flex:0 1 auto;min-height:43px!important;padding:10px clamp(7px,.68vw,13px)!important;border:1px solid transparent!important;border-radius:13px!important;\n background:transparent!important;color:#153e65!important;white-space:nowrap!important;line-height:1.18!important;font-weight:750!important;\n font-size:clamp(11.5px,.88vw,14px)!important;letter-spacing:-.12px;transition:background .2s,box-shadow .2s,transform .2s\n}\n.coopex-liquid .topo .links :is(button,a):hover{background:rgba(255,255,255,.86)!important;border-color:rgba(73,140,203,.20)!important;color:#084b9f!important}\n.coopex-liquid .topo .links :is(button,a).active{\n color:#fff!important;border-color:#65b8ef!important;\n background:linear-gradient(150deg,#409be1,#0d5bb5 65%,#124f97)!important;\n box-shadow:0 6px 12px rgba(16,85,165,.23),inset 0 1px 1px rgba(255,255,255,.51),inset 0 -2px 5px rgba(0,33,102,.20)!important\n}\n.coopex-liquid .topo .menu-btn{display:none!important}\n.coopex-liquid .hero,.coopex-liquid .home-reviews{background:transparent!important}\n.coopex-liquid #inicio .hero{padding:clamp(9px,1.6vh,20px) 0 8px!important}\n.coopex-liquid #inicio .hero-banner{\n display:flex!important;align-items:stretch;position:relative!important;isolation:isolate;\n height:auto!important;min-height:clamp(350px,51vh,630px)!important;aspect-ratio:auto!important;\n border:1px solid rgba(184,226,255,.40)!important;border-radius:clamp(24px,2.3vw,38px)!important;\n overflow:hidden!important;background:linear-gradient(118deg,#0e304e 5%,#123d60 55%,#087d80 100%)!important;\n box-shadow:0 23px 64px rgba(0,7,20,.36),inset 0 1px 1px rgba(255,255,255,.30)!important\n}\n.coopex-liquid #inicio .hero-banner:after{\n content:\"\";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:3;\n box-shadow:inset 0 1px 2px rgba(255,255,255,.40),inset 0 -1px 2px rgba(0,0,0,.32);\n background:linear-gradient(130deg,rgba(199,236,255,.09),transparent 28%,transparent 75%,rgba(70,224,181,.07))\n}\n.coopex-liquid #inicio .hero-bg{position:absolute!important;inset:0 0 0 auto!important;width:67%!important;height:100%!important;max-width:none!important;object-fit:cover!important;object-position:center!important;display:block!important;z-index:0}\n.coopex-liquid #inicio .hero-placeholder-bg{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;padding:clamp(24px,6vw,80px) 7% clamp(24px,6vw,80px) 24%!important;text-align:center;color:#e6f8ff!important;background:radial-gradient(ellipse at 74% 45%,#1f6f91,transparent 67%),linear-gradient(145deg,#173f62,#0a3149)!important}\n.coopex-liquid #inicio .hero-placeholder-bg span{color:#b9d7e8!important}\n.coopex-liquid #inicio .hero-shade{position:absolute!important;inset:0!important;z-index:1;background:linear-gradient(90deg,#0c2843 0%,#0d304d 27%,rgba(10,36,61,.98) 40%,rgba(11,42,64,.70) 53%,rgba(7,31,49,.12) 75%,transparent 100%)!important}\n.coopex-liquid #inicio .hero-copy{\n position:relative!important;z-index:2!important;display:flex!important;justify-content:center!important;align-items:flex-start!important;\n width:min(62%,740px)!important;min-height:0!important;height:auto!important;\n padding:clamp(24px,3.4vw,60px)!important;\n}\n.coopex-liquid #inicio .hero-copy h1{color:#fff!important;font-size:clamp(32px,3.5vw,62px)!important;line-height:1.045!important;font-weight:820!important;letter-spacing:-.045em!important;margin:15px 0 14px!important;max-width:18ch;text-wrap:balance;overflow-wrap:anywhere;text-shadow:0 3px 22px rgba(0,10,24,.18)}\n.coopex-liquid #inicio .hero-copy>p{color:#d3e8f7!important;font-size:clamp(14px,1.17vw,18px)!important;line-height:1.55!important;max-width:49ch!important;margin:0 0 20px!important}\n.coopex-liquid .tag{display:inline-flex!important;align-items:center;gap:7px;max-width:100%!important;white-space:normal!important;width:max-content!important;color:#d9f2ff!important;background:linear-gradient(150deg,rgba(99,174,230,.22),rgba(25,83,127,.26))!important;border:1px solid rgba(157,217,253,.34)!important;border-radius:99px!important;padding:7px 12px!important;font-size:12px!important;font-weight:750!important;letter-spacing:.025em}\n.coopex-liquid .tag.verde{color:#adffdf!important;background:rgba(26,152,115,.16)!important;border-color:rgba(94,223,173,.29)!important}\n.coopex-liquid .actions{display:flex!important;flex-wrap:wrap!important;gap:11px!important;width:100%!important}\n.coopex-liquid .btn{border-radius:15px!important;min-height:47px!important;padding:12px 19px!important;font-size:14px!important;font-weight:800!important;line-height:1.25!important;letter-spacing:.005em;transition:transform .18s,box-shadow .18s,filter .18s;white-space:normal!important;text-align:center!important}\n.coopex-liquid .btn.primary,.coopex-liquid .floating-delivery{\n color:#032d24!important;background:linear-gradient(155deg,#a3ffd4,#4ee7a4 30%,#14c684 68%,#08ab77)!important;border:1px solid rgba(181,255,220,.85)!important;\n box-shadow:0 9px 24px rgba(1,117,77,.29),inset 0 1px 2px #d4ffeb,inset 0 -3px 6px rgba(0,82,58,.22)!important\n}\n.coopex-liquid .btn.secondary{color:#f1faff!important;background:linear-gradient(150deg,rgba(204,237,255,.25),rgba(94,158,205,.14))!important;border:1px solid rgba(195,231,255,.42)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.27),0 5px 15px rgba(0,0,0,.12)!important}\n@media(hover:hover){.coopex-liquid .btn:hover{transform:translateY(-2px);filter:brightness(1.07)}.coopex-liquid .btn:active{transform:translateY(1px)}}\n.coopex-liquid #inicio .selo-utilidade-box{background:linear-gradient(125deg,rgba(209,240,255,.17),rgba(64,122,164,.13))!important;border:1px solid rgba(177,224,255,.27)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 9px 25px rgba(0,11,28,.14)!important;border-radius:17px!important;padding:10px 14px!important;gap:13px!important;margin-top:17px!important;max-width:510px!important}\n.coopex-liquid #inicio .selo-utilidade-box img{height:58px!important;width:58px!important;flex-shrink:0;object-fit:contain!important;filter:none!important}\n.coopex-liquid #inicio .selo-utilidade-box strong{color:#f4faff!important;font-size:14px!important;margin-bottom:3px!important}\n.coopex-liquid #inicio .selo-utilidade-box p{color:#c7deee!important;font-size:12px!important;line-height:1.42!important;margin:0!important}\n.coopex-liquid .home-reviews{padding:8px 0 20px!important}\n.coopex-liquid .reviews-grid{display:grid!important;grid-template-columns:minmax(185px,.72fr) minmax(0,3fr)!important;gap:14px!important;align-items:stretch!important}\n.coopex-liquid .reviews-cards{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:14px!important;min-width:0}\n.coopex-liquid :is(.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card){\n background:var(--lg-panel)!important;border:1px solid var(--lg-border)!important;border-radius:22px!important;\n box-shadow:var(--lg-shadow)!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;min-width:0;color:var(--lg-white)!important\n}\n.coopex-liquid .reviews-title{display:flex!important;flex-direction:column!important;justify-content:center!important;min-height:148px!important;padding:17px 19px!important;background:linear-gradient(145deg,rgba(68,147,211,.25),rgba(44,108,155,.14))!important}\n.coopex-liquid .reviews-title h2{font-size:clamp(20px,1.55vw,27px)!important;line-height:1.12!important;letter-spacing:-.035em!important;color:#fff!important;margin:9px 0 6px!important}\n.coopex-liquid .reviews-title p{color:var(--lg-muted)!important;font-size:12.5px!important;line-height:1.42!important;margin:0!important}\n.coopex-liquid .google-pill{color:#eaf5ff!important;background:rgba(255,255,255,.09)!important;border:1px solid rgba(255,255,255,.20)!important;box-shadow:none!important;font-size:11px!important}\n.coopex-liquid .google-pill strong,.coopex-liquid .g-mark{background:#fff!important;color:#1766df!important}\n.coopex-liquid .review-card{padding:17px 18px!important;min-height:148px!important;height:auto!important;display:flex!important;flex-direction:column!important;justify-content:flex-start!important;transition:background .2s,transform .2s}\n.coopex-liquid .review-top strong{color:#fff!important;font-size:14px!important;overflow-wrap:anywhere}\n.coopex-liquid .review-top small,.coopex-liquid .review-date{color:#b4cce0!important}\n.coopex-liquid .review-card p{color:#dfedf8!important;font-size:13.5px!important;line-height:1.48!important;display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important;white-space:normal!important;margin:6px 0 9px!important;overflow-wrap:anywhere}\n.coopex-liquid .review-date{font-size:11px!important;margin-top:auto!important}\n.coopex-liquid .stars{color:#ffcb69!important;letter-spacing:2px!important;font-size:16px!important;margin-top:7px!important}\n.coopex-liquid .avatar-google,.coopex-liquid .avatar-google-img{width:37px!important;height:37px!important;flex-shrink:0}\n.coopex-liquid .avatar-google{background:#d3efff!important;color:#125496!important}\n.coopex-liquid .review-card:hover,.coopex-liquid .contact-list a:hover{transform:translateY(-2px);border-color:rgba(112,220,255,.5)!important}\n.coopex-liquid main .secao :is(h2,h3){color:#f2faff!important}\n.coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) h2{font-size:clamp(30px,3.15vw,52px)!important;line-height:1.08!important;letter-spacing:-.045em!important;margin:12px 0 15px!important;font-weight:820!important;text-wrap:balance}\n.coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) p{color:var(--lg-muted)!important;font-size:15px!important;line-height:1.58!important}\n.coopex-liquid .center{max-width:850px!important;margin:0 auto clamp(22px,3vh,37px)!important;text-align:center!important}\n.coopex-liquid .center p{max-width:75ch!important;margin:0 auto!important}\n.coopex-liquid #sobre .two-col{display:grid!important;grid-template-columns:minmax(0,1.5fr) minmax(275px,.8fr)!important;align-items:stretch!important;gap:20px!important}\n.coopex-liquid #sobre .two-col>div:first-child{padding:clamp(20px,2.8vw,40px)!important;border:1px solid var(--lg-border);border-radius:26px;background:var(--lg-panel);box-shadow:var(--lg-shadow);min-width:0}\n.coopex-liquid #sobre .texto-sobre-admin{color:#d2e5f4!important;font-size:clamp(14px,1.02vw,16px)!important;line-height:1.65!important;white-space:pre-line!important;display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important;max-height:none!important}\n.coopex-liquid .about-open{color:#d8f5ff!important;border:1px solid rgba(152,214,255,.33)!important;background:rgba(125,190,238,.13)!important;border-radius:12px!important;padding:10px 14px!important;margin-top:15px!important;font-size:13px!important;font-weight:750!important;cursor:pointer}\n.coopex-liquid #sobre .stats-modern{display:grid!important;grid-template-columns:1fr!important;gap:12px!important;align-content:stretch!important}\n.coopex-liquid #sobre .stats-modern .stat-card{position:relative!important;display:flex!important;flex-direction:column!important;justify-content:center!important;padding:19px 17px 19px 76px!important;min-height:95px!important;overflow-wrap:anywhere}\n.coopex-liquid #sobre .stats-modern .stat-icon{left:18px!important;top:50%!important;transform:translateY(-50%)!important;width:44px!important;height:44px!important;background:linear-gradient(155deg,rgba(148,220,255,.27),rgba(47,117,163,.20))!important;border:1px solid rgba(195,234,255,.33)!important;border-radius:15px!important;font-size:21px!important;box-shadow:inset 0 1px 1px rgba(255,255,255,.25)!important}\n.coopex-liquid #sobre .stat-card strong{color:#f4faff!important;font-size:clamp(19px,1.65vw,26px)!important;margin:0 0 4px!important;font-weight:800!important}\n.coopex-liquid #sobre .stat-card small{color:var(--lg-muted)!important;font-size:13px!important;line-height:1.4!important}\n.coopex-liquid #sobre .info-grid-site{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:14px!important;margin-top:20px!important;width:calc(100% - clamp(28px,4vw,72px))!important;max-width:none!important;margin-inline:auto!important}\n.coopex-liquid #sobre .info-grid-site article{padding:clamp(17px,1.8vw,26px)!important}\n.coopex-liquid #sobre .info-grid-site h3{font-size:18px!important;margin:0 0 10px!important}\n.coopex-liquid #sobre .info-grid-site p{color:#c9deee!important;font-size:14px!important;line-height:1.6!important;margin:0!important}\n.coopex-liquid #servicos .cards{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:clamp(14px,1.65vw,25px)!important;align-items:stretch!important}\n.coopex-liquid #servicos .card{position:relative!important;isolation:isolate;overflow:hidden!important;padding:clamp(23px,3vw,46px)!important;min-height:clamp(315px,42vh,440px)!important;border-radius:28px!important;transition:transform .2s,box-shadow .2s}\n.coopex-liquid #servicos .card:before{content:\"\";position:absolute;left:0;right:0;top:0;height:3px!important;background:linear-gradient(90deg,transparent,#74c9ff 35%,#7ee6bb 70%,transparent)!important}\n.coopex-liquid #servicos .card:after{content:\"\";position:absolute;z-index:-1;right:-60px;top:-95px;width:235px;height:235px;pointer-events:none;border-radius:50%;background:radial-gradient(circle,rgba(71,166,235,.13),transparent 72%)}\n.coopex-liquid #servicos .card.destaque{background:linear-gradient(145deg,rgba(68,194,150,.18),rgba(55,127,165,.09) 55%,rgba(16,58,73,.26))!important;border-color:rgba(115,238,190,.32)!important}\n.coopex-liquid #servicos .card-icon{display:flex!important;align-items:center!important;justify-content:center!important;width:64px!important;height:64px!important;font-size:32px!important;border-radius:20px!important;border:1px solid rgba(175,228,255,.35)!important;background:linear-gradient(155deg,rgba(183,230,255,.26),rgba(55,127,183,.16))!important;box-shadow:inset 0 1px 2px rgba(255,255,255,.35),0 8px 20px rgba(0,14,32,.18);margin:0 0 24px!important}\n.coopex-liquid #servicos .card h3{font-size:clamp(22px,1.9vw,31px)!important;line-height:1.16!important;letter-spacing:-.035em!important;margin:0 0 12px!important}\n.coopex-liquid #servicos .service-intro{color:#c7dfee!important;font-size:15px!important;line-height:1.55!important;min-height:0!important;margin:0 0 19px!important}\n.coopex-liquid #servicos .card ul{list-style:none!important;margin:0!important;padding:0!important;display:grid;gap:7px}\n.coopex-liquid #servicos .card li{font-size:15px!important;line-height:1.43!important;color:#e1eff9!important;position:relative;padding:8px 0 8px 22px;border-top:1px solid rgba(187,221,246,.12)}\n.coopex-liquid #servicos .card li:before{content:\"\";width:8px;height:8px;border-radius:50%;background:#69e7b0;box-shadow:0 0 0 3px rgba(105,231,176,.10);position:absolute;left:2px;top:15px}\n.coopex-liquid #parceiros .partner-carousel-area{display:grid!important;grid-template-columns:48px minmax(0,1fr) 48px!important;gap:12px!important;align-items:center!important;width:100%;min-width:0;margin:22px 0 0!important}\n.coopex-liquid #parceiros .partner-carousel{min-width:0!important;width:100%!important;padding:16px!important;overflow-x:auto!important;overflow-y:hidden!important;background:rgba(161,217,255,.06)!important;border:1px solid var(--lg-border)!important;border-radius:26px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 13px 34px rgba(0,7,20,.14)!important;scroll-behavior:auto!important}\n.coopex-liquid #parceiros .partner-track{display:grid!important;grid-auto-flow:column!important;grid-template-rows:repeat(2,minmax(0,1fr))!important;grid-auto-columns:clamp(160px,15vw,246px)!important;gap:13px!important;width:max-content!important;animation:none!important;align-items:stretch!important}\n.coopex-liquid #parceiros .partner-carousel .partner{display:flex!important;flex-direction:column!important;justify-content:center!important;align-items:center!important;width:100%!important;min-width:0!important;max-width:none!important;min-height:clamp(148px,18vh,190px)!important;padding:16px 13px!important;gap:11px!important;background:linear-gradient(150deg,#fff 0%,#edf6ff 100%)!important;border:1px solid #f9fcff!important;border-radius:18px!important;box-shadow:0 6px 16px rgba(0,10,25,.15),inset 0 1px 0 white!important;text-align:center!important;color:#173b5d!important;transform:none!important;transition:filter .18s,box-shadow .18s}\n.coopex-liquid #parceiros .partner-carousel .partner:hover{filter:brightness(1.03);box-shadow:0 0 0 2px #6fd9f5!important}\n.coopex-liquid #parceiros .partner-carousel .partner img{width:auto!important;max-width:100%!important;height:clamp(70px,10vh,112px)!important;max-height:none!important;object-fit:contain!important;filter:none!important}\n.coopex-liquid #parceiros .partner-carousel .partner span{font-size:13px!important;line-height:1.25!important;font-weight:720!important;color:#193d60!important;overflow-wrap:anywhere!important}\n.coopex-liquid #parceiros .partner-arrow{display:grid!important;place-items:center!important;width:48px!important;height:48px!important;min-width:0!important;padding:0!important;border-radius:17px!important;font-size:30px!important;line-height:1!important;font-weight:500!important;color:#effaff!important;background:linear-gradient(145deg,rgba(183,229,255,.24),rgba(53,121,175,.23))!important;border:1px solid rgba(191,229,255,.36)!important;box-shadow:0 8px 20px rgba(0,12,30,.18),inset 0 1px 0 rgba(255,255,255,.32)!important}\n.coopex-liquid #anuncie .bau-ads-grid,.coopex-liquid #anuncie .anuncio-info-grid{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:15px!important}\n.coopex-liquid #anuncie .bau-ad-card{padding:14px!important;overflow:hidden!important}\n.coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{width:100%!important;height:clamp(130px,22vh,255px)!important;max-height:none!important;object-fit:contain!important;border-radius:14px!important;background:linear-gradient(145deg,rgba(218,238,250,.94),rgba(158,195,220,.85))!important}\n.coopex-liquid #anuncie .bau-ad-placeholder{color:#285271!important}\n.coopex-liquid #anuncie .bau-ad-card strong{color:#eef8ff!important;font-size:14px!important;margin-top:10px!important;display:block!important}\n.coopex-liquid #anuncie .anuncio-info-grid{margin-top:15px!important}\n.coopex-liquid #anuncie .anuncio-info-grid article{padding:18px 20px!important}\n.coopex-liquid #anuncie .anuncio-info-grid h3,.coopex-liquid #anuncie .anuncio-cta h3{font-size:18px!important;margin:0 0 9px!important}\n.coopex-liquid #anuncie .anuncio-info-grid p,.coopex-liquid #anuncie .anuncio-cta p{color:#cfe3f1!important;font-size:14px!important;line-height:1.5!important;margin:0!important;overflow-wrap:anywhere}\n.coopex-liquid #anuncie .anuncio-cta{display:grid!important;grid-template-columns:minmax(0,1fr) auto!important;align-items:center!important;gap:4px 22px!important;padding:19px 24px!important;margin-top:15px!important;background:linear-gradient(120deg,rgba(46,178,141,.18),rgba(75,134,183,.12))!important}\n.coopex-liquid #anuncie .anuncio-cta h3,.coopex-liquid #anuncie .anuncio-cta p{grid-column:1}\n.coopex-liquid #anuncie .anuncio-cta a{grid-column:2;grid-row:1/span 2;align-self:center}\n.coopex-liquid #trabalhe .trabalhe-grid{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important;align-items:start!important;gap:20px!important}\n.coopex-liquid #trabalhe .work-info,.coopex-liquid #trabalhe .work-form{padding:clamp(19px,2.1vw,34px)!important;border-radius:26px!important}\n.coopex-liquid #trabalhe .work-info h2{font-size:clamp(28px,2.55vw,41px)!important;line-height:1.1!important}\n.coopex-liquid #trabalhe .work-info>p{font-size:14.5px!important;color:#d3e6f4!important}\n.coopex-liquid #trabalhe .bau-box,.coopex-liquid #trabalhe .docs-box{border:1px solid rgba(185,222,250,.20)!important;background:rgba(8,29,49,.26)!important;border-radius:17px!important;padding:15px!important;margin-top:13px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07)!important}\n.coopex-liquid #trabalhe .bau-box h3{font-size:17px!important;margin:0 0 3px!important}\n.coopex-liquid #trabalhe .bau-subtitle,.coopex-liquid #trabalhe .bau-details p{color:#c4dded!important;font-size:13px!important;line-height:1.45!important}\n.coopex-liquid #trabalhe .bau-img{height:clamp(100px,17vh,190px)!important;width:100%!important;object-fit:contain!important;background:rgba(237,247,255,.90)!important;border-radius:12px!important;margin:10px 0!important}\n.coopex-liquid #trabalhe .bau-placeholder{color:#c0d8e9!important;background:rgba(255,255,255,.07)!important}\n.coopex-liquid #trabalhe .docs-box summary{color:#f0faff!important;gap:12px!important;flex-wrap:wrap!important}\n.coopex-liquid #trabalhe .docs-box summary span{color:#81d5ff!important}\n.coopex-liquid #trabalhe .docs-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:6px!important}\n.coopex-liquid #trabalhe .docs-list li{color:#e0edf7!important;background:rgba(184,223,250,.09)!important;border:1px solid rgba(185,222,250,.13)!important;border-radius:10px!important;font-size:12px!important;padding:8px!important;overflow-wrap:anywhere}\n.coopex-liquid #trabalhe .work-form{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:14px!important}\n.coopex-liquid #trabalhe .work-form h3{grid-column:1/-1;font-size:clamp(23px,2vw,32px)!important;letter-spacing:-.03em!important;margin:0 0 9px!important}\n.coopex-liquid #trabalhe .work-form label{min-width:0!important;display:flex!important;flex-direction:column;gap:7px;color:#e4f1fa!important;font-size:13.5px!important;font-weight:730!important;margin:0!important}\n.coopex-liquid #trabalhe .work-form label:nth-of-type(1),.coopex-liquid #trabalhe .work-form label:nth-of-type(5),.coopex-liquid #trabalhe .work-form .check-line,.coopex-liquid #trabalhe .work-form .full,.coopex-liquid #trabalhe .work-form .form-note{grid-column:1/-1}\n.coopex-liquid #trabalhe .work-form :is(input:not([type=checkbox]),select){display:block!important;width:100%!important;min-width:0!important;max-width:100%!important;min-height:47px!important;margin:0!important;color:#f1f9ff!important;background:#102e49!important;border:1px solid rgba(187,223,250,.28)!important;border-radius:12px!important;padding:11px 12px!important;font:inherit!important;font-weight:500!important;color-scheme:dark;box-shadow:inset 0 2px 7px rgba(0,11,26,.10)!important}\n.coopex-liquid #trabalhe .work-form select option{background:#102e49;color:#f1f9ff}\n.coopex-liquid #trabalhe .work-form input::file-selector-button{background:#d9edff;color:#174772;border:0;border-radius:8px;padding:7px 10px;margin-right:9px;font:inherit;font-weight:720;cursor:pointer}\n.coopex-liquid #trabalhe .work-form .check-line{flex-direction:row!important;align-items:flex-start!important;gap:10px!important;padding:11px 0!important;line-height:1.45!important}\n.coopex-liquid #trabalhe .work-form input[type=checkbox]{accent-color:#43e1a0;flex:0 0 auto;width:18px;height:18px;margin:2px 0 0!important}\n.coopex-liquid #trabalhe .work-form .form-note{color:#b9d0e3!important;font-size:12px!important;line-height:1.45!important}\n.coopex-liquid #contato .contato-grid{display:grid!important;grid-template-columns:minmax(0,1.06fr) minmax(0,1fr)!important;gap:17px!important;align-items:stretch!important}\n.coopex-liquid #contato .contato-grid>div:first-child{grid-column:1;grid-row:1/span 2;min-width:0;padding:clamp(20px,2.2vw,34px)!important;border-radius:26px;background:var(--lg-panel);border:1px solid var(--lg-border);box-shadow:var(--lg-shadow)}\n.coopex-liquid #contato .contact-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:11px!important;margin-top:20px!important;min-width:0}\n.coopex-liquid #contato .contact-list a,.coopex-liquid #contato .contact-list>div{padding:16px!important;min-height:115px!important;border-radius:16px!important;overflow-wrap:anywhere;transition:transform .2s}\n.coopex-liquid #contato .contact-list :is(a,div)>strong{color:#f0faff!important;font-size:15px!important}\n.coopex-liquid #contato .contact-list :is(a,div)>small{color:#ccdfef!important;font-size:13px!important;line-height:1.43!important;overflow-wrap:anywhere!important}\n.coopex-liquid #contato .contact-list :is(a,div)>span{color:#81d8ff!important}\n.coopex-liquid #contato .contato-card{grid-column:2;grid-row:2;padding:20px 24px!important}\n.coopex-liquid #contato .contato-card h3{font-size:21px!important;letter-spacing:-.02em!important;margin:0 0 9px!important}\n.coopex-liquid #contato .contato-card p{margin:0 0 14px!important}\n.coopex-liquid #contato .mapa-card{grid-column:2;grid-row:1;padding:9px!important;min-width:0!important}\n.coopex-liquid #contato .mapa-card iframe{width:100%!important;height:clamp(220px,34vh,380px)!important;border-radius:16px!important;display:block!important}\n.coopex-liquid .glass-dialog,.coopex-liquid .modal-card{background:linear-gradient(145deg,#193c59,#0e2942)!important;color:#f2faff!important;border:1px solid rgba(175,225,255,.32)!important;border-radius:24px!important;box-shadow:0 28px 90px rgba(0,6,20,.50)!important}\n.coopex-liquid .glass-dialog::backdrop{background:rgba(0,9,23,.68)!important;backdrop-filter:blur(6px)}\n.coopex-liquid .glass-dialog-top{border-bottom-color:rgba(180,221,250,.22)!important}\n.coopex-liquid .glass-dialog-top button,.coopex-liquid .mini-btn,.coopex-liquid .mini-link{background:rgba(189,227,252,.13)!important;color:#f0faff!important;border:1px solid rgba(194,230,253,.25)!important}\n.coopex-liquid .glass-dialog-content{color:#dcebf8!important}\n.coopex-liquid .iframe-top{background:transparent!important;color:#f3faff!important;border-color:rgba(195,228,250,.20)!important}\n.coopex-liquid .modal-solicitacao{background:rgba(0,10,25,.74)!important}\n.coopex-liquid .modal-card iframe{background:#fff!important;border-radius:0 0 18px 18px!important}\n.coopex-liquid .floating-delivery{z-index:80!important;min-height:49px!important;border-radius:16px!important;bottom:max(17px,env(safe-area-inset-bottom))!important;right:clamp(15px,2.5vw,36px)!important;font-weight:800!important}\n.coopex-liquid .floating-delivery strong{color:#032d24!important}\n.coopex-liquid .footer-royal{width:100%!important;flex-shrink:0;background:linear-gradient(180deg,rgba(8,28,47,.87),#051522)!important;border-top:1px solid rgba(167,212,244,.16)!important;box-shadow:none!important;padding:11px 0!important;margin-top:auto!important}\n.coopex-liquid .footer-royal-grid{display:grid!important;grid-template-columns:1fr auto 1fr!important;gap:15px!important;align-items:center!important;min-height:48px!important}\n.coopex-liquid .footer-policy,.coopex-liquid .footer-copy{color:#c4daea!important;font-size:11.5px!important;font-weight:650!important;line-height:1.4!important;white-space:normal!important}\n.coopex-liquid .footer-copy{text-align:right!important;padding-right:0!important}\n.coopex-liquid .footer-logos{display:flex!important;align-items:center!important;gap:12px!important}\n.coopex-liquid .footer-logos .footer-logo-coopex,.coopex-liquid .footer-logos .footer-logo-somos{height:auto!important;max-height:44px!important;object-fit:contain!important;background:#f6fbff!important;border-radius:8px!important;padding:5px 8px!important;filter:none!important}\n.coopex-liquid .footer-logos .footer-logo-coopex{width:128px!important}\n.coopex-liquid .footer-logos .footer-logo-somos{width:auto!important;max-width:100px!important;height:38px!important}\n.coopex-liquid .site-flashes{padding:9px 0!important}\n@media(min-width:1151px){\n .coopex-liquid #servicos .secao,.coopex-liquid #parceiros .secao{display:flex!important;align-items:center!important;justify-content:center!important;padding-block:clamp(26px,5vh,56px)!important}\n}\n@media(min-width:1151px) and (max-height:830px){\n .coopex-liquid #inicio .hero-banner{min-height:345px!important}\n .coopex-liquid #inicio .hero-copy{padding:23px clamp(25px,3vw,45px)!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(29px,3.1vw,47px)!important;margin:9px 0 11px!important}\n .coopex-liquid #inicio .hero-copy>p{margin-bottom:13px!important}\n .coopex-liquid #inicio .selo-utilidade-box{margin-top:12px!important}\n .coopex-liquid .reviews-title,.coopex-liquid .review-card{min-height:132px!important;padding:13px 16px!important}\n .coopex-liquid main>.page-section>.secao{padding-block:23px!important}\n .coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{height:clamp(118px,18vh,170px)!important}\n .coopex-liquid #trabalhe .bau-img{height:120px!important}\n}\n@media(max-width:1150px){\n .coopex-liquid .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;min-height:69px!important;gap:12px!important}\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(225px,55vw)!important;max-height:59px!important}\n .coopex-liquid .topo .somos-wrap img{max-width:110px!important;height:38px!important}\n .coopex-liquid .topo .menu-btn{display:grid!important;place-items:center!important;width:47px!important;height:47px!important;padding:0!important;border-radius:14px!important;color:#184f88!important;background:rgba(255,255,255,.84)!important;border:1px solid #c6dff2!important;box-shadow:inset 0 1px 0 #fff,0 3px 8px rgba(16,61,105,.13)!important;font-size:24px!important}\n .coopex-liquid .topo .links{display:none!important;position:absolute!important;top:calc(100% + 9px)!important;left:0!important;right:0!important;z-index:101!important;padding:12px!important;background:linear-gradient(145deg,#f6fbff,#e1f0ff)!important;border:1px solid #fff!important;border-radius:20px!important;box-shadow:0 18px 36px rgba(0,13,34,.36)!important;max-height:calc(100vh - 115px);overflow-y:auto}\n .coopex-liquid.menu-open .topo .links{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:6px!important}\n .coopex-liquid .topo .links :is(button,a){font-size:14px!important;min-height:48px!important;white-space:normal!important;width:100%!important}\n .coopex-liquid #inicio .hero-copy{width:67%!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(32px,4.2vw,49px)!important}\n .coopex-liquid .reviews-grid{grid-template-columns:minmax(0,1fr)!important;gap:10px!important}\n .coopex-liquid .reviews-title{min-height:0!important;padding:14px 18px!important;display:grid!important;grid-template-columns:auto minmax(0,1fr)!important;gap:3px 14px!important;align-items:center}\n .coopex-liquid .reviews-title .google-pill{grid-row:1/span 2;align-self:center}\n .coopex-liquid .reviews-title h2{margin:0!important}\n .coopex-liquid .reviews-title p{margin:0!important}\n .coopex-liquid #servicos .card{padding:23px!important;min-height:0!important}\n .coopex-liquid #servicos .card li{font-size:14px!important}\n .coopex-liquid #sobre .two-col{grid-template-columns:minmax(0,1.3fr) minmax(240px,.8fr)!important}\n}\n@media(max-width:900px){\n .coopex-liquid #sobre .two-col,.coopex-liquid #trabalhe .trabalhe-grid,.coopex-liquid #contato .contato-grid{grid-template-columns:minmax(0,1fr)!important}\n .coopex-liquid #sobre .stats-modern{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px!important}\n .coopex-liquid #sobre .stats-modern .stat-card{padding:17px 14px!important;min-height:0!important;gap:4px}\n .coopex-liquid #sobre .stats-modern .stat-icon{position:static!important;transform:none!important;margin-bottom:7px!important}\n .coopex-liquid #sobre .info-grid-site{gap:10px!important}\n .coopex-liquid #contato .contato-grid>div:first-child,.coopex-liquid #contato .contato-card,.coopex-liquid #contato .mapa-card{grid-column:auto!important;grid-row:auto!important}\n .coopex-liquid #anuncie .anuncio-cta{grid-template-columns:minmax(0,1fr)!important;gap:8px!important}\n .coopex-liquid #anuncie .anuncio-cta a{grid-column:1;grid-row:auto;justify-self:start;margin-top:7px}\n}\n@media(max-width:680px){\n .coopex-liquid{font-size:14px;background-attachment:scroll!important}\n .coopex-liquid .container,.coopex-liquid #sobre .info-grid-site{width:calc(100% - 24px)!important}\n .coopex-liquid .topo{padding:6px 0 5px!important}\n .coopex-liquid .topo .container.nav{width:calc(100% - 16px)!important;min-height:62px!important;border-radius:19px!important;padding:7px 11px!important;gap:9px!important}\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(185px,47vw)!important;max-height:49px!important}\n .coopex-liquid .topo .somos-wrap img{height:29px!important;max-width:76px!important}\n .coopex-liquid .topo .menu-btn{width:41px!important;height:41px!important;font-size:21px!important;border-radius:12px!important}\n .coopex-liquid .topo .links{top:calc(100% + 6px)!important;border-radius:17px!important}\n .coopex-liquid #inicio .hero{padding:7px 0 6px!important}\n .coopex-liquid #inicio .hero-banner{flex-direction:column!important;min-height:0!important;height:auto!important;border-radius:24px!important}\n .coopex-liquid #inicio .hero-copy{width:100%!important;min-height:0!important;height:auto!important;order:0!important;padding:24px 19px 22px!important}\n .coopex-liquid #inicio .hero-copy h1{font-size:clamp(30px,8.2vw,44px)!important;letter-spacing:-.04em!important;max-width:none!important;margin:12px 0!important;text-wrap:pretty}\n .coopex-liquid #inicio .hero-copy>p{font-size:15px!important;line-height:1.53!important;margin-bottom:17px!important}\n .coopex-liquid #inicio .hero-shade{background:linear-gradient(150deg,rgba(10,39,65,.20),transparent 62%)!important}\n .coopex-liquid #inicio .hero-bg{position:relative!important;inset:auto!important;order:1!important;width:100%!important;height:clamp(160px,49vw,290px)!important;z-index:2!important;object-fit:cover!important;border-top:1px solid rgba(216,237,255,.20)!important}\n .coopex-liquid #inicio .hero-placeholder-bg{padding:20px!important}\n .coopex-liquid #inicio .hero-placeholder-bg strong{font-size:17px!important}\n .coopex-liquid #inicio .hero-placeholder-bg span{font-size:13px!important}\n .coopex-liquid .actions{flex-direction:column!important;gap:9px!important}\n .coopex-liquid .actions .btn{width:100%!important;min-height:48px!important}\n .coopex-liquid #inicio .selo-utilidade-box{width:100%!important;margin-top:13px!important;padding:10px 12px!important}\n .coopex-liquid #inicio .selo-utilidade-box img{width:48px!important;height:48px!important}\n .coopex-liquid .home-reviews{padding:8px 0 18px!important}\n .coopex-liquid .reviews-title{display:block!important;padding:16px!important}\n .coopex-liquid .reviews-title h2{margin:9px 0 5px!important}\n .coopex-liquid .reviews-cards{grid-template-columns:minmax(0,1fr)!important;gap:9px!important}\n .coopex-liquid .review-card{min-height:0!important;padding:15px 16px!important}\n .coopex-liquid main>.page-section>.secao{padding:21px 0!important}\n .coopex-liquid main .secao :is(.center,.two-col,.work-info,.contato) h2{font-size:clamp(29px,7.8vw,37px)!important;text-wrap:pretty}\n .coopex-liquid .center{margin-bottom:20px!important}\n .coopex-liquid .center p{font-size:14px!important}\n .coopex-liquid #sobre .two-col{gap:13px!important}\n .coopex-liquid #sobre .two-col>div:first-child{padding:20px!important}\n .coopex-liquid #sobre .stats-modern,.coopex-liquid #sobre .info-grid-site,.coopex-liquid #servicos .cards,.coopex-liquid #anuncie .bau-ads-grid,.coopex-liquid #anuncie .anuncio-info-grid{grid-template-columns:minmax(0,1fr)!important;gap:11px!important}\n .coopex-liquid #sobre .stats-modern .stat-card{padding:15px 15px 15px 69px!important;min-height:82px!important;position:relative!important}\n .coopex-liquid #sobre .stats-modern .stat-icon{position:absolute!important;left:13px!important;top:50%!important;transform:translateY(-50%)!important}\n .coopex-liquid #sobre .info-grid-site{margin-top:13px!important}\n .coopex-liquid #servicos .card{padding:23px!important;border-radius:23px!important}\n .coopex-liquid #servicos .card-icon{width:54px!important;height:54px!important;font-size:27px!important;margin-bottom:17px!important}\n .coopex-liquid #servicos .card h3{font-size:25px!important}\n .coopex-liquid #parceiros .partner-carousel-area{grid-template-columns:34px minmax(0,1fr) 34px!important;gap:6px!important}\n .coopex-liquid #parceiros .partner-carousel{border-radius:19px!important;padding:9px!important}\n .coopex-liquid #parceiros .partner-track{grid-auto-columns:clamp(138px,43vw,176px)!important;gap:8px!important}\n .coopex-liquid #parceiros .partner-carousel .partner{min-height:134px!important;padding:12px 9px!important;border-radius:13px!important;gap:7px!important}\n .coopex-liquid #parceiros .partner-carousel .partner img{height:70px!important}\n .coopex-liquid #parceiros .partner-carousel .partner span{font-size:12px!important}\n .coopex-liquid #parceiros .partner-arrow{width:34px!important;height:42px!important;border-radius:12px!important;font-size:24px!important}\n .coopex-liquid #anuncie .bau-ad-card img,.coopex-liquid #anuncie .bau-ad-placeholder{height:200px!important}\n .coopex-liquid #anuncie .anuncio-cta{padding:19px!important}\n .coopex-liquid #anuncie .anuncio-cta a{width:100%!important;justify-self:stretch}\n .coopex-liquid #trabalhe .work-form{grid-template-columns:minmax(0,1fr)!important;gap:13px!important}\n .coopex-liquid #trabalhe .docs-list{grid-template-columns:minmax(0,1fr)!important}\n .coopex-liquid #trabalhe .work-info,.coopex-liquid #trabalhe .work-form{padding:19px!important}\n .coopex-liquid #contato .contact-list{grid-template-columns:minmax(0,1fr)!important;gap:9px!important}\n .coopex-liquid #contato .contact-list a,.coopex-liquid #contato .contact-list>div{min-height:0!important}\n .coopex-liquid #contato .contato-grid>div:first-child{padding:19px!important}\n .coopex-liquid #contato .mapa-card iframe{height:245px!important}\n .coopex-liquid .footer-royal{padding:15px 0 calc(65px + env(safe-area-inset-bottom))!important}\n .coopex-liquid .footer-royal-grid{grid-template-columns:1fr!important;justify-items:center!important;gap:10px!important}\n .coopex-liquid .footer-logos{grid-row:1!important}\n .coopex-liquid .footer-policy,.coopex-liquid .footer-copy{text-align:center!important;justify-self:center!important;font-size:11px!important}\n .coopex-liquid .floating-delivery{width:auto!important;min-width:48px!important;min-height:48px!important;right:12px!important;bottom:max(12px,env(safe-area-inset-bottom))!important;padding:10px 13px!important}\n .coopex-liquid .floating-delivery strong{display:inline!important;font-size:12px!important}\n}\n@media(max-width:350px){\n .coopex-liquid .topo .brand .coopex-brand-official{width:min(155px,43vw)!important}\n .coopex-liquid .topo .somos-wrap img{max-width:62px!important;height:25px!important}\n .coopex-liquid .topo .container.nav{gap:6px!important}\n .coopex-liquid #inicio .hero-copy{padding:20px 16px!important}\n}\n@media(prefers-reduced-motion:reduce){.coopex-liquid *,.coopex-liquid *:before,.coopex-liquid *:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}\n\n</style>\n\n<script>\n(function(){\n  function refreshNavigation(){\n    const menu=document.querySelector('.menu-btn');\n    if(menu)menu.setAttribute('aria-expanded',String(document.body.classList.contains('menu-open')));\n    document.querySelectorAll('#mainNavigation .tab-link').forEach(function(btn){\n      if(btn.classList.contains('active'))btn.setAttribute('aria-current','page');\n      else btn.removeAttribute('aria-current');\n    });\n  }\n  document.addEventListener('DOMContentLoaded',function(){\n    refreshNavigation();\n    const nav=document.querySelector('#mainNavigation');\n    if(nav)new MutationObserver(refreshNavigation).observe(nav,{attributes:true,subtree:true,attributeFilter:['class']});\n    new MutationObserver(refreshNavigation).observe(document.body,{attributes:true,attributeFilter:['class']});\n  });\n})();\n</script>\n\n<style id=\"crystal-light-2026\">\n/* Crystal Light: white / royal blue, reflective optical surfaces */\nbody.coopex-liquid.crystal-light{--lg-white:#123a69;--lg-muted:#466480;--lg-border:rgba(255,255,255,.94);--lg-panel:linear-gradient(145deg,rgba(255,255,255,.89),rgba(224,240,255,.43) 50%,rgba(255,255,255,.72));--lg-shadow:0 14px 32px rgba(32,91,159,.12),0 2px 5px rgba(35,96,160,.09),inset 0 2px 2px #fff,inset 0 -2px 5px rgba(95,155,218,.20);--azul-escuro:#143d72;--texto:#143d72;--muted:#486781;--borda:#cddff3;color:#143d72!important;background:radial-gradient(ellipse at 88% 9%,#b2daff 0%,transparent 42%),radial-gradient(ellipse at 8% 56%,#c8e6ff 0%,transparent 48%),radial-gradient(ellipse at 92% 85%,#d6f3eb 0%,transparent 38%),linear-gradient(140deg,#f9fcff,#e5f1ff 58%,#f8fbff)!important;background-attachment:fixed!important}\n.crystal-light .topo{background:transparent!important;padding:10px 0 5px!important}\n.crystal-light .topo .container.nav{background:linear-gradient(170deg,rgba(255,255,255,.93),rgba(231,245,255,.58) 55%,rgba(255,255,255,.85))!important;border:1.5px solid #fff!important;border-radius:24px!important;box-shadow:0 10px 25px #4477ac25,inset 0 2px 2px #fff,inset 0 -3px 6px #9cc8eb50!important;backdrop-filter:blur(24px) saturate(155%)!important;-webkit-backdrop-filter:blur(24px) saturate(155%)!important;grid-template-columns:minmax(185px,clamp(185px,18vw,260px)) auto minmax(0,1fr)!important;gap:18px!important}\n.crystal-light .topo .brand .coopex-brand-official{width:100%!important;max-width:260px!important;max-height:75px!important;mix-blend-mode:multiply!important}\n.crystal-light .topo .somos-wrap{background:linear-gradient(150deg,#3385db,#0750a9 68%,#124579)!important;border:1px solid #8bc5f5!important;border-radius:15px!important;padding:4px 10px!important;box-shadow:inset 0 2px 2px #ffffff66,0 4px 12px #185ea63b!important}\n.crystal-light .topo .somos-wrap img{height:44px!important;width:78px!important;max-width:none!important}\n.crystal-light .topo .links{justify-content:center!important;gap:clamp(2px,.35vw,8px)!important}\n.crystal-light .topo .links :is(button,a){color:#164b83!important;font-size:clamp(12px,.93vw,15px)!important;padding:12px clamp(6px,.66vw,13px)!important;border-radius:16px!important}\n.crystal-light .topo .links :is(button,a).active,.crystal-light .btn.primary,.crystal-light .floating-delivery{color:#fff!important;background:linear-gradient(160deg,#80ceff 0%,#3999ef 26%,#0865cc 60%,#064ba6 100%)!important;border:1.5px solid #8dd0ff!important;box-shadow:inset 0 2px 2px #ffffffb5,inset 0 -3px 5px #003d9b50,0 7px 17px #145fbd38!important}\n.crystal-light .floating-delivery strong{color:#fff!important}\n.crystal-light .btn.secondary,.crystal-light .about-open,.crystal-light .see-partners,.crystal-light .partner-arrow{color:#1358a1!important;background:linear-gradient(160deg,#fff9,#e0f1ff73 55%,#fff9)!important;border:1.5px solid #fff!important;box-shadow:inset 0 2px 2px #fff,inset 0 -3px 5px #83b8e44a,0 5px 14px #2f77ba23!important;backdrop-filter:blur(16px) saturate(150%)!important}\n.crystal-light .tag,.crystal-light .tag.verde{color:#155da5!important;background:linear-gradient(150deg,#ffffffd9,#d9efff88)!important;border:1px solid #fff!important;box-shadow:inset 0 1px 1px #fff,0 3px 8px #2466a216!important}\n.crystal-light #inicio .hero-banner{min-height:clamp(340px,46vh,560px)!important;background:linear-gradient(125deg,#f8fcff,#d4eaff)!important;border:2px solid #fff!important;box-shadow:0 16px 42px #2d72b42b,inset 0 2px 2px #fff!important}\n.crystal-light #inicio .hero-bg{width:65%!important;object-position:center!important}\n.crystal-light #inicio .hero-shade{background:linear-gradient(90deg,#f8fcff 0%,#edf7ff 30%,#eff8ffd9 39%,#e4f3ff66 52%,transparent 69%)!important}\n.crystal-light #inicio .hero-copy{width:min(56%,720px)!important;padding:clamp(25px,3vw,48px)!important}\n.crystal-light #inicio .hero-copy h1{color:#103b74!important;font-weight:760!important;font-size:clamp(31px,3.25vw,57px)!important;text-shadow:0 1px 1px #fff!important}\n.crystal-light #inicio .hero-copy>p{color:#365977!important;font-size:clamp(15px,1.13vw,18px)!important}\n.crystal-light #inicio .hero-placeholder-bg{background:linear-gradient(140deg,#dff0ff,#b4d8ff)!important;color:#174678!important}\n.crystal-light #inicio .hero-placeholder-bg span{color:#476c91!important}\n.crystal-light #inicio .selo-utilidade-box{background:linear-gradient(145deg,#fffce9,#ffffffe6 30%,#d8ecff80)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(12px)!important}\n.crystal-light #inicio .selo-utilidade-box strong{color:#164576!important}\n.crystal-light #inicio .selo-utilidade-box p{color:#436582!important}\n.crystal-light :is(.reviews-title,.review-card,.stats-modern .stat-card,.info-grid-site article,.card,.bau-ad-card,.anuncio-info-grid article,.anuncio-cta,.work-info,.work-form,.contact-list a,.contact-list>div,.contato-card,.mapa-card){background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(16px) saturate(145%)!important;-webkit-backdrop-filter:blur(16px) saturate(145%)!important;color:#143d72!important}\n.crystal-light .reviews-grid{gap:12px!important;grid-template-columns:minmax(190px,.8fr) minmax(0,3fr)!important}\n.crystal-light .reviews-title,.crystal-light .review-card{min-height:122px!important;padding:14px 17px!important}\n.crystal-light .reviews-title h2,.crystal-light .review-top strong{color:#163d70!important}\n.crystal-light .reviews-title p,.crystal-light .review-card p,.crystal-light .review-top small,.crystal-light .review-date{color:#496680!important}\n.crystal-light .google-pill{background:#ffffffb3!important;color:#245788!important;border:1px solid #fff!important}\n.crystal-light .google-source{display:block;color:#075bb7;font-weight:750;margin-top:7px;font-size:12px;text-decoration:underline;text-underline-offset:3px}\n.crystal-light .stars{color:#ba790b!important}\n.crystal-light main .secao :is(h2,h3),.crystal-light #sobre .stat-card strong,.crystal-light #trabalhe .docs-box summary,.crystal-light #contato .contact-list :is(a,div)>strong{color:#153d71!important}\n.crystal-light main .secao :is(p,small),.crystal-light #sobre .texto-sobre-admin,.crystal-light #sobre .info-grid-site p,.crystal-light #servicos .service-intro,.crystal-light #servicos .card li,.crystal-light #anuncie .anuncio-info-grid p,.crystal-light #anuncie .anuncio-cta p,.crystal-light #trabalhe .bau-subtitle,.crystal-light #trabalhe .docs-list li,.crystal-light #trabalhe .work-form label,.crystal-light #contato .contact-list :is(a,div)>small{color:#3b5b79!important}\n.crystal-light #sobre .two-col>div:first-child,.crystal-light #contato .contato-grid>div:first-child{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(16px)!important}\n.crystal-light #sobre .stat-icon,.crystal-light #servicos .card-icon{background:linear-gradient(145deg,#fff,#cbe7ff 65%,#e8f8ff)!important;border:1px solid #fff!important;box-shadow:var(--lg-shadow)!important}\n.crystal-light #servicos .card.destaque,.crystal-light #anuncie .anuncio-cta{background:linear-gradient(140deg,#ffffffd9,#d4f1e8a0,#e6f4ffb3)!important;border-color:#fff!important}\n.crystal-light #servicos .card li{border-top-color:#91b7d54a!important}\n.crystal-light #servicos .card li:before{background:#158bc7!important}\n.crystal-light #parceiros .partner-carousel{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important}\n.crystal-light #parceiros .partner-carousel .partner{background:linear-gradient(145deg,#fff,#f2f8ffb3)!important;border:1.5px solid #fff!important;box-shadow:0 5px 14px #3e77ab20,inset 0 2px 2px #fff!important}\n.crystal-light #anuncie .bau-ad-card strong{color:#174778!important}\n.crystal-light #anuncie .bau-ad-card img,.crystal-light #anuncie .bau-ad-placeholder{background:#f5faffb0!important}\n.crystal-light #trabalhe .bau-box,.crystal-light #trabalhe .docs-box,.crystal-light #trabalhe .docs-list li{background:#ffffff80!important;border:1px solid #fff!important}\n.crystal-light #trabalhe .docs-box summary span{color:#1864ae!important}\n.crystal-light #trabalhe .work-form :is(input:not([type=checkbox]),select){color:#153d71!important;background:#f9fcffdb!important;border:1px solid #bfd6ef!important;color-scheme:light!important;box-shadow:inset 0 2px 5px #4b80b210!important}\n.crystal-light #trabalhe .work-form select option{background:#fff;color:#153d71}\n.crystal-light #contato .contact-list :is(a,div)>span{color:#247bc8!important}\n.crystal-light .glass-dialog,.crystal-light .modal-card{background:linear-gradient(145deg,#fff,#e4f1ff)!important;color:#173e72!important;border:1px solid #fff!important}\n.crystal-light .glass-dialog-content,.crystal-light .iframe-top{color:#173e72!important}\n.crystal-light .glass-dialog-top button,.crystal-light .mini-btn,.crystal-light .mini-link{color:#16589e!important;background:#fff!important;border:1px solid #b9d6ef!important}\n.crystal-light .home-partners{margin-block:1px 15px!important;padding:17px 22px 15px;border-radius:25px;border:1.5px solid #fff;background:var(--lg-panel);box-shadow:var(--lg-shadow);backdrop-filter:blur(18px);min-width:0}\n.crystal-light .partners-heading{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}\n.crystal-light .eyebrow{color:#2b75bb;font-weight:750;font-size:10px;letter-spacing:.12em}\n.crystal-light .partners-heading h2{color:#123f78;font-size:clamp(19px,1.55vw,28px);line-height:1.15;letter-spacing:-.025em;margin:4px 0 0}\n.crystal-light .see-partners{cursor:pointer;border-radius:13px;padding:9px 13px;font-weight:750;white-space:nowrap;font-size:12px}\n.crystal-light .home-partner-track{display:flex;gap:11px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin;scrollbar-color:#9fc8eb transparent;padding:2px 3px 8px}\n.crystal-light .home-partner{flex:0 0 clamp(115px,10vw,160px);height:100px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;min-width:0;padding:8px;border:1px solid #fff;border-radius:15px;background:linear-gradient(155deg,#fff,#e8f4ff9c);box-shadow:inset 0 2px 2px #fff,0 3px 9px #3c7ab521;scroll-snap-align:start;text-align:center}\n.crystal-light .home-partner img{width:100%;height:60px;object-fit:contain}\n.crystal-light .home-partner span{font-size:11px;font-weight:650;line-height:1.2;color:#224f7d}\n.crystal-light .footer-royal{background:linear-gradient(150deg,#ffffffaf,#d8eaff95)!important;border-top:1px solid #fff!important;box-shadow:0 -5px 24px #2b72b010!important;padding:9px 0!important}\n.crystal-light .footer-royal-grid{min-height:46px!important;gap:12px!important}\n.crystal-light .footer-policy,.crystal-light .footer-copy{color:#3c638b!important;font-size:11px!important}\n.crystal-light .footer-logos .footer-logo-coopex{width:140px!important;max-height:43px!important;background:transparent!important;mix-blend-mode:multiply}\n.crystal-light .footer-logos .footer-logo-somos{background:linear-gradient(145deg,#398bdc,#0751a6)!important;height:42px!important;width:78px!important;max-width:78px!important;border-radius:11px!important;padding:3px 7px!important}\n@media(min-width:1151px) and (max-height:900px){.crystal-light #inicio .hero-banner{min-height:315px!important}.crystal-light #inicio .hero-copy{padding:22px 35px!important}.crystal-light #inicio .hero-copy h1{font-size:clamp(30px,2.9vw,47px)!important}.crystal-light .home-partner{height:81px}.crystal-light .home-partner img{height:49px}.crystal-light .home-partners{padding:12px 17px 10px}.crystal-light .home-reviews{padding-bottom:12px!important}}\n@media(max-width:1150px){.crystal-light .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;gap:10px!important}.crystal-light .topo .links{background:linear-gradient(145deg,#fff,#dceeff)!important}.crystal-light .reviews-grid{grid-template-columns:1fr!important}.crystal-light #inicio .hero-copy{width:64%!important}}\n@media(max-width:680px){body.coopex-liquid.crystal-light{background-attachment:scroll!important}.crystal-light .topo .container.nav{padding:6px 9px!important;gap:7px!important}.crystal-light .topo .brand .coopex-brand-official{width:min(100%,190px)!important;max-height:55px!important}.crystal-light .topo .somos-wrap{padding:3px 5px!important;border-radius:10px!important}.crystal-light .topo .somos-wrap img{height:32px!important;width:57px!important}.crystal-light #inicio .hero-copy{width:100%!important;padding:23px 19px!important}.crystal-light #inicio .hero-copy h1{font-size:clamp(29px,8vw,42px)!important}.crystal-light #inicio .hero-bg{width:100%!important;height:clamp(185px,55vw,300px)!important}.crystal-light #inicio .hero-shade{background:linear-gradient(145deg,#ffffff5c,transparent)!important}.crystal-light .partners-heading{align-items:flex-start;flex-direction:column;gap:9px}.crystal-light .home-partners{padding:15px!important;border-radius:21px}.crystal-light .home-partner{height:96px;flex-basis:124px}.crystal-light .footer-royal{padding:14px 0 70px!important}.crystal-light .reviews-cards{grid-template-columns:1fr!important}.crystal-light .review-card{min-height:0!important}}\n</style>\n<style id=\"prism-glass\">\nbody.prism{background:radial-gradient(ellipse at 15% 25%,#b3d7ff 0,transparent 44%),radial-gradient(ellipse at 90% 45%,#b3e0ff 0,transparent 45%),linear-gradient(130deg,#fff,#e3f0ff 55%,#f6fbff)!important;--lg-panel:linear-gradient(150deg,#ffffffc9 0%,#d8eaff65 42%,#ffffff91 65%,#b4d7ff62 100%);--lg-shadow:0 9px 25px #164e9f25,0 2px 4px #2363b425,inset 0 2px 2px #fff,inset 0 -4px 8px #6caae65c;--lg-border:#fff}\nbody.prism:before{display:block!important;z-index:-1;background:radial-gradient(ellipse at 80% 15%,#ffffffc0,transparent 28%),linear-gradient(125deg,transparent 32%,#ffffff65 40%,transparent 52%);pointer-events:none}\nbody.prism .topo .container.nav,body.prism .home-partners,body.prism .reviews-title,body.prism .review-card,body.prism #sobre .two-col>div:first-child,body.prism #sobre .info-grid-site article,body.prism #servicos .card,body.prism #trabalhe .work-info,body.prism #trabalhe .work-form,body.prism #anuncie .bau-ad-card,body.prism #anuncie .anuncio-info-grid article,body.prism #contato .contato-grid>div:first-child,body.prism .contato-card,body.prism .mapa-card{background:var(--lg-panel)!important;border:1.5px solid #fff!important;box-shadow:var(--lg-shadow)!important;backdrop-filter:blur(18px) saturate(150%)!important;-webkit-backdrop-filter:blur(18px) saturate(150%)!important}\nbody.prism .topo .somos-wrap{background:linear-gradient(155deg,#fff8,#badcff80)!important;border:1px solid white!important;box-shadow:var(--lg-shadow)!important}\nbody.prism .topo .somos-wrap img{filter:drop-shadow(0 2px 3px #164e9f26)!important}\nbody.prism .btn.primary,body.prism .links :is(button,a).active{background:linear-gradient(165deg,#b7e4ff 0%,#58a8fa 17%,#176bdd 48%,#0644b7 80%,#3278e3)!important;box-shadow:0 7px 15px #164db43b,inset 0 2px 2px #fff9,inset 0 -3px 6px #003e9d70!important}\nbody.prism #servicos .card-icon{width:72px!important;height:72px!important;color:#fff!important;background:linear-gradient(155deg,#b9e6ff,#4393ef 42%,#1159c4)!important;border:1px solid #fff!important;box-shadow:0 10px 22px #246dc84a,inset 0 2px 3px #fff9,inset 0 -4px 7px #0645a155!important}\nbody.prism .card-icon svg{width:41px;height:41px}\nbody.prism .home-partner-track{scrollbar-width:none!important}\nbody.prism .home-partner-track::-webkit-scrollbar{display:none}\nbody.prism .home-partner{background:linear-gradient(145deg,#ffffffec,#e1efffb0)!important;border:1px solid white!important;box-shadow:0 3px 9px #396ab51f,inset 0 2px 2px #fff!important}\nbody.prism .all-partners-dialog{width:min(1000px,94vw);max-width:1000px}\nbody.prism .all-partners-dialog .home-partner-track{display:grid;grid-template-columns:repeat(auto-fit,minmax(115px,1fr));overflow:visible;gap:10px;padding:15px 0}\nbody.prism .all-partners-dialog .home-partner{height:96px}\nbody.prism .all-partners-dialog .home-partner img{height:60px}\nbody.prism .footer-logos .footer-logo-somos{background:transparent!important}\nbody.prism #sobre .texto-sobre-admin{display:-webkit-box!important;-webkit-box-orient:vertical!important;-webkit-line-clamp:5!important;overflow:hidden!important}\nbody.prism #sobre .about-open{display:inline-block!important}\n@media(min-width:1050px) and (min-height:650px){\nbody.prism{height:100dvh;min-height:0!important;overflow:hidden}\nbody.prism .topo{flex:0 0 auto;padding:5px 0!important}\nbody.prism .topo .container.nav{min-height:58px!important;padding:4px 16px!important;border-radius:19px!important}\nbody.prism .topo .brand .coopex-brand-official{max-height:52px!important}\nbody.prism .topo .somos-wrap img{height:32px!important}\nbody.prism main{flex:1 1 auto!important;min-height:0!important;overflow:hidden!important}\nbody.prism main>.page-section.active{flex:1 1 0!important;min-height:0!important;overflow:hidden!important}\nbody.prism main>#inicio.active{display:grid!important;grid-template-rows:minmax(0,1fr) auto auto;gap:8px}\nbody.prism #inicio .hero{padding:0!important;min-height:0!important;display:flex}\nbody.prism #inicio .hero-container{height:100%;min-height:0}\nbody.prism #inicio .hero-banner{height:100%!important;min-height:0!important;border-radius:25px!important}\nbody.prism #inicio .hero-copy{padding:12px clamp(20px,2.5vw,40px)!important;justify-content:center!important}\nbody.prism #inicio .hero-copy h1{font-size:clamp(24px,min(3.1vw,5.5vh),48px)!important;margin:6px 0!important;line-height:1.06!important}\nbody.prism #inicio .hero-copy>p{font-size:clamp(12px,1.8vh,16px)!important;line-height:1.35!important;margin:0 0 8px!important}\nbody.prism #inicio .selo-utilidade-box{margin-top:8px!important;padding:5px 10px!important}\nbody.prism #inicio .selo-utilidade-box img{width:36px!important;height:36px!important}\nbody.prism #inicio .selo-utilidade-box p{font-size:10.5px!important}\nbody.prism .tag{padding:4px 9px!important;font-size:11px!important}\nbody.prism .btn{min-height:35px!important;padding:8px 14px!important;font-size:12px!important}\nbody.prism .home-reviews{padding:0!important;min-height:0}\nbody.prism .reviews-title,body.prism .review-card{min-height:0!important;height:clamp(90px,16vh,135px)!important;padding:8px 12px!important;border-radius:17px!important;overflow:hidden}\nbody.prism .reviews-title h2{font-size:18px!important;margin:3px 0!important}\nbody.prism .reviews-title p,body.prism .review-card p{font-size:12px!important;line-height:1.3!important}\nbody.prism .review-card p{display:-webkit-box!important;-webkit-box-orient:vertical;-webkit-line-clamp:3!important;overflow:hidden!important}\nbody.prism .avatar-google,body.prism .avatar-google-img{width:27px!important;height:27px!important}\nbody.prism .stars{margin:2px 0!important;font-size:13px!important}\nbody.prism .home-partners{margin-block:0!important;padding:8px 13px!important;border-radius:19px!important}\nbody.prism .partners-heading{margin-bottom:6px!important}\nbody.prism .partners-heading h2{font-size:18px!important;margin:0!important}\nbody.prism .eyebrow{font-size:9px!important}\nbody.prism .home-partner-track{padding:2px 2px 3px!important}\nbody.prism .home-partner{height:clamp(56px,9.5vh,86px)!important;flex-basis:clamp(100px,10vw,155px)!important;padding:4px!important}\nbody.prism .home-partner img{height:clamp(29px,5.8vh,55px)!important}\nbody.prism .home-partner span{font-size:10px!important}\nbody.prism .footer-royal{padding:3px 0!important}\nbody.prism .footer-royal-grid{min-height:30px!important}\nbody.prism .footer-logos .footer-logo-coopex,body.prism .footer-logos .footer-logo-somos{max-height:29px!important}\nbody.prism .floating-delivery{bottom:7px!important;min-height:34px!important;padding:6px 10px!important}\nbody.prism main>.page-section:not(#inicio)>.secao{padding:12px 0!important;overflow:auto!important;min-height:0!important}\nbody.prism #sobre .two-col>div:first-child{padding:18px!important}\nbody.prism #sobre .stats-modern .stat-card{min-height:65px!important;padding-block:8px!important}\nbody.prism #sobre .info-grid-site{margin-top:12px!important}\nbody.prism #sobre .info-grid-site article{padding:12px!important}\nbody.prism #servicos .card{min-height:0!important;padding:24px!important}\nbody.prism #servicos .card-icon{margin-bottom:12px!important}\nbody.prism #anuncie .bau-ad-card img{height:clamp(80px,18vh,180px)!important}\nbody.prism #trabalhe .bau-img{height:clamp(70px,15vh,125px)!important}\nbody.prism #contato .mapa-card iframe{height:clamp(140px,30vh,300px)!important}\n}\n@media(max-width:1049px),(max-height:649px){body.prism{overflow-x:hidden!important}body.prism #sobre .texto-sobre-admin{-webkit-line-clamp:6!important}}\n</style><style>.links a.tab-link{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;cursor:pointer;white-space:nowrap}.brand.tab-link{text-decoration:none}</style><style id=\"luminous-reference\">\nbody.prism.luminous{--glass:linear-gradient(155deg,#ffffffeb 0%,#d6e8ff9c 23%,#a7ceff7a 50%,#eef7ffd9 76%,#b3d6ffb0 100%);--edge:0 8px 17px #1649a542,0 2px 5px #1751a42e,inset 0 2px 2px #fff,inset 0 -2px 4px #8cecffc7,inset 2px 0 3px #ffffffa8;--royal:linear-gradient(175deg,#87d8ff 0%,#2684ff 16%,#084be2 35%,#0017b3 68%,#0a30d0 87%,#48caff 100%);background:radial-gradient(ellipse at 8% 24%,#f1f6ff 0,transparent 46%),radial-gradient(ellipse at 94% 7%,#0869e8 0,transparent 35%),radial-gradient(ellipse at 75% 95%,#83c6ff 0,transparent 55%),linear-gradient(128deg,#155bc6 0%,#d7e5ff 13%,#a6c7f5 55%,#65b4fd 100%)!important;color:#071652!important}\nbody.prism.luminous:before{position:fixed!important;inset:0!important;content:\"\";background:linear-gradient(132deg,transparent 3%,#e9fbffbd 3.3%,transparent 6%),linear-gradient(135deg,transparent 78%,#31c6ff80 85%,#dcffffdc 85.2%,#067de377 85.6%,transparent 92%)!important;z-index:-1!important;pointer-events:none}\nbody.luminous .container{width:96%!important;max-width:1900px!important}\nbody.prism.luminous .topo{padding:4px 0 7px!important}\nbody.prism.luminous .topo .container.nav{display:grid!important;grid-template-columns:minmax(160px,18%) minmax(90px,9%) minmax(0,1fr)!important;gap:clamp(8px,2vw,35px)!important;padding:5px 16px!important;min-height:65px!important;background:var(--glass)!important;border:1.5px solid #f9ffff!important;border-radius:34px!important;box-shadow:var(--edge)!important}\nbody.prism.luminous .topo .brand .coopex-brand-official{width:clamp(150px,14vw,245px)!important;max-height:65px!important;object-fit:contain!important;mix-blend-mode:multiply!important}\nbody.prism.luminous .topo .somos-wrap{position:static!important;transform:none!important;justify-self:center;width:clamp(90px,8vw,140px)!important;height:clamp(43px,5.7vh,64px)!important;padding:3px 10px!important;border:1.5px solid #a5eaff!important;border-radius:21px!important;background:var(--royal)!important;box-shadow:0 6px 14px #01329d65,inset 0 2px 3px #f4ffffbf,inset 0 -3px 4px #61ddff!important}\nbody.prism.luminous .topo .somos-wrap img{height:100%!important;width:100%!important;max-width:none!important;object-fit:contain!important;transform:scale(1.18);filter:none!important}\nbody.prism.luminous .topo .links{padding:0!important;gap:5px!important;display:flex!important;justify-content:space-between!important;align-items:center!important;width:100%!important;margin:0!important}\nbody.prism.luminous .topo .links .tab-link{display:flex!important;flex:1 1 auto;align-items:center;justify-content:center;gap:8px!important;min-height:clamp(38px,5.5vh,55px)!important;border-radius:999px!important;background:linear-gradient(170deg,#ffffffc4,#c2deff7d 45%,#a2caff92 72%,#e8f8ffce)!important;border:1px solid #e9fcff!important;box-shadow:inset 0 2px 2px #fff9,inset 0 -2px 4px #6bbaff78,0 3px 8px #2e5eaa2e!important;color:#07165a!important;font-size:clamp(11px,.9vw,16px)!important;font-weight:750!important;padding:8px 12px!important;white-space:nowrap}\nbody.prism.luminous .topo .links .tab-link svg{width:clamp(18px,1.7vw,27px);height:clamp(18px,1.7vw,27px);flex:none}\nbody.prism.luminous .topo .links .tab-link.active,body.prism.luminous .btn.primary,body.prism.luminous .floating-delivery,body.prism.luminous .loop-arrow{background:var(--royal)!important;color:white!important;border:1.5px solid #a4eaff!important;box-shadow:0 5px 13px #002eae66,inset 0 2px 3px #fff9,inset 0 -3px 4px #44d9ff!important}\nbody.prism.luminous #inicio .hero-banner{border-radius:30px!important;border:1.5px solid #e9ffff!important;background:linear-gradient(120deg,#eaf4ff,#b5d2ff)!important;box-shadow:var(--edge)!important;isolation:isolate}\nbody.prism.luminous #inicio .hero-bg{width:67%!important;clip-path:polygon(13% 0,100% 0,100% 100%,0 100%);object-fit:cover!important;object-position:center!important}\nbody.prism.luminous #inicio .hero-shade{background:linear-gradient(110deg,#eaf3ffeb 0%,#dbeaffcf 24%,#b3d3ff90 35%,transparent 45%)!important}\nbody.luminous .hero-prism-ribbon{position:absolute;top:-12%;left:34%;width:8%;height:124%;transform:skewX(-19deg);background:linear-gradient(90deg,#e4fcffce,#65b8ffad 12%,#0069e8cd 38%,#00c9f69e 72%,#edffff 83%,#4bc8ff50 87%,transparent);box-shadow:-4px 0 14px #dcffffba,5px 0 15px #33cbff9e;z-index:2;pointer-events:none}\nbody.prism.luminous #inicio .hero-copy{z-index:3!important;width:41%!important;padding:clamp(14px,2.1vw,44px)!important}\nbody.prism.luminous #inicio .hero-copy h1{color:#061053!important;letter-spacing:-.045em!important;font-weight:820!important;font-size:clamp(26px,min(3.05vw,5.3vh),53px)!important;line-height:1.03!important;text-shadow:0 1px 1px #fff8!important}\nbody.prism.luminous #inicio .hero-copy>p{color:#08255c!important;font-weight:520!important;font-size:clamp(13px,1vw,19px)!important}\nbody.prism.luminous #inicio .actions{display:flex!important;gap:12px!important}\nbody.prism.luminous #inicio .actions .btn{flex:1;white-space:nowrap;border-radius:999px!important;min-height:clamp(34px,5.5vh,52px)!important;font-size:clamp(11px,.95vw,17px)!important}\nbody.prism.luminous .btn.secondary,body.prism.luminous .see-partners,body.prism.luminous .tag{background:var(--glass)!important;color:#071653!important;border:1px solid #fff!important;box-shadow:var(--edge)!important}\nbody.prism.luminous #inicio .selo-utilidade-box{background:var(--glass)!important;border:1.5px solid #fff!important;box-shadow:var(--edge)!important;border-radius:23px!important}\nbody.prism.luminous #inicio .selo-utilidade-box strong{color:#071653!important;font-weight:850!important}\nbody.prism.luminous #inicio .selo-utilidade-box p{color:#142d60!important}\nbody.prism.luminous :is(.reviews-title,.review-card,.home-partners,.home-partner,.footer-royal-grid){background:var(--glass)!important;border:1.5px solid #f3ffff!important;box-shadow:var(--edge)!important}\nbody.prism.luminous :is(.reviews-title h2,.review-top strong,.partners-heading h2){color:#061452!important;font-weight:800!important}\nbody.prism.luminous :is(.review-card p,.review-date,.eyebrow,.google-pill){color:#10285f!important}\nbody.prism.luminous .stars{color:#f5a400!important;font-size:17px!important}\nbody.prism.luminous .google-pill{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important}\nbody.prism.luminous .google-source{color:#0033d8!important}\nbody.prism.luminous .review-card,body.prism.luminous .reviews-title{border-radius:23px!important}\nbody.prism.luminous .home-partners{position:relative;border-radius:24px!important;padding:9px 18px!important}\nbody.prism.luminous .partners-heading h2{font-size:clamp(17px,1.4vw,25px)!important}\nbody.prism.luminous .see-partners{border-radius:999px!important}\nbody.luminous .partner-loop-shell{position:relative;padding:0 24px}\nbody.luminous #inicio .home-partner-track{display:block!important;overflow-x:auto!important;scroll-snap-type:none!important;scroll-behavior:auto!important;padding:3px 2px 5px!important;scrollbar-width:none!important}\nbody.luminous .loop-belt{display:flex;width:max-content;gap:10px}\nbody.luminous .loop-set{display:flex;gap:10px;flex:none}\nbody.prism.luminous #inicio .home-partner{flex:0 0 clamp(105px,7.5vw,145px)!important;width:clamp(105px,7.5vw,145px)!important;border-radius:15px!important;scroll-snap-align:none!important}\nbody.luminous .loop-arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:4;display:grid;place-items:center;width:39px;height:39px;border-radius:50%;font-size:30px;line-height:1;cursor:pointer}\nbody.luminous .loop-prev{left:-35px}body.luminous .loop-next{right:-35px}\nbody.prism.luminous .footer-royal{background:transparent!important;box-shadow:none!important;border:0!important;padding:6px 0!important}\nbody.prism.luminous .footer-royal-grid{border-radius:25px!important;padding:2px 16px!important;min-height:40px!important;grid-template-columns:1fr 1fr 1fr!important}\nbody.prism.luminous .footer-policy,body.prism.luminous .footer-copy{color:#071653!important;font-weight:700!important}\nbody.prism.luminous .footer-logos .footer-logo-somos{display:none!important}\nbody.prism.luminous .footer-logos .footer-logo-coopex{width:140px!important;max-height:37px!important}\nbody.prism.luminous .floating-delivery{border-radius:999px!important;bottom:10px!important;right:3%!important}\nbody.prism.luminous #trabalhe :is(.work-info p,.work-info strong,.bau-details p,.form-note){color:#25446e!important}\n@media(min-width:1050px) and (min-height:650px){body.prism.luminous main>#inicio.active{grid-template-rows:minmax(0,1fr) auto auto!important;gap:12px!important}body.prism.luminous #inicio .hero-copy{justify-content:center!important}body.prism.luminous .reviews-title,body.prism.luminous .review-card{height:clamp(92px,13.7vh,132px)!important;padding:10px 18px!important}body.prism.luminous .home-partner{height:clamp(59px,8.7vh,86px)!important}body.prism.luminous .home-partner img{height:clamp(34px,5.9vh,57px)!important}}\n@media(max-width:1049px){body.prism.luminous .topo .container.nav{grid-template-columns:minmax(0,1fr) auto auto!important;gap:8px!important}body.prism.luminous .topo .links{display:none!important}body.prism.luminous.menu-open .topo .links{display:flex!important;flex-direction:column!important;background:var(--glass)!important}body.prism.luminous #inicio .hero-copy{width:64%!important}body.luminous .hero-prism-ribbon{left:54%}}\n@media(max-width:680px){body.prism.luminous #inicio .hero-copy{width:100%!important;padding:20px!important}body.prism.luminous #inicio .hero-bg{width:100%!important;clip-path:none!important}body.luminous .hero-prism-ribbon{display:none}body.prism.luminous #inicio .hero-shade{background:transparent!important}body.prism.luminous #inicio .hero-copy h1{font-size:32px!important}body.luminous .loop-prev{left:-15px}body.luminous .loop-next{right:-15px}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr!important}body.prism.luminous .footer-royal{padding-bottom:65px!important}}\n</style><script>document.addEventListener('DOMContentLoaded',()=>{const shell=document.querySelector('#inicio .partner-loop-shell');if(!shell)return;const viewport=shell.querySelector('.home-partner-track'),belt=shell.querySelector('.loop-belt'),original=belt.querySelector('.loop-set');if(!original||!original.children.length)return;let period=0,position=0,last=0,hold=0;const reduced=matchMedia('(prefers-reduced-motion: reduce)');function setup(){belt.querySelectorAll('.loop-clone').forEach(e=>e.remove());const w=original.getBoundingClientRect().width;if(w<=0)return;period=w+10;const count=Math.max(2,Math.ceil(viewport.clientWidth/period)+2);for(let i=0;i<count;i++){const clone=original.cloneNode(true);clone.classList.add('loop-clone');clone.setAttribute('aria-hidden','true');clone.querySelectorAll('a').forEach(a=>a.tabIndex=-1);belt.append(clone)}position=viewport.scrollLeft%period;viewport.scrollLeft=position}function step(now){const dt=Math.min(50,now-(last||now));last=now;if(period&&!document.hidden&&document.querySelector('#inicio.active')&&!reduced.matches&&now>hold){position=(position+dt*.045)%period;viewport.scrollLeft=position}requestAnimationFrame(step)}function manual(dir){if(!period)setup();position=(viewport.scrollLeft+dir*(original.children[0].getBoundingClientRect().width+10)+period)%period;viewport.scrollLeft=position;hold=performance.now()+1800}shell.querySelector('.loop-prev').addEventListener('click',()=>manual(-1));shell.querySelector('.loop-next').addEventListener('click',()=>manual(1));viewport.addEventListener('pointerdown',()=>{hold=performance.now()+2500});viewport.addEventListener('touchmove',()=>{hold=performance.now()+2500},{passive:true});viewport.addEventListener('scroll',()=>{if(performance.now()<hold&&period)position=viewport.scrollLeft%period},{passive:true});viewport.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();manual(e.key==='ArrowLeft'?-1:1)}});if(typeof ResizeObserver!=='undefined')new ResizeObserver(setup).observe(viewport);window.addEventListener('resize',setup,{passive:true});setup();requestAnimationFrame(step)});</script><style id=\"site-finish\">\nbody.prism.luminous .footer-royal-grid{grid-template-columns:1fr auto 1fr!important;gap:12px!important}\nbody.prism.luminous .footer-end{display:flex;align-items:center;justify-content:flex-end;gap:12px;min-width:0}\nbody.prism.luminous .footer-end .footer-copy{font-size:10px!important;text-align:right!important}\nbody.prism.luminous .footer-end .floating-delivery{position:static!important;inset:auto!important;transform:none!important;flex:none!important;margin:0!important;padding:7px 14px!important;min-height:39px!important}\nbody.prism.luminous .footer-end .floating-delivery strong{white-space:nowrap}\nbody.prism.luminous #inicio .home-partner,body.prism.luminous .all-partners-dialog .home-partner{width:clamp(78px,10vh,106px)!important;flex:0 0 clamp(78px,10vh,106px)!important;height:clamp(78px,10vh,106px)!important;aspect-ratio:1;border-radius:19px!important;padding:7px!important;background:linear-gradient(145deg,#ffffffd9,#c1ddff85 48%,#e9f8ffab)!important;box-shadow:0 4px 9px #2864b62b,inset 0 2px 2px #fff,inset 0 -2px 4px #98d8ff!important}\nbody.prism.luminous #inicio .home-partner img,body.prism.luminous .all-partners-dialog .home-partner img{width:100%!important;height:60%!important;object-fit:contain!important;background:transparent!important;border:0!important;border-radius:0!important}\nbody.prism.luminous .home-partner span{font-size:10px!important;line-height:1.13!important;overflow-wrap:anywhere}\nbody.prism.luminous .coopex-brand-official,body.prism.luminous .footer-logo-coopex{background:transparent!important;mix-blend-mode:normal!important}\nbody.prism.luminous :is(#sobre .two-col>div:first-child,#sobre .stat-card,#sobre .info-grid-site article,#servicos .card,#anuncie .bau-ad-card,#anuncie .anuncio-info-grid article,#anuncie .anuncio-cta,#trabalhe .work-form,#trabalhe .bau-box,#trabalhe .docs-box,#contato .contato-grid>div:first-child,#contato .contact-list a,#contato .contact-list>div,#contato .contato-card,#contato .mapa-card){background:var(--glass)!important;border:1.5px solid #efffff!important;box-shadow:var(--edge)!important;border-radius:25px!important}\nbody.prism.luminous main .secao :is(h2,h3){color:#071653!important}\nbody.prism.luminous main .secao :is(p,small,li,label,summary){color:#173763!important}\nbody.prism.luminous #trabalhe .work-info{background:transparent!important;border:0!important;box-shadow:none!important;backdrop-filter:none!important;display:grid!important;gap:12px!important;padding:0!important}\nbody.prism.luminous #trabalhe .work-intro{padding:18px 22px!important;border-radius:26px;background:linear-gradient(105deg,#eaf4ffed,#d3e7ffb8 60%,#8ec8ff9c);border:1px solid #fff;box-shadow:var(--edge)}\nbody.prism.luminous #trabalhe .work-intro h2{font-size:clamp(28px,3.2vw,53px)!important;line-height:1.03!important;letter-spacing:-.04em!important;margin:10px 0!important}\nbody.prism.luminous #trabalhe .work-intro p{font-size:clamp(12px,1vw,17px)!important;line-height:1.35!important;color:#071653!important}\nbody.prism.luminous #trabalhe .bau-box{display:grid!important;grid-template-columns:1fr minmax(85px,22%) 1.1fr!important;grid-template-rows:auto 1fr;column-gap:12px!important;align-items:center!important;padding:15px!important}\nbody.prism.luminous #trabalhe .bau-box h3{grid-column:1;grid-row:1;margin:0!important}\nbody.prism.luminous #trabalhe .bau-subtitle{grid-column:1;grid-row:2;color:#173763!important}\nbody.prism.luminous #trabalhe .bau-img,body.prism.luminous #trabalhe .bau-placeholder{grid-column:2;grid-row:1/3;width:100%!important;height:clamp(70px,12vh,125px)!important;object-fit:contain!important;background:transparent!important;border:0!important}\nbody.prism.luminous #trabalhe .bau-details{grid-column:3;grid-row:1/3}\nbody.prism.luminous #trabalhe .bau-details p{font-size:12px!important;color:#173763!important}\nbody.prism.luminous #trabalhe .docs-box{padding:15px!important}\nbody.prism.luminous #trabalhe .docs-list{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}\nbody.prism.luminous #trabalhe .docs-list li{background:linear-gradient(150deg,#fff9,#c8e2ff9c)!important;border:1px solid #fff!important;border-radius:13px!important;padding:9px!important;color:#071653!important}\nbody.prism.luminous #trabalhe .work-form{padding:clamp(18px,2vw,30px)!important;gap:clamp(8px,1.5vh,17px)!important;align-self:stretch!important}\nbody.prism.luminous #trabalhe .work-form h3{display:flex;gap:12px;align-items:center;font-size:clamp(23px,2vw,35px)!important}\nbody.prism.luminous #trabalhe .form-symbol{display:grid;place-items:center;width:43px;height:43px;border-radius:15px;background:var(--royal);color:#fff;box-shadow:var(--edge)}\nbody.prism.luminous #trabalhe .work-form :is(input:not([type=checkbox]),select){background:linear-gradient(150deg,#b2d6ff80,#f8fcffda 65%)!important;border:1px solid #fff!important;box-shadow:inset 0 2px 5px #326bc52c,0 3px 7px #326bc51c!important;border-radius:14px!important;color:#071653!important}\nbody.prism.luminous #trabalhe .work-form .btn{min-height:clamp(40px,6vh,58px)!important;font-size:18px!important;border-radius:999px!important}\nbody.prism.luminous #trabalhe .form-note{color:#173763!important}\n@media(min-width:1050px) and (min-height:650px){body.prism.luminous #trabalhe .trabalhe-grid{grid-template-columns:1.35fr 1fr!important;align-items:stretch!important;gap:18px!important}body.prism.luminous #trabalhe .secao{padding:10px 0!important}body.prism.luminous #sobre .two-col{align-items:stretch!important}body.prism.luminous #sobre .info-grid-site{min-height:clamp(140px,25vh,260px)}body.prism.luminous #contato .contato-grid{align-items:stretch!important}body.prism.luminous #contato .mapa-card iframe{height:clamp(180px,39vh,390px)!important}}\n@media(max-width:1049px){body.prism.luminous .footer-royal{padding:8px 0!important}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr auto!important}body.prism.luminous .footer-end{grid-column:1/-1;justify-content:center;flex-wrap:wrap}body.prism.luminous .footer-logos{grid-row:auto!important}}\n@media(max-width:680px){body.prism.luminous #trabalhe .work-intro{padding:17px!important}body.prism.luminous #trabalhe .docs-list{grid-template-columns:repeat(2,minmax(0,1fr))!important}body.prism.luminous #trabalhe .bau-box{grid-template-columns:1fr 85px!important}body.prism.luminous #trabalhe .bau-details{grid-column:1/-1;grid-row:3}body.prism.luminous .footer-royal-grid{grid-template-columns:1fr!important}body.prism.luminous .footer-end{flex-direction:column;gap:6px}body.prism.luminous .footer-end .footer-copy{text-align:center!important}body.prism.luminous .footer-end .floating-delivery{width:100%!important;justify-content:center!important}}\n</style><script>(()=>{const cache=new Map();function removeWhite(img){if(!img.complete||!img.naturalWidth)return;const src=img.currentSrc||img.src;if(!src||src.startsWith('data:image/png;base64,')||img.dataset.cleaning)return;if(cache.has(src)){img.src=cache.get(src);return}img.dataset.cleaning='1';try{const c=document.createElement('canvas'),ratio=Math.min(1,600/Math.max(img.naturalWidth,img.naturalHeight));c.width=Math.max(1,Math.round(img.naturalWidth*ratio));c.height=Math.max(1,Math.round(img.naturalHeight*ratio));const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,c.width,c.height);const d=x.getImageData(0,0,c.width,c.height),p=d.data,w=c.width,h=c.height,n=w*h,seen=new Uint8Array(n),q=new Int32Array(n);let start=0,end=0;function add(i){if(seen[i])return;seen[i]=1;const j=i*4;const min=Math.min(p[j],p[j+1],p[j+2]),max=Math.max(p[j],p[j+1],p[j+2]);if(p[j+3]<12||(min>=225&&max-min<=22))q[end++]=i}for(let i=0;i<w;i++){add(i);add((h-1)*w+i)}for(let i=0;i<h;i++){add(i*w);add(i*w+w-1)}while(start<end){let i=q[start++],j=i*4;p[j+3]=0;if(i%w)add(i-1);if(i%w<w-1)add(i+1);if(i>=w)add(i-w);if(i<n-w)add(i+w)}if(end>n*.015&&end<n*.96){x.putImageData(d,0,0);const result=c.toDataURL('image/png');cache.set(src,result);img.src=result}}catch(e){}finally{delete img.dataset.cleaning}}function bind(img){if(img.dataset.boundLogo)return;img.dataset.boundLogo='1';if(img.complete)removeWhite(img);img.addEventListener('load',()=>removeWhite(img))}function scan(root){if(root.matches?.('.partner-transparent,.coopex-brand-official,.footer-logo-coopex'))bind(root);root.querySelectorAll?.('.partner-transparent,.coopex-brand-official,.footer-logo-coopex').forEach(bind)}document.addEventListener('DOMContentLoaded',()=>{scan(document);const loop=document.querySelector('.loop-belt');if(loop)new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(scan))).observe(loop,{childList:true,subtree:true})})})();</script><style>@media(min-width:681px){body.prism.luminous #inicio .hero-copy .actions,body.prism.luminous #inicio .hero-copy .selo-utilidade-box{width:min(100%,var(--hero-safe-width,100%))!important;max-width:100%!important;box-sizing:border-box!important;align-self:flex-start!important}body.prism.luminous #inicio .actions .btn{min-width:0!important;white-space:normal!important;text-align:center!important;padding-inline:8px!important}body.prism.luminous #inicio .selo-utilidade-box>div{min-width:0;overflow-wrap:break-word}}</style><script>(()=>{function fit(){const hero=document.querySelector('#inicio .hero-banner'),r=hero?.querySelector('.hero-prism-ribbon');if(!hero||!r||!hero.offsetWidth)return;const h=hero.getBoundingClientRect(),b=r.getBoundingClientRect();for(const el of hero.querySelectorAll('.hero-copy .actions,.hero-copy .selo-utilidade-box')){if(innerWidth<=680){el.style.removeProperty('--hero-safe-width');continue}const e=el.getBoundingClientRect();const edge=b.left+Math.max(0,b.bottom-e.bottom)*Math.tan(19*Math.PI/180);const width=Math.max(0,Math.floor(edge-e.left-14));el.style.setProperty('--hero-safe-width',width+'px')}}function init(){const hero=document.querySelector('#inicio .hero-banner');if(!hero)return;fit();new ResizeObserver(fit).observe(hero);const copy=hero.querySelector('.hero-copy');if(copy)new ResizeObserver(fit).observe(copy);window.addEventListener('resize',fit);document.fonts?.ready.then(fit);new MutationObserver(fit).observe(document.querySelector('#inicio'),{attributes:true,attributeFilter:['class']})}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();</script></body>\n</html>\n"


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



# Single responsive vector mascot with articulated limbs.
_mascot_svg = r'''<svg class="coop-vector-mascot" xmlns="http://www.w3.org/2000/svg" viewBox="-45 0 265 230" role="img" aria-label="Mascote Somos Coop">
<defs>
<radialGradient id="cmBody" cx="34%" cy="20%" r="82%"><stop stop-color="#24b7a5"/><stop offset=".48" stop-color="#007f79"/><stop offset="1" stop-color="#034348"/></radialGradient>
<linearGradient id="cmLimb"><stop stop-color="#004b4d"/><stop offset=".5" stop-color="#06968b"/><stop offset="1" stop-color="#00645e"/></linearGradient>
<radialGradient id="cmGlove" cx="32%" cy="25%" r="80%"><stop stop-color="white"/><stop offset=".65" stop-color="#e8eef1"/><stop offset="1" stop-color="#a3b2bb"/></radialGradient>
<radialGradient id="cmIris"><stop stop-color="#fbc36b"/><stop offset=".65" stop-color="#b56b28"/><stop offset="1" stop-color="#683c20"/></radialGradient>
</defs>
<g class="cm-leg cm-leg-a"><path d="M94 163 Q77 173 83 195 L83 212" fill="none" stroke="url(#cmLimb)" stroke-width="20" stroke-linecap="round"/><path d="M75 202 Q85 208 94 202 L98 218 Q92 225 68 224 Q59 221 64 213Z" fill="url(#cmGlove)"/><path d="M74 205 L91 206 L94 215 L70 215Z" fill="#244f91"/></g>
<g class="cm-leg cm-leg-b"><path d="M137 163 Q153 173 146 195 L146 212" fill="none" stroke="url(#cmLimb)" stroke-width="20" stroke-linecap="round"/><path d="M137 202 Q146 208 155 202 L166 216 Q170 225 140 224 L132 218Z" fill="url(#cmGlove)"/><path d="M139 205 L154 205 L161 215 L136 215Z" fill="#244f91"/></g>
<path d="M169 100 Q190 119 178 147" fill="none" stroke="url(#cmLimb)" stroke-width="15" stroke-linecap="round"/>

<path d="M53 73 Q69 55 115 55 Q163 55 180 78 Q199 111 179 145 Q161 173 114 173 Q68 173 48 145 Q31 111 53 73Z" fill="url(#cmBody)" stroke="#08766f" stroke-width="1.1"/>
<path d="M60 80 Q83 62 118 64" fill="none" stroke="#70d9c5" stroke-opacity=".42" stroke-width="3" stroke-linecap="round"/>
<g transform="translate(94 40)"><ellipse rx="20" ry="24" fill="#086e60"/><ellipse rx="16" ry="20" fill="url(#cmGlove)"/><circle r="11" fill="url(#cmIris)"/><circle r="6.5" fill="#151a17"/><circle cx="-3" cy="-5" r="3" fill="white"/><g class="cm-wink"><ellipse rx="17" ry="20" fill="url(#cmBody)"/><path d="M-12 1 Q0 10 12 1" fill="none" stroke="#173831" stroke-width="3" stroke-linecap="round"/></g></g>
<g transform="translate(137 40)"><ellipse rx="20" ry="24" fill="#086e60"/><ellipse rx="16" ry="20" fill="url(#cmGlove)"/><circle r="11" fill="url(#cmIris)"/><circle r="6.5" fill="#151a17"/><circle cx="-3" cy="-5" r="3" fill="white"/></g>
<path d="M79 10 Q94 1 106 10 M125 10 Q139 1 152 10" fill="none" stroke="#3b3534" stroke-width="7" stroke-linecap="round"/>
<path d="M90 73 Q115 82 143 72 Q137 96 116 96 Q97 95 90 73Z" fill="#103436"/><path d="M94 75 Q118 82 139 74 L135 81 Q115 86 98 81Z" fill="white"/><ellipse cx="118" cy="91" rx="13" ry="4" fill="#ef725b"/>
<image x="65" y="99" width="103" height="59" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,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"/>
<path d="M173 139 Q181 134 187 142 Q192 151 183 158 L174 164 Q165 163 163 155 Q161 145 173 139Z" fill="url(#cmGlove)"/>
<g class="cm-arm"><path d="M58 101 L58 158" fill="none" stroke="#087d75" stroke-width="15" stroke-linecap="round"/><g transform="translate(58 163)"><path d="M-10 -8 Q-5 -13 5 -9 Q12 -6 12 3 Q12 10 5 12 L-6 10 Q-13 7 -12 0Z" fill="url(#cmGlove)"/><path d="M0 5 L0 23" stroke="url(#cmGlove)" stroke-width="7" stroke-linecap="round"/><path d="M-7 1 Q-2 4 -1 1 M5 1 Q10 4 10 0" fill="none" stroke="#b0bec5" stroke-width="1.2" stroke-linecap="round"/></g></g>
</svg>'''
TEMPLATES['index.html'] = _site_re.sub(r'(<a\b[^>]*class="somos-wrap"[^>]*>\s*)<img\b[^>]*>(\s*</a>)', lambda m:m.group(1)+_mascot_svg+m.group(2), TEMPLATES['index.html'], count=1)
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="coopex-vector-rig">
html body.coopex-liquid.prism.luminous .topo{overflow:visible!important;z-index:45!important}
html body.coopex-liquid.prism.luminous .topo .container.nav{position:relative!important;overflow:visible!important}
html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{--cm-size:112px;position:absolute!important;left:var(--cm-x,180px)!important;top:auto!important;bottom:calc(var(--cm-size)*-.27)!important;width:var(--cm-size)!important;height:calc(var(--cm-size)*.92)!important;min-width:0!important;min-height:0!important;max-width:none!important;max-height:none!important;flex:none!important;transform:none!important;overflow:visible!important;background:none!important;z-index:40!important}
.coop-vector-mascot{display:block!important;width:100%!important;height:100%!important;min-width:0!important;min-height:0!important;max-width:none!important;max-height:none!important;flex:none!important;overflow:visible!important}
.cm-leg{transform-box:view-box;animation:cmSwing 1.5s ease-in-out infinite alternate}
.cm-leg-a{transform-origin:94px 163px}
.cm-leg-b{transform-origin:137px 163px;animation-delay:-1.5s}
.cm-arm{transform-box:view-box;transform-origin:58px 101px;animation:cmPoint 3.6s ease-in-out infinite}
.cm-wink{opacity:0;animation:cmWink 3.6s infinite}
.topo .coopex-brand-official.cm-pulse{animation:cmLogo 3.6s infinite!important}
@keyframes cmSwing{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}
@keyframes cmPoint{0%,15%,85%,100%{transform:rotate(0)}35%,64%{transform:rotate(90deg)}}
@keyframes cmWink{0%,33%,48%,100%{opacity:0}37%,43%{opacity:1}}
@keyframes cmLogo{0%,33%,65%,100%{filter:brightness(1)}39%,55%{filter:brightness(1.25) drop-shadow(0 0 4px #70b9ff)}47%{filter:brightness(1)}}
@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav a.somos-wrap{--cm-size:84px}}
@media(prefers-reduced-motion:reduce){.cm-leg,.cm-arm,.cm-wink,.topo .coopex-brand-official.cm-pulse{animation:none!important}}
</style><script>
(()=>{const nav=document.querySelector('.topo .container.nav'),logo=nav?.querySelector('.coopex-brand-official'),mascot=nav?.querySelector('.coop-vector-mascot');if(!logo||!mascot)return;
const wrap=mascot.closest('a.somos-wrap'),brand=logo.closest('a.brand');if(!brand||!wrap)return;
const anchor=document.createElement('span');anchor.className='cm-brand-anchor';brand.parentNode.insertBefore(anchor,brand);anchor.append(brand,wrap);
const decoration=document.createElement('span');decoration.className='cm-month-decoration';decoration.setAttribute('aria-hidden','true');brand.append(decoration);
const month=Number(new Intl.DateTimeFormat('en-US',{month:'numeric',timeZone:'America/Fortaleza'}).format(new Date()));
const themes=['✨','🎭','🌷','🐰','💐','🎏','🌻','👔','🇧🇷','🎀','💙',''];
if(month===12){decoration.innerHTML='<svg viewBox="0 0 80 60" aria-hidden="true"><path d="M8 45 Q12 12 36 8 Q59 3 70 29 L57 35 Q46 21 43 45Z" fill="#d51e30" stroke="#a40c20" stroke-width="2"/><rect x="5" y="39" width="45" height="13" rx="7" fill="#fff" stroke="#dce6ee"/><circle cx="70" cy="30" r="9" fill="#fff" stroke="#dce6ee"/></svg>'}else if(month===6){decoration.innerHTML='<svg viewBox="0 0 80 60"><path d="M3 15 Q40 32 77 15" fill="none" stroke="#705744" stroke-width="2"/><path d="M9 19L23 24 14 39Z" fill="#f6ae24"/><path d="M29 26L43 28 36 45Z" fill="#e74c51"/><path d="M50 26L64 22 59 41Z" fill="#2589d9"/></svg>'}else decoration.textContent=themes[month-1];
logo.classList.add('cm-pulse');
})();
</script></body>''',1)

# Anchor both decorations to the brand's own layout box, independent of zoom.
TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="cm-anchored-month">
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor{position:relative!important;display:flex!important;align-items:center!important;overflow:visible!important;min-width:0!important;justify-self:start!important;width:max-content!important;max-width:100%!important;padding-right:0!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.brand{position:relative!important;overflow:visible!important;flex:none!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.somos-wrap{position:absolute!important;left:auto!important;right:-80px!important;bottom:-23px!important;width:98px!important;height:90px!important;min-width:98px!important;min-height:90px!important;max-width:none!important;max-height:none!important;overflow:visible!important;z-index:50!important}
.cm-month-decoration{position:absolute;left:2%;top:-5px;width:19%;height:40%;font-size:25px;line-height:1;pointer-events:none;z-index:60;display:flex;align-items:center;justify-content:center}.cm-month-decoration svg{width:100%!important;height:100%!important;overflow:visible!important}
.cm-arm{overflow:visible!important;animation:cmPoint 3.6s ease-in-out infinite!important}
@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor{padding-right:0!important}html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.somos-wrap{width:76px!important;height:70px!important;min-width:76px!important;min-height:70px!important;bottom:-18px!important}.cm-month-decoration{font-size:18px;top:-6px}}
@media(prefers-reduced-motion:reduce){.cm-arm{animation:none!important;transform:rotate(90deg)}}
</style></body>''',1)

TEMPLATES['index.html'] = TEMPLATES['index.html'].replace('</body>', r'''<style id="cm-brand-final-fix">
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor{display:block!important;width:max-content!important;max-width:none!important;flex:none!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.brand{width:auto!important;max-width:none!important;display:flex!important;align-items:center!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor .coopex-brand-official{width:clamp(120px,12vw,180px)!important;height:auto!important;max-width:none!important;object-fit:contain!important}
html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.somos-wrap{right:-86px!important;width:106px!important;height:92px!important;min-width:106px!important;min-height:92px!important}
.cm-arm path:first-child{stroke:#087d75!important;stroke-width:15!important}
@media(max-width:680px){html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor .coopex-brand-official{width:120px!important}html body.coopex-liquid.prism.luminous .topo .container.nav .cm-brand-anchor a.somos-wrap{right:-64px!important;width:80px!important;height:69px!important;min-width:80px!important;min-height:69px!important}}
</style></body>''',1)
