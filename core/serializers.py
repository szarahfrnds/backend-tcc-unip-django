from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Curso, Professor, Aluno, Turma, Aula, Presenca

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name", "email"]

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = "__all__"

class ProfessorSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Professor
        fields = "__all__"

class AlunoSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    curso = CursoSerializer()
    class Meta:
        model = Aluno
        fields = "__all__"

class TurmaSerializer(serializers.ModelSerializer):
    curso = CursoSerializer()
    class Meta:
        model = Turma
        fields = "__all__"

class AulaSerializer(serializers.ModelSerializer):
    turma = TurmaSerializer()
    class Meta:
        model = Aula
        fields = "__all__"

class PresencaSerializer(serializers.ModelSerializer):
    aula = AulaSerializer()
    aluno = AlunoSerializer()
    class Meta:
        model = Presenca
        fields = "__all__"
