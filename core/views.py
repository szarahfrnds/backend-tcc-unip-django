from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Curso, Professor, Aluno, Turma, Aula, Presenca
from .serializers import *

class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True
        return bool(request.user and request.user.is_staff)

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    permission_classes = [IsStaffOrReadOnly]

class TurmaViewSet(viewsets.ModelViewSet):
    queryset = Turma.objects.all()
    serializer_class = TurmaSerializer
    permission_classes = [IsStaffOrReadOnly]

class AulaViewSet(viewsets.ModelViewSet):
    queryset = Aula.objects.all()
    serializer_class = AulaSerializer
    permission_classes = [IsStaffOrReadOnly]

class PresencaViewSet(viewsets.ModelViewSet):
    queryset = Presenca.objects.all()
    serializer_class = PresencaSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=["post"])
    def marcar(self, request):
        aula_id = request.data.get("aula_id")
        aluno_id = request.data.get("aluno_id")
        presente = bool(request.data.get("presente", True))
        if not aula_id or not aluno_id:
            return Response({"detail": "aula_id e aluno_id são obrigatórios."},
                            status=status.HTTP_400_BAD_REQUEST)
        presenca, _ = Presenca.objects.update_or_create(
            aula_id=aula_id, aluno_id=aluno_id,
            defaults={"presente": presente, "marcado_em": timezone.now()},
        )
        return Response(PresencaSerializer(presenca).data)
