from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import (CategoriaFinanceira, LimiteCategoria, MetaFinanceira,
                     Transacao, VinculoResponsavel)
from .views import categorias_usuario


class BaseFinanceiraTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('ana@ex.com', 'ana@ex.com', 'Senha-Forte-123', first_name='Ana')
        self.outro = User.objects.create_user('bia@ex.com', 'bia@ex.com', 'Senha-Forte-123')
        self.client.login(username='ana@ex.com', password='Senha-Forte-123')
        categorias_usuario(self.user)  # cria as categorias padrao
        self.cat_d = CategoriaFinanceira.objects.get(nome='Alimentação')
        self.cat_r = CategoriaFinanceira.objects.get(nome='Mesada')

    def nova(self, tipo='D', valor='10.00', cat=None, user=None, **extra):
        return Transacao.objects.create(
            usuario=user or self.user, tipo=tipo, valor=Decimal(valor), descricao='teste',
            categoria=cat or (self.cat_d if tipo == 'D' else self.cat_r), **extra)


class AcessoTests(BaseFinanceiraTest):
    def test_telas_exigem_login(self):
        self.client.logout()
        for nome in ('dashboard', 'transacoes', 'nova_transacao', 'metas', 'limites',
                     'simulador', 'educativo', 'parental', 'privacidade'):
            r = self.client.get(reverse(nome))
            self.assertEqual(r.status_code, 302, nome)
            self.assertIn(reverse('login'), r['Location'])

    def test_telas_abrem_logado(self):
        for nome in ('dashboard', 'transacoes', 'nova_transacao', 'metas', 'limites',
                     'simulador', 'educativo', 'parental', 'privacidade'):
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200, nome)

    def test_categorias_padrao_criadas(self):
        self.assertEqual(CategoriaFinanceira.objects.filter(usuario=None, tipo='R').count(), 4)
        self.assertEqual(CategoriaFinanceira.objects.filter(usuario=None, tipo='D').count(), 8)


