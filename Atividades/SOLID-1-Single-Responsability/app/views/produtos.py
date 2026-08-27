from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.views import View

from app.forms.ProdutoForm import ProdutoForm
from app.repositories.ProdutoRepository import ProdutoRepository

class ProdutoAcoes:
    def produto_salvar(request):
        acao = request.POST.get('acao')
        form = request.POST

        if acao == 'Inclusão':
            ProdutoRepository.inserir(form)
        elif acao == 'Exclusão':
            ProdutoRepository.excluir(form['id'])
        else:
            ProdutoRepository.alterar(form)
        return HttpResponseRedirect(reverse("produtos"))
            
    def produto_listar(request):
        try:
            registros = ProdutoRepository.listar()
            return render(request, 'produtos_listar.html', {'acao': 'Listagem', 'registros': registros})
        except Exception as err:
            return render(request, 'home.html', {'ERRO': err})

class ProdutoExibir:
    def produto_exibir_alterar(request, id):
        registro = ProdutoRepository.buscar(id)
        return render(request, 'produtos_editar.html', {'acao': 'Alteração', 'form': ProdutoForm(initial=registro)})
    
    def produto_exibir_inclusao(request):
        return render(request, 'produtos_editar.html', {'acao': 'Inclusão', 'form': ProdutoForm()})

    def produto_exibir_excluir(request, id):
        registro = ProdutoRepository.buscar(id)
        return render(request, 'produtos_editar.html', {'acao': 'Exclusão', 'form': ProdutoForm(initial=registro)})