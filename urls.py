from django.urls import path
from . import views

app_name = 'rentals'

urlpatterns = [
    path('', views.catalog_view, name='catalog'),
    path('gear/<int:pk>/', views.equipment_detail, name='equipment_detail'),
]