"""
Control de acceso por rol.

Los roles se asignan con grupos de Django:
  - Administrador: CRUD completo en todos los recursos.
  - Tecnico: consulta todo; registra y actualiza vehículos y órdenes (sin eliminar).
  - Cliente: solo consulta sus propios vehículos y órdenes.
Un superusuario se trata siempre como Administrador.
"""

from rest_framework.permissions import BasePermission

ADMINISTRADOR = "Administrador"
TECNICO = "Tecnico"
CLIENTE = "Cliente"
ROLES = (ADMINISTRADOR, TECNICO, CLIENTE)


def obtener_rol(usuario):
    if usuario.is_superuser:
        return ADMINISTRADOR
    nombres_grupos = set(usuario.groups.values_list("name", flat=True))
    for rol in ROLES:
        if rol in nombres_grupos:
            return rol
    return None


class PermisoPorRol(BasePermission):
    """
    Cada vista define `permisos_por_rol`, un diccionario
    {rol: [métodos HTTP permitidos]}. Si el rol no aparece, se deniega.
    """

    message = "Su rol no tiene permiso para realizar esta operación."

    def has_permission(self, request, view):
        rol = obtener_rol(request.user)
        metodo = "GET" if request.method == "HEAD" else request.method
        permitidos = getattr(view, "permisos_por_rol", {}).get(rol, [])
        return metodo in permitidos
