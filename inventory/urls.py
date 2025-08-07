from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('transaction/new/', views.add_transaction, name='add_transaction'),
    path('transaction/delete/<int:pk>/', views.delete_transaction, name='delete_transaction'),
]
