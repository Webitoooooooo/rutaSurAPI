"""Rutas REST del taller. Quedan bajo el prefijo /api/ (definido en rutaSurAPI/urls.py)."""

from rest_framework.routers import SimpleRouter

from .views import (
    CategoriaServicioViewSet,
    ClienteViewSet,
    OrdenTrabajoViewSet,
    VehiculoViewSet,
)

router = SimpleRouter()
router.register(r"clientes", ClienteViewSet, basename="cliente")
router.register(r"categorias", CategoriaServicioViewSet, basename="categoria")
router.register(r"vehiculos", VehiculoViewSet, basename="vehiculo")
router.register(r"ordenes", OrdenTrabajoViewSet, basename="orden")

urlpatterns = router.urls
