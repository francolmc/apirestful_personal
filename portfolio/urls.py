from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from . import api

router = DefaultRouter()

router.register("categorias", api.CategoriaViewSet, basename="categoria")
router.register("tecnologias", api.TecnologiaViewSet, basename="tecnologia")
router.register("proyectos", api.ProyectoViewSet, basename="proyecto")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/register/", api.RegistroView.as_view(), name="registro"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/token/verify/", TokenVerifyView.as_view(), name="token_verify"),
    path("auth/profile/", api.PerfilView.as_view(), name="perfil"),
    
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
