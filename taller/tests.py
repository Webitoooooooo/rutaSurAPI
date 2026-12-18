from django.contrib.auth.models import Group, User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo
from .permisos import ADMINISTRADOR, CLIENTE, TECNICO


class BaseAPITest(APITestCase):
    """Crea un usuario por rol y datos mínimos. Usa autenticación JWT real."""

    @classmethod
    def setUpTestData(cls):
        for nombre in (ADMINISTRADOR, TECNICO, CLIENTE):
            Group.objects.get_or_create(name=nombre)

        cls.cliente = Cliente.objects.create(
            rut="12345678-5", nombre="Camila Rojas", correo="camila@ejemplo.cl", telefono="+56 9 1111 2222"
        )
        cls.otro_cliente = Cliente.objects.create(
            rut="76123456-0", nombre="Transportes Maule", correo="contacto@maule.cl", telefono="+56 71 333 4444"
        )
        cls.activa = CategoriaServicio.objects.create(nombre="Frenos", descripcion="Revisión de frenos", activa=True)
        cls.inactiva = CategoriaServicio.objects.create(nombre="Diagnóstico", descripcion="Fuera de servicio", activa=False)
        cls.vehiculo = Vehiculo.objects.create(patente="BCDF12", marca="Toyota", modelo="Hilux", anio=2019, propietario=cls.cliente)
        cls.vehiculo_ajeno = Vehiculo.objects.create(patente="GHTR78", marca="Hyundai", modelo="H-1", anio=2018, propietario=cls.otro_cliente)
        cls.orden = OrdenTrabajo.objects.create(
            folio="OT-TEST-001", vehiculo=cls.vehiculo, categoria=cls.activa,
            diagnostico="Pastillas delanteras desgastadas al 80 %.", costo_total="85000.00",
        )

        cls.admin = cls._crear_usuario("admin_test", ADMINISTRADOR)
        cls.tecnico = cls._crear_usuario("tecnico_test", TECNICO)
        cls.cliente_user = cls._crear_usuario("cliente_test", CLIENTE, email=cls.cliente.correo)

    @classmethod
    def _crear_usuario(cls, username, rol, email=""):
        usuario = User.objects.create_user(username=username, password="ClaveSegura#2026", email=email)
        usuario.groups.add(Group.objects.get(name=rol))
        return usuario

    def autenticar(self, usuario):
        respuesta = self.client.post(
            "/api/token/", {"username": usuario.username, "password": "ClaveSegura#2026"}, format="json"
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {respuesta.json()['access']}")


class ValidacionesClienteTest(BaseAPITest):
    def setUp(self):
        self.autenticar(self.admin)

    def test_rut_con_puntos_se_normaliza_antes_de_guardar(self):
        respuesta = self.client.post("/api/clientes/", {
            "rut": "21.456.782-2", "nombre": "Ana Pérez", "correo": "ana@ejemplo.cl", "telefono": "+56 9 5555 6666",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(respuesta.json()["rut"], "21456782-2")

    def test_rut_sin_guion_verificador_es_400(self):
        respuesta = self.client.post("/api/clientes/", {
            "rut": "214567822", "nombre": "Ana", "correo": "ana2@ejemplo.cl", "telefono": "1",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("rut", respuesta.json())

    def test_rut_con_espacios_es_400(self):
        respuesta = self.client.post("/api/clientes/", {
            "rut": "21456782 -2", "nombre": "Ana", "correo": "ana3@ejemplo.cl", "telefono": "1",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_rut_duplicado_escrito_con_puntos_es_400(self):
        respuesta = self.client.post("/api/clientes/", {
            "rut": "12.345.678-5", "nombre": "Duplicada", "correo": "dup@ejemplo.cl", "telefono": "1",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_correo_duplicado_es_400(self):
        respuesta = self.client.post("/api/clientes/", {
            "rut": "21456782-2", "nombre": "Otra", "correo": "camila@ejemplo.cl", "telefono": "1",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)


class ValidacionesVehiculoTest(BaseAPITest):
    def setUp(self):
        self.autenticar(self.admin)

    def _payload(self, **cambios):
        datos = {"patente": "PRBA12", "marca": "Toyota", "modelo": "Yaris", "anio": 2020, "propietario": self.cliente.id}
        datos.update(cambios)
        return datos

    def test_patente_se_normaliza_a_mayusculas(self):
        respuesta = self.client.post("/api/vehiculos/", self._payload(patente="prba-12"), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(respuesta.json()["patente"], "PRBA12")

    def test_patente_con_menos_de_seis_caracteres_es_400(self):
        respuesta = self.client.post("/api/vehiculos/", self._payload(patente="AB12"), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_anio_fuera_de_rango_es_400(self):
        for anio in (1959, 2028):
            respuesta = self.client.post("/api/vehiculos/", self._payload(anio=anio), format="json")
            self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST, anio)

    def test_anio_en_los_limites_es_valido(self):
        respuesta = self.client.post("/api/vehiculos/", self._payload(patente="LIMI10", anio=2027), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)

    def test_get_incluye_nombre_del_propietario(self):
        respuesta = self.client.get(f"/api/vehiculos/{self.vehiculo.id}/")
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.json()["propietario_nombre"], "Camila Rojas")


class ValidacionesOrdenTest(BaseAPITest):
    def setUp(self):
        self.autenticar(self.admin)

    def _payload(self, **cambios):
        datos = {
            "folio": "OT-NUEVA-1", "vehiculo": self.vehiculo.id, "categoria": self.activa.id,
            "diagnostico": "Diagnóstico de prueba suficientemente largo.", "costo_total": "1000.00",
        }
        datos.update(cambios)
        return datos

    def test_costo_cero_es_400(self):
        respuesta = self.client.post("/api/ordenes/", self._payload(costo_total="0"), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_categoria_inactiva_al_crear_es_400_con_mensaje(self):
        respuesta = self.client.post("/api/ordenes/", self._payload(categoria=self.inactiva.id), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("inactiva", respuesta.json()["categoria"][0])

    def test_categoria_inactiva_al_actualizar_es_400(self):
        respuesta = self.client.patch(f"/api/ordenes/{self.orden.id}/", {"categoria": self.inactiva.id}, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_finalizada_con_diagnostico_corto_es_400(self):
        respuesta = self.client.post("/api/ordenes/", self._payload(estado="FINALIZADA", diagnostico="Listo"), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_finalizada_con_diagnostico_de_15_caracteres_es_valida(self):
        respuesta = self.client.post(
            "/api/ordenes/", self._payload(estado="FINALIZADA", diagnostico="x" * 15), format="json"
        )
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)

    def test_patch_a_finalizada_con_diagnostico_corto_es_400(self):
        respuesta = self.client.patch(f"/api/ordenes/{self.orden.id}/", {"estado": "FINALIZADA", "diagnostico": "Corto"}, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_estado_fuera_de_lista_es_400(self):
        respuesta = self.client.post("/api/ordenes/", self._payload(estado="CERRADA"), format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_incluye_patente_y_nombre_de_categoria(self):
        respuesta = self.client.get(f"/api/ordenes/{self.orden.id}/")
        datos = respuesta.json()
        self.assertEqual(datos["vehiculo_patente"], "BCDF12")
        self.assertEqual(datos["categoria_nombre"], "Frenos")


class CategoriasYBorradoTest(BaseAPITest):
    def setUp(self):
        self.autenticar(self.admin)

    def test_filtro_activa_true_devuelve_solo_activas(self):
        respuesta = self.client.get("/api/categorias/?activa=true")
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertTrue(all(item["activa"] for item in respuesta.json()))

    def test_filtro_activa_invalido_es_400(self):
        respuesta = self.client.get("/api/categorias/?activa=quizas")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_eliminar_categoria_con_ordenes_es_409(self):
        respuesta = self.client.delete(f"/api/categorias/{self.activa.id}/")
        self.assertEqual(respuesta.status_code, status.HTTP_409_CONFLICT)
        self.assertTrue(CategoriaServicio.objects.filter(pk=self.activa.id).exists())

    def test_eliminar_cliente_con_vehiculos_ordenados_es_409(self):
        respuesta = self.client.delete(f"/api/clientes/{self.cliente.id}/")
        self.assertEqual(respuesta.status_code, status.HTTP_409_CONFLICT)
        self.assertTrue(Cliente.objects.filter(pk=self.cliente.id).exists())

    def test_id_inexistente_es_404(self):
        self.assertEqual(self.client.get("/api/clientes/999999/").status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(self.client.delete("/api/vehiculos/999999/").status_code, status.HTTP_404_NOT_FOUND)


class RolesTest(BaseAPITest):
    def test_tecnico_no_puede_eliminar_clientes(self):
        self.autenticar(self.tecnico)
        respuesta = self.client.delete(f"/api/clientes/{self.otro_cliente.id}/")
        self.assertEqual(respuesta.status_code, status.HTTP_403_FORBIDDEN)

    def test_tecnico_puede_registrar_orden(self):
        self.autenticar(self.tecnico)
        respuesta = self.client.post("/api/ordenes/", {
            "folio": "OT-TEC-1", "vehiculo": self.vehiculo.id, "categoria": self.activa.id,
            "diagnostico": "Revisión realizada por el técnico en taller.", "costo_total": "5000",
        }, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)

    def test_cliente_no_puede_listar_clientes(self):
        self.autenticar(self.cliente_user)
        self.assertEqual(self.client.get("/api/clientes/").status_code, status.HTTP_403_FORBIDDEN)

    def test_cliente_solo_ve_sus_vehiculos_y_ordenes(self):
        self.autenticar(self.cliente_user)
        vehiculos = self.client.get("/api/vehiculos/").json()
        ordenes = self.client.get("/api/ordenes/").json()
        self.assertEqual([v["patente"] for v in vehiculos], ["BCDF12"])
        self.assertEqual([o["folio"] for o in ordenes], ["OT-TEST-001"])

    def test_cliente_no_ve_registro_ajeno_aunque_conozca_el_id(self):
        self.autenticar(self.cliente_user)
        respuesta = self.client.get(f"/api/vehiculos/{self.vehiculo_ajeno.id}/")
        self.assertEqual(respuesta.status_code, status.HTTP_404_NOT_FOUND)

    def test_sin_token_es_401_y_respuesta_json(self):
        respuesta = self.client.get("/api/clientes/")
        self.assertEqual(respuesta.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("application/json", respuesta["Content-Type"])
