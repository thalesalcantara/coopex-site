import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from antispam import contato_spam, interesse_spam, telefone_br_valido

AGORA = 1_800_000_000_000
HUMANO = AGORA - 30_000  # abriu a página há 30s


class TestSpamReal(unittest.TestCase):
    def test_email_que_chegou_e_bloqueado(self):
        self.assertTrue(contato_spam(
            "Stacia", "domains@search-coopexentregas.com.br", "2636522298",
            "Hello\n\nList coopexentregas.com.br in Google's Search Index to "
            "show up in online search results!\n\nInclude "
            "coopexentregas.com.br today: siteindex.pro",
            "", HUMANO, AGORA))

    def test_telefone_do_spam_invalido(self):
        self.assertFalse(telefone_br_valido("2636522298"))

    def test_honeypot_e_rapido_demais(self):
        self.assertTrue(contato_spam("Maria Silva", "maria@gmail.com",
                                     "84999998888", "Obrigada pela entrega!",
                                     "http://spam", HUMANO, AGORA))
        self.assertTrue(contato_spam("Maria Silva", "maria@gmail.com",
                                     "84999998888", "Obrigada pela entrega!",
                                     "", AGORA - 500, AGORA))

    def test_dois_links_e_seo_pt(self):
        self.assertTrue(contato_spam(
            "Joao", "joao@empresa.com", "", "Veja www.a.com e www.b.com",
            "", HUMANO, AGORA))
        self.assertTrue(contato_spam(
            "Joao", "joao@empresa.com", "",
            "Coloco seu site na primeira página do Google, serviço de SEO",
            "", HUMANO, AGORA))


class TestClienteRealPassa(unittest.TestCase):
    def test_elogio(self):
        self.assertFalse(contato_spam(
            "Maria Silva", "maria.silva@gmail.com", "(84) 99999-8888",
            "Elogio ao cooperado que entregou meu documento com muito "
            "cuidado e chegou antes do prazo. Obrigada!",
            "", HUMANO, AGORA))

    def test_reclamacao_com_um_link_de_rastreio(self):
        self.assertFalse(contato_spam(
            "Carlos Souza", "carlos@loja.com.br", "84 3234-9025",
            "Minha entrega atrasou, o rastreio é "
            "https://www.coopexentregas.com.br/rastreio/123 podem verificar?",
            "", HUMANO, AGORA))

    def test_sem_telefone_e_sem_js(self):
        self.assertFalse(contato_spam(
            "Ana", "ana@hotmail.com", "", "Vocês entregam em Parnamirim?",
            "", "", AGORA))
        self.assertTrue(telefone_br_valido(""))
        self.assertTrue(telefone_br_valido("+55 84 98111-0706"))
        self.assertTrue(telefone_br_valido("(84) 3234-9025"))

    def test_quero_ser_avisado(self):
        self.assertFalse(interesse_spam("Maria Silva", "maria@gmail.com",
                                        "", HUMANO, AGORA))
        self.assertTrue(interesse_spam(
            "Stacia", "domains@search-coopexentregas.com.br", "",
            HUMANO, AGORA))


if __name__ == "__main__":
    unittest.main()
