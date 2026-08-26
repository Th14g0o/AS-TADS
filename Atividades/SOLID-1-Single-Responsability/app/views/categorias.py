from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from app.forms.CategoriaForm import CategoriaForm
from app.repositories.CategoriaRepository import CategoriaRepository

def categorias(request, acao=None, id=None):
    try:
        if acao is None:
            registros = CategoriaRepository.listar()

            return render(
                request,
                'categorias_listar.html',
                {'registros': registros}
            )

        elif acao == 'salvar':
            form_data = request.POST
            acao_form = form_data['acao']

            if acao_form == 'Inclusão':
                CategoriaRepository.inserir(form_data['descricao'])

            elif acao_form == 'Exclusão':
                CategoriaRepository.excluir(form_data['id'])

            else:
                CategoriaRepository.alterar(
                    form_data['id'],
                    form_data['descricao']
                )

            return HttpResponseRedirect(reverse('categorias'))

        elif acao == 'incluir':
            return render(
                request,
                'categorias_editar.html',
                {
                    'acao': 'Inclusão',
                    'form': CategoriaForm()
                }
            )

        elif acao in ['alterar', 'excluir']:
            registro = CategoriaRepository.buscar(id)

            acao_texto = 'Alteração' if acao == 'alterar' else 'Exclusão'

            return render(
                request,
                'categorias_editar.html',
                {
                    'acao': acao_texto,
                    'form': CategoriaForm(initial=registro)
                }
            )

        else:
            raise Exception('Ação inválida')

    except Exception as err:
        return render(
            request,
            'home.html',
            {'ERRO': err}
        )