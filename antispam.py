"""Anti-spam invisível dos formulários públicos do site COOPEX.

Sem captcha e sem fricção para cliente real: honeypot (já existia),
tempo mínimo de preenchimento, validação de telefone brasileiro,
bloqueio de padrões de spam de SEO/indexação e de domínios que imitam
o domínio da COOPEX. Funções puras, testáveis sem Flask/DB.
"""

import re
import unicodedata

# DDDs válidos no Brasil.
_DDDS = {
    11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 28,
    31, 32, 33, 34, 35, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49,
    51, 53, 54, 55, 61, 62, 63, 64, 65, 66, 67, 68, 69,
    71, 73, 74, 75, 77, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89,
    91, 92, 93, 94, 95, 96, 97, 98, 99,
}

# Domínios conhecidos de spam de indexação/SEO e encurtadores abusados.
_DOMINIOS_SPAM = (
    "siteindex.pro", "site-index", "indexnow", "submit-url",
    "seo-", "-seo.", "backlink", "guest-post", "linkbuilding",
    "bit.ly", "tinyurl.com", "cutt.ly", "rb.gy", "is.gd", "t.co/",
)

# Padrões de venda de SEO/indexação/marketing (PT e EN). Cliente real de
# entrega não escreve isso num elogio/reclamação.
_PADROES_SPAM = (
    r"siteindex", r"search\s+index", r"indexa[cç][aã]o\s+(no|do|em)\s+google",
    r"list\s+\S+\s+in\s+google", r"show\s+up\s+in\s+(online\s+)?search",
    r"google'?s\s+search\s+results", r"rank(ing)?\s+(on|in)\s+google",
    r"first\s+page\s+of\s+google", r"primeira\s+p[aá]gina\s+do\s+google",
    r"\bseo\b", r"backlinks?", r"guest\s+post", r"link\s*building",
    r"domain\s+authority", r"increase\s+(your\s+)?(traffic|sales|leads)",
    r"aumente\s+(suas\s+)?(vendas|visitas)", r"digital\s+marketing\s+services",
    r"web\s*design\s+services", r"redesign\s+your\s+(website|site)",
    r"crypto(currency)?\s+(investment|trading)", r"investimento\s+em\s+cripto",
    r"make\s+money\s+(online|fast)", r"ganhe\s+dinheiro\s+(online|r[aá]pido)",
    r"viagra|cialis|casino|betting\s+site|apostas?\s+online",
    r"unsubscribe\s+here", r"click\s+here\s+to\s+(buy|earn|win)",
)
_PADROES_RE = [re.compile(p, re.IGNORECASE) for p in _PADROES_SPAM]
_LINK_RE = re.compile(r"(https?://|www\.)[^\s]+|\b[a-z0-9-]+\.(com|net|org|pro|io|xyz|top|click|online|site|info|biz|me|co)\b", re.IGNORECASE)

TEMPO_MINIMO_MS = 3000


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFKD", texto or "")
                   if not unicodedata.combining(c)).lower()


def telefone_br_valido(telefone):
    """Telefone opcional: vazio passa. Preenchido precisa ser BR válido
    (ou internacional com +). O spam veio com 2636522298: DDD 26 não
    existe e fixo não começa com 6."""
    bruto = (telefone or "").strip()
    if not bruto:
        return True
    digitos = re.sub(r"\D", "", bruto)
    if bruto.startswith("+") and not digitos.startswith("55"):
        return 8 <= len(digitos) <= 15
    if digitos.startswith("55") and len(digitos) in (12, 13):
        digitos = digitos[2:]
    if len(digitos) not in (10, 11):
        return False
    if int(digitos[:2]) not in _DDDS:
        return False
    if len(set(digitos)) == 1:
        return False
    if len(digitos) == 11:
        return digitos[2] == "9"
    return digitos[2] in "2345"


def email_suspeito(email):
    """Domínio imitando a COOPEX (ex.: domains@search-coopexentregas.com.br)
    ou domínio conhecido de spam."""
    dominio = (email or "").strip().lower().rsplit("@", 1)[-1]
    if "coopex" in dominio and dominio != "coopexentregas.com.br":
        return True
    return any(d in dominio for d in _DOMINIOS_SPAM)


def mensagem_spam(nome, mensagem):
    texto = _sem_acento((nome or "") + "\n" + (mensagem or ""))
    if any(p.search(texto) for p in _PADROES_RE):
        return True
    if any(d in texto for d in _DOMINIOS_SPAM):
        return True
    # Cliente real raramente cola link; dois ou mais é spam clássico.
    # Um link só (ex.: rastreio) continua passando.
    return len(_LINK_RE.findall(mensagem or "")) >= 2


def tempo_suspeito(inicio_ms, agora_ms):
    """Campo invisível preenchido pelo JS ao abrir a página. Ausente
    (sem JS) não bloqueia sozinho; rápido demais é robô."""
    try:
        inicio = int(str(inicio_ms).strip())
    except (TypeError, ValueError):
        return False
    if inicio <= 0:
        return False
    decorrido = agora_ms - inicio
    return decorrido < TEMPO_MINIMO_MS


def contato_spam(nome, email, telefone, mensagem, honeypot, inicio_ms, agora_ms):
    """True = descartar em silêncio (sem enviar e-mail)."""
    if honeypot:
        return True
    if tempo_suspeito(inicio_ms, agora_ms):
        return True
    if email_suspeito(email):
        return True
    return mensagem_spam(nome, mensagem)


def interesse_spam(nome, email, honeypot, inicio_ms, agora_ms):
    """Mesma trava para o 'Quero ser avisado' (sem mensagem/telefone)."""
    if honeypot or tempo_suspeito(inicio_ms, agora_ms):
        return True
    if email_suspeito(email):
        return True
    return mensagem_spam(nome, "")
