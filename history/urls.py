from django.urls import path
from . import views

app_name = 'history'

urlpatterns = [
    path('', views.history_list, name='list'),
    path('save/', views.save_calculation, name='save'),
    path('toggle-favorite/<int:pk>/', views.toggle_favorite, name='toggle_favorite'),
    path('delete/<int:pk>/', views.delete_calculation, name='delete'),
    path('clear/', views.clear_history, name='clear'),
]
