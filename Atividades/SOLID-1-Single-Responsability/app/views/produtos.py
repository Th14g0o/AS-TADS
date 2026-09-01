from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from app.forms.ProdutoForm import ProdutoForm
from app.repositories.ProdutoRepository import ProdutoRepository

class ProdutoView:
    @staticmethod
    def listar(request):
        registros = ProdutoRepository.listar()
        return render(request, 'produtos_listar.html', {'registros': registros})

    @staticmethod
    def salvar(request):
        form_data = request.POST
        acao_form = form_data['acao']

        if acao_form == 'Inclusão':
            ProdutoRepository.inserir(form_data)

        elif acao_form == 'Exclusão':
            ProdutoRepository.excluir(form_data['id'])

        else:
            ProdutoRepository.alterar(form_data)

        return HttpResponseRedirect(reverse('produtos'))

    @staticmethod
    def incluir(request):
        return render(request,'produtos_editar.html',{'acao': 'Inclusão','form': ProdutoForm()})

    @staticmethod
    def alterar_excluir(request, acao, id):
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

    @staticmethod
    def produtos(request, acao=None, id=None):
        try:
            if acao is None:
                return ProdutoView.listar(request)

            elif acao == 'salvar':
                return ProdutoView.salvar(request)

            elif acao == 'incluir':

                return ProdutoView.incluir(request)

            elif acao in ['alterar', 'excluir']:
                return ProdutoView.alterar_excluir(request, acao, id)

            else:
                raise Exception('Ação inválida')
        except Exception as err:
            return render(request, 'home.html', {'ERRO': err})