from rest_framework import filters, viewsets, generics, permissions
from .models import Categoria, Tecnologia, Proyecto
from .serializers import CategoriaSerializer, RegistroSerializer, PerfilSerializer, TecnologiaSerializer, ProyectoSerializer
from .pagination import PaginacionEstandar

# Create your views here.
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer
    pagination_class = PaginacionEstandar
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = ['nombre']
    ordering_fields = ['id', 'nombre']
    ordering = ['nombre']

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = PerfilSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class TecnologiaViewSet(viewsets.ModelViewSet):
    queryset = Tecnologia.objects.order_by('nombre')
    serializer_class = TecnologiaSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer