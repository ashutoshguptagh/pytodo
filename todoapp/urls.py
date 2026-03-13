from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.loginpage, name='login'),
    path('logout/', views.logoutpage, name='logout'),
    path('delete-task/<str:name>/', views.delete_task, name='delete'),
    path('update-task/<str:name>/', views.update_task, name='update'),
]