class TransacaoTests(BaseFinanceiraTest):
    def test_registrar_receita_e_despesa(self):
        for tipo, cat in (('R', self.cat_r), ('D', self.cat_d)):
            r = self.client.post(reverse('nova_transacao'), {
                'tipo': tipo, 'descricao': 'x', 'valor': '25.50', 'categoria': cat.pk,
                'data': timezone.localdate().isoformat()})
            self.assertRedirects(r, reverse('transacoes'))
        self.assertEqual(Transacao.objects.filter(usuario=self.user).count(), 2)

    def test_valor_deve_ser_positivo(self):
        r = self.client.post(reverse('nova_transacao'), {
            'tipo': 'D', 'descricao': 'x', 'valor': '0', 'categoria': self.cat_d.pk,
            'data': timezone.localdate().isoformat()})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Transacao.objects.count(), 0)

    def test_categoria_incompativel_com_tipo(self):
        r = self.client.post(reverse('nova_transacao'), {
            'tipo': 'R', 'descricao': 'x', 'valor': '10', 'categoria': self.cat_d.pk,
            'data': timezone.localdate().isoformat()})
        self.assertContains(r, 'não corresponde ao tipo')
        self.assertEqual(Transacao.objects.count(), 0)

    def test_editar_e_excluir(self):
        t = self.nova()
        r = self.client.post(reverse('editar_transacao', args=[t.pk]), {
            'tipo': 'D', 'descricao': 'novo', 'valor': '99.00', 'categoria': self.cat_d.pk,
            'data': timezone.localdate().isoformat()})
        self.assertRedirects(r, reverse('transacoes'))
        t.refresh_from_db()
        self.assertEqual(t.descricao, 'novo')
        self.client.post(reverse('excluir_transacao', args=[t.pk]))
        self.assertFalse(Transacao.objects.filter(pk=t.pk).exists())

    def test_excluir_exige_post(self):
        t = self.nova()
        self.assertEqual(self.client.get(reverse('excluir_transacao', args=[t.pk])).status_code, 405)

    def test_nao_acessa_transacao_de_outro_usuario(self):
        t = self.nova(user=self.outro)
        self.assertEqual(self.client.get(reverse('editar_transacao', args=[t.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('excluir_transacao', args=[t.pk])).status_code, 404)
        self.assertTrue(Transacao.objects.filter(pk=t.pk).exists())

    def test_lista_nao_mostra_dados_de_outro_usuario(self):
        Transacao.objects.create(usuario=self.outro, tipo='D', valor=1, descricao='SEGREDO-DA-BIA',
                                 categoria=self.cat_d)
        self.assertNotContains(self.client.get(reverse('transacoes')), 'SEGREDO-DA-BIA')

    def test_filtro_por_tipo(self):
        Transacao.objects.create(usuario=self.user, tipo='R', valor=1, descricao='so-receita',
                                 categoria=self.cat_r)
        Transacao.objects.create(usuario=self.user, tipo='D', valor=1, descricao='so-despesa',
                                 categoria=self.cat_d)
        r = self.client.get(reverse('transacoes') + '?tipo=R')
        self.assertContains(r, 'so-receita')
        self.assertNotContains(r, 'so-despesa')


class DashboardLimitesTests(BaseFinanceiraTest):
    def test_saldo_e_totais(self):
        self.nova('R', '100.00')
        self.nova('D', '30.00')
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.context['receitas'], Decimal('100.00'))
        self.assertEqual(r.context['despesas'], Decimal('30.00'))
        self.assertEqual(r.context['saldo'], Decimal('70.00'))

    def test_alerta_aos_80_e_aos_100(self):
        LimiteCategoria.objects.create(usuario=self.user, categoria=self.cat_d, valor=Decimal('100'))
        self.nova('D', '50.00', data=timezone.localdate())
        self.assertEqual(self.client.get(reverse('dashboard')).context['alertas'], [])
        t = self.nova('D', '30.00', data=timezone.localdate())  # 80%
        alertas = self.client.get(reverse('dashboard')).context['alertas']
        self.assertEqual(alertas[0]['nivel'], 'warning')
        t.valor = Decimal('60.00'); t.save()  # 110%
        alertas = self.client.get(reverse('dashboard')).context['alertas']
        self.assertEqual(alertas[0]['nivel'], 'danger')

    def test_gasto_de_mes_passado_nao_conta(self):
        LimiteCategoria.objects.create(usuario=self.user, categoria=self.cat_d, valor=Decimal('100'))
        self.nova('D', '500.00', data=timezone.localdate().replace(day=1) - timedelta(days=1))
        self.assertEqual(self.client.get(reverse('dashboard')).context['alertas'], [])

    def test_salvar_limite_atualiza_o_existente(self):
        for valor in ('100', '200'):
            self.client.post(reverse('limites'), {'categoria': self.cat_d.pk, 'valor': valor})
        self.assertEqual(LimiteCategoria.objects.filter(usuario=self.user).count(), 1)
        self.assertEqual(LimiteCategoria.objects.get(usuario=self.user).valor, Decimal('200.00'))

    def test_limite_nao_aceita_categoria_de_receita(self):
        r = self.client.post(reverse('limites'), {'categoria': self.cat_r.pk, 'valor': '100'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(LimiteCategoria.objects.count(), 0)


class MetaTests(BaseFinanceiraTest):
    def test_criar_meta_com_prazo_futuro(self):
        prazo = (timezone.localdate() + timedelta(days=30)).isoformat()
        r = self.client.post(reverse('metas'), {'nome': 'Fone', 'valor_alvo': '200', 'prazo': prazo})
        self.assertRedirects(r, reverse('metas'))
        self.assertEqual(MetaFinanceira.objects.get().usuario, self.user)

    def test_prazo_passado_e_recusado(self):
        prazo = (timezone.localdate() - timedelta(days=1)).isoformat()
        r = self.client.post(reverse('metas'), {'nome': 'Fone', 'valor_alvo': '200', 'prazo': prazo})
        self.assertContains(r, 'A data limite deve ser futura.')
        self.assertEqual(MetaFinanceira.objects.count(), 0)

    def test_progresso_e_conclusao(self):
        m = MetaFinanceira.objects.create(usuario=self.user, nome='Fone', valor_alvo=Decimal('200'),
                                          prazo=timezone.localdate() + timedelta(days=30))
        self.client.post(reverse('contribuir_meta', args=[m.pk]), {'valor': '50'})
        m.refresh_from_db()
        self.assertEqual(m.progresso, 25)
        self.assertFalse(m.concluida)
        self.client.post(reverse('contribuir_meta', args=[m.pk]), {'valor': '500'})
        m.refresh_from_db()
        self.assertEqual(m.valor_atual, Decimal('200'))  # nao passa do alvo
        self.assertTrue(m.concluida)

    def test_nao_contribui_em_meta_de_outro_usuario(self):
        m = MetaFinanceira.objects.create(usuario=self.outro, nome='X', valor_alvo=Decimal('10'),
                                          prazo=timezone.localdate() + timedelta(days=5))
        r = self.client.post(reverse('contribuir_meta', args=[m.pk]), {'valor': '5'})
        self.assertEqual(r.status_code, 404)


class SimuladorTests(BaseFinanceiraTest):
    def calcular(self, tipo):
        return self.client.post(reverse('simulador'), {
            'principal': '1000', 'taxa': '10', 'periodos': '2', 'tipo': tipo}).context['result']

    def test_juros_simples(self):
        self.assertAlmostEqual(self.calcular('simples')['montante'], 1200.0)

    def test_juros_compostos(self):
        self.assertAlmostEqual(self.calcular('compostos')['montante'], 1210.0)

    def test_entrada_invalida_nao_quebra(self):
        r = self.client.post(reverse('simulador'), {'principal': 'abc', 'taxa': '1', 'periodos': '1'})
        self.assertEqual(r.status_code, 200)
        self.assertIsNone(r.context['result'])


class VinculoTests(BaseFinanceiraTest):
    def test_menor_gera_convite(self):
        from datetime import date
        from usuarios.models import Perfil
        Perfil.objects.create(usuario=self.user, nascimento=date(date.today().year - 14, 1, 1))
        self.client.post(reverse('parental'), {'email': 'Pai@Ex.com'})
        v = VinculoResponsavel.objects.get(jovem=self.user)
        self.assertEqual(v.email_responsavel, 'pai@ex.com')
        self.assertFalse(v.confirmado)

    def test_adulto_nao_gera_convite(self):
        self.client.post(reverse('parental'), {'email': 'pai@ex.com'})
        self.assertFalse(VinculoResponsavel.objects.filter(jovem=self.user).exists())

    def test_responsavel_confirma_vinculo_e_ve_resumo(self):
        pai = User.objects.create_user('pai@ex.com', 'pai@ex.com', 'Senha-Forte-123')
        v = VinculoResponsavel.objects.create(jovem=self.user, email_responsavel='pai@ex.com')
        self.nova('R', '40.00')
        self.client.logout()
        self.client.login(username='pai@ex.com', password='Senha-Forte-123')
        self.client.get(reverse('aceitar_vinculo', args=[v.token]))
        v.refresh_from_db()
        self.assertTrue(v.confirmado)
        self.assertEqual(v.responsavel, pai)
        r = self.client.get(reverse('parental'))
        self.assertEqual(r.context['monitorados'][0]['saldo'], Decimal('40.00'))

    def test_email_diferente_nao_confirma(self):
        v = VinculoResponsavel.objects.create(jovem=self.user, email_responsavel='pai@ex.com')
        self.client.logout()
        self.client.login(username='bia@ex.com', password='Senha-Forte-123')
        self.client.get(reverse('aceitar_vinculo', args=[v.token]))
        v.refresh_from_db()
        self.assertFalse(v.confirmado)


class ContaMenorTests(TestCase):
    """RN02: menor de idade so usa a conta depois que o responsavel confirma o vinculo."""

    def setUp(self):
        from datetime import date
        from usuarios.models import Perfil
        hoje = date.today()
        self.menor = User.objects.create_user('jo@ex.com', 'jo@ex.com', 'Senha-Forte-123', first_name='Jo')
        Perfil.objects.create(usuario=self.menor, nascimento=date(hoje.year - 15, 1, 1), email_responsavel='pai@ex.com')
        self.vinculo = VinculoResponsavel.objects.create(jovem=self.menor, email_responsavel='pai@ex.com')
        self.pai = User.objects.create_user('pai@ex.com', 'pai@ex.com', 'Senha-Forte-123', first_name='Pai')
        self.client.login(username='jo@ex.com', password='Senha-Forte-123')

    def test_menor_sem_confirmacao_e_levado_ao_painel_parental(self):
        for nome in ('dashboard', 'transacoes', 'nova_transacao', 'metas', 'limites', 'alertas'):
            r = self.client.get(reverse(nome))
            self.assertRedirects(r, reverse('parental'), msg_prefix=nome)

    def test_menor_pode_usar_telas_sem_dados_pessoais(self):
        for nome in ('parental', 'simulador', 'educativo', 'privacidade'):
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200, nome)

    def test_painel_mostra_acordo_pendente(self):
        self.assertContains(self.client.get(reverse('parental')), 'Acordo parental: Pendente')

    def test_menor_nao_consegue_registrar_movimentacao(self):
        cat = CategoriaFinanceira.objects.get_or_create(usuario=None, nome='Mesada', defaults={'tipo': 'R'})[0]
        self.client.post(reverse('nova_transacao'), {
            'tipo': 'R', 'descricao': 'x', 'valor': '10', 'categoria': cat.pk,
            'data': timezone.localdate().isoformat()})
        self.assertEqual(Transacao.objects.count(), 0)

    def test_libera_depois_da_confirmacao(self):
        self.client.logout()
        self.client.login(username='pai@ex.com', password='Senha-Forte-123')
        self.client.post(reverse('parental'), {'codigo': str(self.vinculo.token)})
        self.client.get(reverse('aceitar_vinculo', args=[self.vinculo.token]))
        self.client.logout()
        self.client.login(username='jo@ex.com', password='Senha-Forte-123')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertContains(self.client.get(reverse('parental')), 'Acordo parental: Confirmado')

    def test_responsavel_informa_codigo_na_tela(self):
        self.client.logout()
        self.client.login(username='pai@ex.com', password='Senha-Forte-123')
        r = self.client.post(reverse('parental'), {'codigo': str(self.vinculo.token)})
        self.assertRedirects(r, reverse('aceitar_vinculo', args=[self.vinculo.token]), fetch_redirect_response=False)
        r = self.client.post(reverse('parental'), {'codigo': 'lixo'}, follow=True)
        self.assertContains(r, 'Código de convite inválido.')

    def test_painel_parental_so_no_menu_de_quem_precisa(self):
        self.assertContains(self.client.get(reverse('parental')), 'href="/responsavel/"')
        livre = User.objects.create_user('adulto@ex.com', 'adulto@ex.com', 'Senha-Forte-123')
        self.client.logout()
        self.client.login(username='adulto@ex.com', password='Senha-Forte-123')
        self.assertNotContains(self.client.get(reverse('dashboard')), 'href="/responsavel/"')
        # o responsavel convidado enxerga o item
        self.client.logout()
        self.client.login(username='pai@ex.com', password='Senha-Forte-123')
        self.assertContains(self.client.get(reverse('dashboard')), 'href="/responsavel/"')


class AlertaHistoricoTests(BaseFinanceiraTest):
    def registrar(self, valor):
        return self.client.post(reverse('nova_transacao'), {
            'tipo': 'D', 'descricao': 'x', 'valor': valor, 'categoria': self.cat_d.pk,
            'data': timezone.localdate().isoformat()}, follow=True)

    def test_alertas_sao_gravados_aos_80_e_100(self):
        from .models import Alerta
        LimiteCategoria.objects.create(usuario=self.user, categoria=self.cat_d, valor=Decimal('100'))
        self.registrar('50')
        self.assertEqual(Alerta.objects.count(), 0)
        r = self.registrar('35')  # 85%
        self.assertEqual(list(Alerta.objects.values_list('nivel', flat=True)), ['A'])
        self.assertContains(r, 'Atenção: você já usou 85%')
        r = self.registrar('20')  # 105%
        self.assertEqual(sorted(Alerta.objects.values_list('nivel', flat=True)), ['A', 'L'])
        self.assertContains(r, 'Limite de Alimentação atingido')

    def test_alerta_nao_se_repete_no_mesmo_mes(self):
        from .models import Alerta
        LimiteCategoria.objects.create(usuario=self.user, categoria=self.cat_d, valor=Decimal('100'))
        self.registrar('90')
        self.registrar('1')
        self.assertEqual(Alerta.objects.count(), 1)

    def test_historico_e_marcar_como_lido(self):
        from .models import Alerta
        LimiteCategoria.objects.create(usuario=self.user, categoria=self.cat_d, valor=Decimal('100'))
        self.registrar('90')
        r = self.client.get(reverse('alertas'))
        self.assertContains(r, 'Aviso preventivo (80%)')
        self.assertEqual(r.context['alertas_nao_lidos'], 1)
        self.client.post(reverse('alertas'))
        self.assertTrue(Alerta.objects.get().lida)

    def test_historico_e_isolado_por_usuario(self):
        from .models import Alerta
        Alerta.objects.create(usuario=self.outro, categoria=self.cat_d, nivel='L', mes=1, ano=2026,
                              percentual=100, valor_gasto=1, valor_limite=1)
        self.assertEqual(len(self.client.get(reverse('alertas')).context['alertas']), 0)


class EditarMetaTests(BaseFinanceiraTest):
    def criar(self, **kw):
        return MetaFinanceira.objects.create(
            usuario=self.user, nome='Fone', valor_alvo=Decimal('200'),
            prazo=timezone.localdate() + timedelta(days=30), **kw)

    def test_editar_meta(self):
        m = self.criar()
        prazo = (timezone.localdate() + timedelta(days=60)).isoformat()
        r = self.client.post(reverse('editar_meta', args=[m.pk]), {'nome': 'Fone novo', 'valor_alvo': '300', 'prazo': prazo})
        self.assertRedirects(r, reverse('metas'))
        m.refresh_from_db()
        self.assertEqual((m.nome, m.valor_alvo), ('Fone novo', Decimal('300.00')))

    def test_editar_mantem_prazo_antigo_sem_reclamar(self):
        m = self.criar()
        r = self.client.post(reverse('editar_meta', args=[m.pk]), {
            'nome': 'Outro nome', 'valor_alvo': '200', 'prazo': m.prazo.isoformat()})
        self.assertRedirects(r, reverse('metas'))

    def test_editar_nao_aceita_prazo_novo_no_passado(self):
        m = self.criar()
        passado = (timezone.localdate() - timedelta(days=2)).isoformat()
        r = self.client.post(reverse('editar_meta', args=[m.pk]), {'nome': 'x', 'valor_alvo': '200', 'prazo': passado})
        self.assertContains(r, 'A data limite deve ser futura.')

    def test_reduzir_alvo_conclui_a_meta(self):
        m = self.criar(valor_atual=Decimal('150'))
        self.client.post(reverse('editar_meta', args=[m.pk]), {
            'nome': 'Fone', 'valor_alvo': '100', 'prazo': m.prazo.isoformat()})
        m.refresh_from_db()
        self.assertTrue(m.concluida)
        self.assertEqual(m.valor_atual, Decimal('100.00'))

    def test_excluir_meta(self):
        m = self.criar()
        self.client.post(reverse('excluir_meta', args=[m.pk]))
        self.assertFalse(MetaFinanceira.objects.exists())
        self.assertEqual(self.client.get(reverse('excluir_meta', args=[m.pk])).status_code, 405)

    def test_nao_edita_nem_exclui_meta_de_outro(self):
        m = MetaFinanceira.objects.create(usuario=self.outro, nome='X', valor_alvo=Decimal('10'),
                                          prazo=timezone.localdate() + timedelta(days=5))
        self.assertEqual(self.client.get(reverse('editar_meta', args=[m.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('excluir_meta', args=[m.pk])).status_code, 404)


class NovaReceitaDespesaTests(BaseFinanceiraTest):
    def test_atalhos_preselecionam_o_tipo(self):
        r = self.client.get(reverse('nova_transacao') + '?tipo=R')
        self.assertContains(r, 'Nova receita')
        self.assertEqual(r.context['form'].initial['tipo'], 'R')
        self.assertContains(self.client.get(reverse('nova_transacao') + '?tipo=D'), 'Nova despesa')


class DashboardEvolucaoTests(BaseFinanceiraTest):
    def test_grafico_de_linha_por_mes(self):
        hoje = timezone.localdate()
        self.nova('R', '100.00', data=hoje)
        self.nova('D', '40.00', data=hoje)
        r = self.client.get(reverse('dashboard'))
        self.assertTrue(r.context['tem_evolucao'])
        ev = r.context['evolucao']
        self.assertEqual(ev['receitas'][hoje.month - 1], 100.0)
        self.assertEqual(ev['despesas'][hoje.month - 1], 40.0)
        self.assertContains(r, 'id="lineChart"')

    def test_sem_movimentacao_nao_mostra_grafico(self):
        r = self.client.get(reverse('dashboard'))
        self.assertFalse(r.context['tem_evolucao'])
        self.assertNotContains(r, 'id="lineChart"')


class SimuladorPoupancaTests(BaseFinanceiraTest):
    def test_poupanca_com_aportes(self):
        r = self.client.post(reverse('simulador'), {
            'principal': '1000', 'taxa': '10', 'periodos': '2', 'tipo': 'poupanca', 'aporte': '100'})
        res = r.context['result']
        # 1000*1,21 + 100*((1,21-1)/0,10) = 1210 + 210
        self.assertAlmostEqual(res['montante'], 1420.0)
        self.assertAlmostEqual(res['investido'], 1200.0)
        self.assertAlmostEqual(res['juros'], 220.0)
