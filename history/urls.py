from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('export-csv/', views.export_csv, name='export_csv'),

    # El <int:client_id> captura el número de la URL y lo pasa a la función
    path('client/<str:client_id>/', views.index, name='index'),
]