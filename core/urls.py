from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import CursoViewSet, TurmaViewSet, AulaViewSet, PresencaViewSet

router = DefaultRouter()
router.register("cursos", CursoViewSet)
router.register("turmas", TurmaViewSet)
router.register("aulas", AulaViewSet)
router.register("presencas", PresencaViewSet)

urlpatterns = [
    path("auth/jwt/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/jwt/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("", include(router.urls)),
]
