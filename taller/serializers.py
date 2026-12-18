import re

from rest_framework import serializers

from .models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo

# Formato mínimo de RUT: 7 u 8 dígitos, guion y dígito verificador (0-9 o K).
PATRON_RUT = re.compile(r"^\d{7,8}-[0-9K]$")
# Patente: solo letras y números (una vez quitados espacios y guiones).
PATRON_PATENTE = re.compile(r"^[A-Z0-9]+$")

ANIO_MINIMO = 1960
ANIO_MAXIMO = 2027


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ["id", "rut", "nombre", "correo", "telefono"]

    def validate_rut(self, valor):
        if any(caracter.isspace() for caracter in valor):
            raise serializers.ValidationError("El RUT no puede contener espacios.")

        # Se normaliza: se quitan los puntos de miles y se pasa la K a mayúscula.
        rut = valor.replace(".", "").upper()

        if not PATRON_RUT.match(rut):
            raise serializers.ValidationError(
                "Formato de RUT inválido. Use el formato 12345678-5 "
                "(sin espacios, con guion y dígito verificador)."
            )

        # Se valida la unicidad sobre el RUT normalizado (con puntos no lo detecta la BD).
        existentes = Cliente.objects.filter(rut=rut)
        if self.instance is not None:
            existentes = existentes.exclude(pk=self.instance.pk)
        if existentes.exists():
            raise serializers.ValidationError("Ya existe un cliente con ese RUT.")

        return rut


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = ["id", "nombre", "descripcion", "activa"]


class VehiculoSerializer(serializers.ModelSerializer):
    # Dato descriptivo de solo lectura: el nombre del propietario.
    propietario_nombre = serializers.CharField(source="propietario.nombre", read_only=True)

    class Meta:
        model = Vehiculo
        fields = [
            "id",
            "patente",
            "marca",
            "modelo",
            "anio",
            "propietario",
            "propietario_nombre",
        ]

    def validate_anio(self, valor):
        if not ANIO_MINIMO <= valor <= ANIO_MAXIMO:
            raise serializers.ValidationError(
                f"El año debe estar entre {ANIO_MINIMO} y {ANIO_MAXIMO}."
            )
        return valor

    def validate_patente(self, valor):
        # Se normaliza: sin espacios ni guiones, en mayúsculas.
        patente = re.sub(r"[\s-]", "", valor).upper()

        if len(patente) < 6 or not PATRON_PATENTE.match(patente):
            raise serializers.ValidationError(
                "La patente debe contener al menos 6 caracteres alfanuméricos."
            )

        existentes = Vehiculo.objects.filter(patente=patente)
        if self.instance is not None:
            existentes = existentes.exclude(pk=self.instance.pk)
        if existentes.exists():
            raise serializers.ValidationError("Ya existe un vehículo con esa patente.")

        return patente


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    # Datos descriptivos de solo lectura, junto a los IDs de las claves foráneas.
    vehiculo_patente = serializers.CharField(source="vehiculo.patente", read_only=True)
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = [
            "id",
            "folio",
            "vehiculo",
            "vehiculo_patente",
            "categoria",
            "categoria_nombre",
            "diagnostico",
            "costo_total",
            "estado",
            "fecha_creacion",
        ]
        read_only_fields = ["fecha_creacion"]

    def validate_costo_total(self, valor):
        if valor <= 0:
            raise serializers.ValidationError("El costo total debe ser mayor a 0.")
        return valor

    def validate(self, attrs):
        # En PUT/PATCH los campos no enviados se toman de la instancia existente.
        instancia = self.instance
        categoria = attrs.get("categoria", instancia.categoria if instancia else None)
        estado = attrs.get(
            "estado",
            instancia.estado if instancia else OrdenTrabajo.Estado.INGRESADA,
        )
        diagnostico = attrs.get("diagnostico", instancia.diagnostico if instancia else "")

        if categoria is not None and not categoria.activa:
            raise serializers.ValidationError(
                {
                    "categoria": (
                        f"La categoría '{categoria.nombre}' está inactiva. "
                        "No se pueden crear ni actualizar órdenes con ella."
                    )
                }
            )

        if estado == OrdenTrabajo.Estado.FINALIZADA and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError(
                {
                    "diagnostico": (
                        "Para finalizar una orden (estado FINALIZADA) el diagnóstico "
                        "debe tener al menos 15 caracteres."
                    )
                }
            )

        return attrs
