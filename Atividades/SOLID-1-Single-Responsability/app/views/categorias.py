from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.views import View

from app.forms.CategoriaForm import CategoriaForm
from app.repositories.CategoriaRepository import CategoriaRepository

class CategoriaAcoes:
    def categoria_salvar(request):
        acao = request.POST.get('acao')
        form = request.POST

        if acao == 'Inclusão':
            CategoriaRepository.inserir(form['descricao'])
        elif acao == 'Exclusão':
            CategoriaRepository.excluir(form['id'])
        else:
            CategoriaRepository.alterar(form['id'], form['descricao'])
        return HttpResponseRedirect(reverse("categorias"))
            
    def categoria_listar(request):
        try:
            registros = CategoriaRepository.listar()
            return render(request, 'categorias_listar.html', {'acao': 'Listagem', 'registros': registros})
        except Exception as err:
            return render(request, 'home.html', {'ERRO': err})

class CategoriaExibir:
    def categoria_exibir_alterar(request, id):
        registro = CategoriaRepository.buscar(id)
        return render(request, 'categorias_editar.html', {'acao': 'Alteração', 'form': CategoriaForm(initial=registro)})
    
    def categoria_exibir_inclusao(request):
        return render(request, 'categorias_editar.html', {'acao': 'Inclusão', 'form': CategoriaForm()})

    def categoria_exibir_excluir(request, id):
        registro = CategoriaRepository.buscar(id)
        return render(request, 'categorias_editar.html', {'acao': 'Exclusão', 'form': CategoriaForm(initial=registro)})