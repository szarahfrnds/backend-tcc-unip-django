from django.db import models
from django.contrib.auth.models import User

class Curso(models.Model):
    nome = models.CharField(max_length=120, unique=True)
    def __str__(self): return self.nome

class Professor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    matricula = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.user.get_full_name() or self.user.username

class Aluno(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    ra = models.CharField(max_length=50, unique=True)
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT, related_name="alunos")
    def __str__(self): return f"{self.ra} - {self.user.get_full_name() or self.user.username}"

class Turma(models.Model):
    nome = models.CharField(max_length=120)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name="turmas")
    professores = models.ManyToManyField(Professor, related_name="turmas")
    def __str__(self): return f"{self.curso.nome} - {self.nome}"

class Aula(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, related_name="aulas")
    inicio = models.DateTimeField()
    fim = models.DateTimeField()
    assunto = models.CharField(max_length=255, blank=True)
    def __str__(self): return f"{self.turma} - {self.inicio:%d/%m/%Y %H:%M}"

class Presenca(models.Model):
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE, related_name="presencas")
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name="presencas")
    presente = models.BooleanField(default=False)
    marcado_em = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ("aula", "aluno")
