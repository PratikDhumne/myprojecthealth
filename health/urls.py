from django.urls import path
from . import views

urlpatterns = [
    path('', views.submit_form, name='submit_form'),
    path('records/', views.view_records, name='view_records'),
]
