from django.shortcuts import render
from django.http import HttpResponse
from .models import Leitor, Livro
import re

def leitores(request):
    if request.method == "GET":
        return render(request, 'leitores.html')
    elif request.method == "POST":
        nome = request.POST.get('nome')
        sobrenome = request.POST.get('sobrenome')
        email = request.POST.get('email')
        cpf = request.POST.get('cpf') 
        endereco = request.POST.get('endereco')
        livros = request.POST.getlist('livro') 
        autors = request.POST.getlist('autor') 
        anos = request.POST.getlist('ano') 

        leitor = Leitor.objects.filter(cpf=cpf)
        if leitor.exists():
            return render(request, 'leitores.html', {'nome': nome, 'sobrenome': sobrenome, 'email': email,'endereco': endereco, 'livros': zip(livros, autors, anos)})
        
        if not re.fullmatch(re.compile(r'([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+@[A-Za-z0-9-]+(\.[A-Z|a-z]{2,})+'), email):
            return render(request, 'leitores.html', {'nome': nome, 'sobrenome': sobrenome, 'cpf': cpf, 'endereco': endereco, 'livros': zip(livros, autors, anos)})
        
        leitor = Leitor(
            nome=nome,
            sobrenome=sobrenome,
            email=email,
            cpf=cpf,
            endereco=endereco
        )

        leitor.save()

        for livro, autor, ano in zip(livros, autors, anos):
            li = Livro(livro=livro, autor=autor, ano=ano, leitor=leitor)
            li.save()

        return HttpResponse('tete')