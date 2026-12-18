"""
Carga los datos mínimos exigidos por el enunciado:
  - 3 clientes, 3 categorías (2 activas y 1 inactiva), 4 vehículos y 6 órdenes
    en distintos estados.
  - Grupos de rol y usuarios de demostración.

El comando es idempotente: puede ejecutarse varias veces sin duplicar datos.
"""

import os

from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand
from django.db import transaction

from taller.models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo
from taller.permisos import ADMINISTRADOR, CLIENTE, TECNICO

CONTRASENA_DEMO = os.environ.get("RUTASUR_DEMO_PASSWORD", "RutaSur#2026")


class Command(BaseCommand):
    help = "Carga datos de prueba de RutaSur Fleet & Service (idempotente)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--password",
            default=CONTRASENA_DEMO,
            help="Contraseña de los usuarios de demostración (solo desarrollo).",
        )

    @transaction.atomic
    def handle(self, *args, **opciones):
        contrasena = opciones["password"]

        # 1. Roles (grupos)
        grupos = {nombre: Group.objects.get_or_create(name=nombre)[0]
                  for nombre in (ADMINISTRADOR, TECNICO, CLIENTE)}

        # 2. Clientes
        camila, _ = Cliente.objects.update_or_create(
            rut="12345678-5",
            defaults={
                "nombre": "Camila Rojas Muñoz",
                "correo": "camila.rojas@ejemplo.cl",
                "telefono": "+56 9 8765 4321",
            },
        )
        transportes, _ = Cliente.objects.update_or_create(
            rut="76123456-0",
            defaults={
                "nombre": "Transportes del Maule SpA",
                "correo": "contacto@transportesdelmaule.cl",
                "telefono": "+56 71 223 4455",
            },
        )
        pedro, _ = Cliente.objects.update_or_create(
            rut="18765432-7",
            defaults={
                "nombre": "Pedro Alarcón Silva",
                "correo": "pedro.alarcon@ejemplo.cl",
                "telefono": "+56 9 1234 5678",
            },
        )

        # 3. Categorías de servicio (2 activas y 1 inactiva)
        mantencion, _ = CategoriaServicio.objects.update_or_create(
            nombre="Mantención Preventiva",
            defaults={
                "descripcion": "Cambio de aceite y filtros, revisión de niveles y componentes.",
                "activa": True,
            },
        )
        frenos, _ = CategoriaServicio.objects.update_or_create(
            nombre="Frenos",
            defaults={
                "descripcion": "Revisión y cambio de pastillas, discos y líquido de frenos.",
                "activa": True,
            },
        )
        diagnostico_electronico, _ = CategoriaServicio.objects.update_or_create(
            nombre="Diagnóstico Electrónico",
            defaults={
                "descripcion": "Lectura de códigos de falla con escáner OBD-II. Servicio suspendido.",
                "activa": False,
            },
        )

        # 4. Vehículos vinculados a distintos clientes (4 vehículos, 3 clientes)
        hilux, _ = Vehiculo.objects.update_or_create(
            patente="BCDF12",
            defaults={"marca": "Toyota", "modelo": "Hilux", "anio": 2019, "propietario": camila},
        )
        sportage, _ = Vehiculo.objects.update_or_create(
            patente="JKLP45",
            defaults={"marca": "Kia", "modelo": "Sportage", "anio": 2021, "propietario": camila},
        )
        h1, _ = Vehiculo.objects.update_or_create(
            patente="GHTR78",
            defaults={"marca": "Hyundai", "modelo": "H-1", "anio": 2018, "propietario": transportes},
        )
        frontier, _ = Vehiculo.objects.update_or_create(
            patente="RZXW90",
            defaults={"marca": "Nissan", "modelo": "Frontier", "anio": 2023, "propietario": pedro},
        )

        # 5. Órdenes de trabajo en distintos estados (2 de cada uno)
        ordenes = [
            ("OT-2026-001", hilux, mantencion, "Cambio de aceite y filtros según kilometraje de 60.000 km.", "85000.00", OrdenTrabajo.Estado.FINALIZADA),
            ("OT-2026-002", h1, frenos, "Pastillas delanteras desgastadas al 80 %, discos con marca de rayado.", "210000.50", OrdenTrabajo.Estado.EN_REPARACION),
            ("OT-2026-003", frontier, mantencion, "Revisión general de 30.000 km, cambio de aceite y bujías.", "120000.00", OrdenTrabajo.Estado.INGRESADA),
            ("OT-2026-004", sportage, frenos, "Ruido al frenar en eje trasero, revisar zapatas y tambores.", "95000.00", OrdenTrabajo.Estado.INGRESADA),
            ("OT-2026-005", h1, mantencion, "Cambio de filtro de aire y correa de accesorios, revisión de niveles.", "145000.00", OrdenTrabajo.Estado.FINALIZADA),
            ("OT-2026-006", hilux, frenos, "Reemplazo de líquido de frenos y revisión de cañerías y pinzas.", "68000.00", OrdenTrabajo.Estado.EN_REPARACION),
        ]
        for folio, vehiculo, categoria, diagnostico, costo, estado in ordenes:
            OrdenTrabajo.objects.update_or_create(
                folio=folio,
                defaults={
                    "vehiculo": vehiculo,
                    "categoria": categoria,
                    "diagnostico": diagnostico,
                    "costo_total": costo,
                    "estado": estado,
                },
            )

        # 6. Usuarios de demostración, uno por rol
        usuarios = [
            ("admin_rutasur", ADMINISTRADOR, "admin@rutasur.cl", True),
            ("tecnico_juan", TECNICO, "juan.tecnico@rutasur.cl", False),
            ("cliente_camila", CLIENTE, camila.correo, False),
        ]
        for username, rol, correo, es_staff in usuarios:
            usuario, _ = User.objects.get_or_create(username=username)
            usuario.email = correo
            usuario.is_staff = es_staff
            usuario.set_password(contrasena)
            usuario.save()
            usuario.groups.set([grupos[rol]])

        self.stdout.write(self.style.SUCCESS(
            "Datos de prueba cargados: 3 clientes, 3 categorías, 4 vehículos, 6 órdenes y 3 usuarios."
        ))
