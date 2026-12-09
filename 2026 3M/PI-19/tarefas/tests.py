from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Tarefa


class TarefasTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('a@a.com', password='Senha-Forte-123', first_name='Ana')
        self.outro = User.objects.create_user('b@b.com', password='Senha-Forte-123')
        self.cat = Categoria.objects.get(nome='Estudo')  # criada pela migracao
        self.client.force_login(self.user)

    def _nova(self, **kw):
        dados = {'titulo': 'Estudar Django', 'categoria': self.cat.pk,
                 'status': 'P', 'prioridade': 'M', 'prazo': '2026-08-15'}
        dados.update(kw)
        return self.client.post(reverse('form_tarefa'), dados)

    def test_exige_login(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse('lista_tarefas')).status_code, 302)

    def test_criar_e_listar(self):
        self.assertRedirects(self._nova(), reverse('lista_tarefas'))
        t = Tarefa.objects.get()
        self.assertEqual((t.usuario, t.prazo), (self.user, date(2026, 8, 15)))
        r = self.client.get(reverse('lista_tarefas'))
        self.assertContains(r, 'Estudar Django')
        self.assertContains(r, '15/08/2026')
        self.assertEqual(r.context['contadores']['pendentes'], 1)

    def test_titulo_curto_e_categoria_obrigatoria(self):
        self.assertContains(self._nova(titulo='ab'), 'pelo menos 3 caracteres')
        self.assertContains(self._nova(categoria=''), 'Escolha uma categoria.')
        self.assertEqual(Tarefa.objects.count(), 0)

    def test_prazo_opcional(self):
        self._nova(prazo='')
        self.assertIsNone(Tarefa.objects.get().prazo)

    def test_editar_status_excluir(self):
        self._nova()
        t = Tarefa.objects.get()
        self.client.post(reverse('editar_tarefa', args=[t.pk]), {
            'titulo': 'Novo titulo', 'categoria': self.cat.pk, 'status': 'EA',
            'prioridade': 'A', 'prazo': ''})
        t.refresh_from_db()
        self.assertEqual((t.titulo, t.status, t.prioridade), ('Novo titulo', 'EA', 'A'))
        self.client.post(reverse('alterar_status', args=[t.pk]))
        t.refresh_from_db()
        self.assertEqual(t.status, 'C')
        self.client.post(reverse('excluir_tarefa', args=[t.pk]))
        self.assertEqual(Tarefa.objects.count(), 0)

    def test_excluir_exige_post(self):
        self._nova()
        t = Tarefa.objects.get()
        self.assertEqual(self.client.get(reverse('excluir_tarefa', args=[t.pk])).status_code, 405)

    def test_usuario_nao_acessa_tarefa_de_outro(self):
        self._nova()
        t = Tarefa.objects.get()
        self.client.force_login(self.outro)
        self.assertEqual(self.client.get(reverse('editar_tarefa', args=[t.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('excluir_tarefa', args=[t.pk])).status_code, 404)
        self.assertNotContains(self.client.get(reverse('lista_tarefas')), 'Estudar Django')

    def test_categoria_protegida(self):
        self._nova()
        self.client.post(reverse('excluir_categoria', args=[self.cat.pk]))
        self.assertTrue(Categoria.objects.filter(pk=self.cat.pk).exists())
        livre = Categoria.objects.get(nome='Pessoal')
        self.client.post(reverse('excluir_categoria', args=[livre.pk]))
        self.assertFalse(Categoria.objects.filter(pk=livre.pk).exists())

    def test_categorias_e_telas(self):
        for nome in ('form_tarefa', 'categorias'):
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200)
        r = self.client.post(reverse('categorias'), {'nome': 'Saude', 'descricao': ''})
        self.assertRedirects(r, reverse('categorias'))

    def test_concluir_model(self):
        self._nova()
        t = Tarefa.objects.get()
        t.concluir()
        self.assertEqual(Tarefa.objects.get().status, 'C')
