"""Enrutamiento principal del proyecto rutaSurAPI."""

from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),
    # Autenticación JWT: login y renovación de token de acceso.
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # Recursos del taller (clientes, categorías, vehículos y órdenes).
    path("api/", include("taller.urls")),
]
