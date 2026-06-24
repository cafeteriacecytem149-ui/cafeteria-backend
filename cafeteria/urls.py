from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    CafeteriaViewSet,
    CategoriaViewSet,
    ProductoViewSet,
    UsuarioViewSet,
    RolViewSet,
    PedidoViewSet,
    DetallePedidoViewSet,
    PagoViewSet
)

router = DefaultRouter()
router.register(r'cafeterias', CafeteriaViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'usuarios', UsuarioViewSet)
router.register(r'roles', RolViewSet)
router.register(r'pedidos', PedidoViewSet)
router.register(r'detalles', DetallePedidoViewSet)
router.register(r'pagos', PagoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
