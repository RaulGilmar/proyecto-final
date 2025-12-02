from django.contrib import admin
from django.urls import path, include
from academics.views import HomeView   # <-- Asegúrate de importar esto

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home principal
    path('', HomeView.as_view(), name='home'),

    # Apps
    path('accounts/', include('accounts.urls')),
    path('academics/', include('academics.urls')),
]
