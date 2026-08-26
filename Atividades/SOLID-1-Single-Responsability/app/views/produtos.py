from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from app.forms.ProdutoForm import ProdutoForm
from app.repositories.ProdutoRepository import ProdutoRepository

def produtos(request, acao=None, id=None):
    try:
        if acao is None:
            registros = ProdutoRepository.listar()
            return render(request, 'produtos_listar.html', {'registros': registros})

        elif acao == 'salvar':

            form_data = request.POST
            acao_form = form_data['acao']

            if acao_form == 'Inclusão':
                ProdutoRepository.inserir(form_data)

            elif acao_form == 'Exclusão':
                ProdutoRepository.excluir(form_data['id'])

            else:
                ProdutoRepository.alterar(form_data)

            return HttpResponseRedirect(reverse('produtos'))

        elif acao == 'incluir':

            return render(request,'produtos_editar.html',{'acao': 'Inclusão','form': ProdutoForm()})

        elif acao in ['alterar', 'excluir']:
            registro = ProdutoRepository.buscar(id)
            acao_texto = ('Alteração' if acao == 'alterar' else 'Exclusão')
            return render(
                request,
                'produtos_editar.html',
                {
                    'acao': acao_texto,
                    'form': ProdutoForm(
                        initial=registro
                    )
                }
            )

        else:
            raise Exception('Ação inválida')
    except Exception as err:
        return render(request, 'home.html', {'ERRO': err})