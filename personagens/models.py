from django.db import models

class Personagem(models.Model):
    nome = models.CharField(max_length=100)
    classe = models.CharField(max_length=50)
    nivel = models.IntegerField(default=1)
    vida_atual = models.IntegerField(default=10)
    vida_maxima = models.IntegerField(default=10)
    experiencia = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.nome} (Nível {self.nivel} - {self.classe})"

