from datetime import date

from django.contrib.auth.models import User
from django.core import mail
from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse

from financeira.models import VinculoResponsavel
from usuarios.models import Perfil


class CadastroLoginTests(TestCase):
    dados = {
        'nome': 'Maria Silva',
        'email': 'Maria@Exemplo.com',
        'nascimento': '2000-01-15',
        'senha': 'Senha-Forte-123',
        'confirmar_senha': 'Senha-Forte-123',
    }

    def setUp(self):
        cache.clear()  # zera o contador de tentativas entre os testes

    def test_telas_abrem(self):
        for nome in ('login', 'cadastro', 'password_reset'):
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200)

    def test_cadastro_cria_usuario_com_senha_criptografada(self):
        r = self.client.post(reverse('cadastro'), self.dados)
        self.assertRedirects(r, reverse('login'))
        u = User.objects.get(username='maria@exemplo.com')
        self.assertEqual(u.first_name, 'Maria Silva')
        self.assertNotEqual(u.password, self.dados['senha'])
        self.assertTrue(u.check_password(self.dados['senha']))

    def test_cadastro_salva_perfil_com_nascimento(self):
        self.client.post(reverse('cadastro'), self.dados)
        perfil = Perfil.objects.get(usuario__username='maria@exemplo.com')
        self.assertEqual(perfil.nascimento, date(2000, 1, 15))

    def test_nascimento_obrigatorio(self):
        dados = {k: v for k, v in self.dados.items() if k != 'nascimento'}
        r = self.client.post(reverse('cadastro'), dados)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(User.objects.count(), 0)

    def test_menor_sem_responsavel_e_recusado(self):
        hoje = date.today()
        menor = {**self.dados, 'nascimento': f'{hoje.year - 15}-01-01'}
        r = self.client.post(reverse('cadastro'), menor)
        self.assertContains(r, 'informe o e-mail do responsável legal')
        self.assertEqual(User.objects.count(), 0)

    def test_menor_com_responsavel_cria_vinculo_pendente(self):
        hoje = date.today()
        menor = {**self.dados, 'nascimento': f'{hoje.year - 15}-01-01',
                 'email_responsavel': 'Pai@Exemplo.com'}
        r = self.client.post(reverse('cadastro'), menor)
        self.assertRedirects(r, reverse('login'))
        v = VinculoResponsavel.objects.get(jovem__username='maria@exemplo.com')
        self.assertEqual(v.email_responsavel, 'pai@exemplo.com')
        self.assertFalse(v.confirmado)

    def test_senhas_diferentes(self):
        r = self.client.post(reverse('cadastro'), {**self.dados, 'confirmar_senha': 'outra'})
        self.assertContains(r, 'As senhas não coincidem.')
        self.assertEqual(User.objects.count(), 0)

    def test_email_duplicado(self):
        self.client.post(reverse('cadastro'), self.dados)
        r = self.client.post(reverse('cadastro'), self.dados)
        self.assertContains(r, 'Já existe uma conta com este e-mail.')

    def test_senha_fraca(self):
        r = self.client.post(reverse('cadastro'), {**self.dados, 'senha': '123', 'confirmar_senha': '123'})
        self.assertEqual(User.objects.count(), 0)
        self.assertEqual(r.status_code, 200)

    def test_login_e_logout(self):
        self.client.post(reverse('cadastro'), self.dados)
        r = self.client.post(reverse('login'), {'username': 'MARIA@exemplo.com', 'password': self.dados['senha']})
        self.assertRedirects(r, reverse('dashboard'))
        self.client.post(reverse('logout'))
        self.assertRedirects(self.client.get(reverse('dashboard')),
                             reverse('login') + '?next=/')

    def test_login_invalido(self):
        r = self.client.post(reverse('login'), {'username': 'x@x.com', 'password': 'errada'})
        self.assertContains(r, 'E-mail ou senha inválidos.')

    def test_next_externo_e_ignorado(self):
        User.objects.create_user('a@a.com', password='Senha-Forte-123')
        r = self.client.post(reverse('login'), {
            'username': 'a@a.com', 'password': 'Senha-Forte-123', 'next': 'https://evil.com/'})
        self.assertRedirects(r, reverse('dashboard'))

    def test_bloqueio_apos_5_tentativas(self):
        User.objects.create_user('a@a.com', password='Senha-Forte-123')
        for _ in range(5):
            self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'errada'})
        # mesmo com a senha certa, o login fica bloqueado
        r = self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'Senha-Forte-123'})
        self.assertContains(r, 'Muitas tentativas')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_bloqueio_nao_vale_em_nova_sessao_de_outra_conta(self):
        User.objects.create_user('a@a.com', password='Senha-Forte-123')
        User.objects.create_user('b@b.com', password='Senha-Forte-123')
        for _ in range(5):
            self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'errada'})
        r = self.client.post(reverse('login'), {'username': 'b@b.com', 'password': 'Senha-Forte-123'})
        self.assertRedirects(r, reverse('dashboard'))

    def test_login_correto_zera_tentativas(self):
        User.objects.create_user('a@a.com', password='Senha-Forte-123')
        for _ in range(4):
            self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'errada'})
        self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'Senha-Forte-123'})
        self.client.post(reverse('logout'))
        for _ in range(4):
            self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'errada'})
        r = self.client.post(reverse('login'), {'username': 'a@a.com', 'password': 'Senha-Forte-123'})
        self.assertRedirects(r, reverse('dashboard'))

    def test_redefinicao_de_senha_envia_email(self):
        User.objects.create_user('a@a.com', 'a@a.com', 'Senha-Forte-123')
        r = self.client.post(reverse('password_reset'), {'email': 'a@a.com'})
        self.assertRedirects(r, reverse('password_reset_done'))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('/usuarios/senha/confirmar/', mail.outbox[0].body)


class ConfiguracoesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('a@a.com', 'a@a.com', 'Senha-Forte-123', first_name='Ana')
        self.client.login(username='a@a.com', password='Senha-Forte-123')

    def test_exige_login(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse('configuracoes')).status_code, 302)

    def test_alterar_nome(self):
        self.client.post(reverse('configuracoes'), {'acao': 'nome', 'nome': 'Ana Maria'})
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Ana Maria')

    def test_alterar_senha_mantem_logado(self):
        r = self.client.post(reverse('configuracoes'), {
            'acao': 'senha', 'old_password': 'Senha-Forte-123',
            'new_password1': 'Outra-Senha-456', 'new_password2': 'Outra-Senha-456'})
        self.assertRedirects(r, reverse('configuracoes'))
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('Outra-Senha-456'))
        self.assertEqual(self.client.get(reverse('configuracoes')).status_code, 200)

    def test_senha_atual_errada(self):
        self.client.post(reverse('configuracoes'), {
            'acao': 'senha', 'old_password': 'errada',
            'new_password1': 'Outra-Senha-456', 'new_password2': 'Outra-Senha-456'})
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('Senha-Forte-123'))

    def test_telas_publicas_nao_mostram_menu_lateral(self):
        self.client.logout()
        self.assertNotContains(self.client.get(reverse('login')), 'class="sidebar"')
