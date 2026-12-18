from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo
from .permisos import ADMINISTRADOR, CLIENTE, TECNICO, PermisoPorRol, obtener_rol
from .serializers import (
    CategoriaServicioSerializer,
    ClienteSerializer,
    OrdenTrabajoSerializer,
    VehiculoSerializer,
)

TODOS = ["GET", "POST", "PUT", "PATCH", "DELETE"]
LECTURA = ["GET"]
REGISTRO_TECNICO = ["GET", "POST", "PUT", "PATCH"]


def filtrar_por_cliente(queryset, usuario, campo_correo):
    """Si el usuario tiene rol Cliente, solo ve los registros cuyo correo coincide con el suyo."""
    if obtener_rol(usuario) != CLIENTE:
        return queryset
    if not usuario.email:
        return queryset.none()
    return queryset.filter(**{f"{campo_correo}__iexact": usuario.email})


class RecursoProtegido(viewsets.ModelViewSet):
    """Base común: autenticación JWT, permisos por rol y borrado seguro."""

    permission_classes = [IsAuthenticated, PermisoPorRol]
    permisos_por_rol = {}
    nombre_recurso = "Registro"

    def get_object(self):
        """Igual que el original, pero con un mensaje 404 en español y consistente."""
        queryset = self.filter_queryset(self.get_queryset())
        try:
            objeto = queryset.get(pk=self.kwargs[self.lookup_field])
        except (queryset.model.DoesNotExist, ValueError):
            raise NotFound("No se encontró un registro con el ID indicado.")
        self.check_object_permissions(self.request, objeto)
        return objeto

    def destroy(self, request, *args, **kwargs):
        instancia = self.get_object()
        try:
            instancia.delete()
        except ProtectedError:
            return Response(
                {
                    "detail": (
                        "No se puede eliminar este registro porque tiene "
                        "registros relacionados (por ejemplo, órdenes de trabajo)."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )
        return Response(
            {"detail": f"{self.nombre_recurso} eliminado correctamente."},
            status=status.HTTP_200_OK,
        )


class ClienteViewSet(RecursoProtegido):
    queryset = Cliente.objects.order_by("id")
    serializer_class = ClienteSerializer
    nombre_recurso = "Cliente"
    permisos_por_rol = {
        ADMINISTRADOR: TODOS,
        TECNICO: LECTURA,
    }


class CategoriaServicioViewSet(RecursoProtegido):
    serializer_class = CategoriaServicioSerializer
    nombre_recurso = "Categoría de servicio"
    permisos_por_rol = {
        ADMINISTRADOR: TODOS,
        TECNICO: LECTURA,
        CLIENTE: LECTURA,
    }

    def get_queryset(self):
        queryset = CategoriaServicio.objects.order_by("id")
        filtro = self.request.query_params.get("activa")
        if filtro is not None:
            valores = {"true": True, "1": True, "false": False, "0": False}
            if filtro.lower() not in valores:
                raise ValidationError({"activa": "Valor inválido. Use true o false."})
            queryset = queryset.filter(activa=valores[filtro.lower()])
        return queryset


class VehiculoViewSet(RecursoProtegido):
    serializer_class = VehiculoSerializer
    nombre_recurso = "Vehículo"
    permisos_por_rol = {
        ADMINISTRADOR: TODOS,
        TECNICO: REGISTRO_TECNICO,
        CLIENTE: LECTURA,
    }

    def get_queryset(self):
        queryset = Vehiculo.objects.select_related("propietario").order_by("id")
        return filtrar_por_cliente(queryset, self.request.user, "propietario__correo")


class OrdenTrabajoViewSet(RecursoProtegido):
    serializer_class = OrdenTrabajoSerializer
    nombre_recurso = "Orden de trabajo"
    permisos_por_rol = {
        ADMINISTRADOR: TODOS,
        TECNICO: REGISTRO_TECNICO,
        CLIENTE: LECTURA,
    }

    def get_queryset(self):
        queryset = OrdenTrabajo.objects.select_related("vehiculo", "categoria").order_by("id")
        return filtrar_por_cliente(queryset, self.request.user, "vehiculo__propietario__correo")
