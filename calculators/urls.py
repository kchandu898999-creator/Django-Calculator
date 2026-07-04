from django.urls import path
from . import views

app_name = 'calculators'

urlpatterns = [
    path('basic/', views.basic_calculator, name='basic'),
    path('<slug:calc_slug>/', views.calculator_view, name='detail'),
]
