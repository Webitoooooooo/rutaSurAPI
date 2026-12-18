from django.db import models


class Cliente(models.Model):
    """Propietario de uno o más vehículos."""

    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


class CategoriaServicio(models.Model):
    """Catálogo de servicios que ofrece el taller."""

    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    activa = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Vehiculo(models.Model):
    """Vehículo registrado, vinculado a un cliente propietario."""

    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.IntegerField()
    propietario = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name="vehiculos",
    )

    def __str__(self):
        return f"{self.patente} - {self.marca} {self.modelo}"


class OrdenTrabajo(models.Model):
    """Orden de trabajo asociada a un vehículo y a una categoría de servicio."""

    class Estado(models.TextChoices):
        INGRESADA = "INGRESADA", "Ingresada"
        EN_REPARACION = "EN_REPARACION", "En reparación"
        FINALIZADA = "FINALIZADA", "Finalizada"

    folio = models.CharField(max_length=20, unique=True)
    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.PROTECT,
        related_name="ordenes",
    )
    categoria = models.ForeignKey(
        CategoriaServicio,
        on_delete=models.PROTECT,
        related_name="ordenes",
    )
    diagnostico = models.TextField()
    costo_total = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.INGRESADA,
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.folio} ({self.estado})"
