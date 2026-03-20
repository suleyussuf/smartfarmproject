from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('livestock/', views.livestock_list, name='livestock_list'),
    path('livestock/add/', views.add_livestock, name='add_livestock'),
    path('livestock/edit/<int:pk>/', views.edit_livestock, name='edit_livestock'),
    path('livestock/delete/<int:pk>/', views.delete_livestock, name='delete_livestock'),

    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    path('crops/', views.crop_list, name='crop_list'),
    path('crops/add/', views.add_crop, name='add_crop'),
    path('crops/edit/<int:pk>/', views.edit_crop, name='edit_crop'),
    path('crops/delete/<int:pk>/', views.delete_crop, name='delete_crop'),


    path('workers/', views.worker_list, name='worker_list'),
    path('workers/add/', views.add_worker, name='add_worker'),
    path('workers/edit/<int:pk>/', views.edit_worker, name='edit_worker'),
    path('workers/delete/<int:pk>/', views.delete_worker, name='delete_worker'),



]