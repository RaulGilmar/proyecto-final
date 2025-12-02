# accounts/urls.py
from django.urls import path
from .views import CustomLoginView, CustomPasswordChangeView, logout_view

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),            # usamos la función logout_view
    path('password_change/', CustomPasswordChangeView.as_view(), name='password_change'),
]
