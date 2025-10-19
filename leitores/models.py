from django.db import models
from datetime import date, timedelta

class Leitor(models.Model):
    nome = models.CharField(max_length=50)
    sobrenome = models.CharField(max_length=50)
    email = models.EmailField()
    cpf = models.CharField(max_length=11)
    endereco = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.nome

class Livro(models.Model):
    livro = models.CharField(max_length=50)
    autor = models.CharField(max_length=50)
    ano = models.IntegerField()
    leitor = models.ForeignKey(Leitor, on_delete=models.CASCADE, related_name='livros')
    emprestado_em = models.DateField(auto_now_add=True) # aqui a data que o livro foi emprestado 
    devolucao_em = models.DateField(null=True, blank=True) # aqui a data que o livro foi devolvido

    def save(self, *args, **kwargs):
        # Define uma data de devolução padrão (por exemplo, 7 dias após o empréstimo)
        if not self.devolucao_prevista:
            self.devolucao_prevista = date.today() + timedelta(days=7)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.livro


