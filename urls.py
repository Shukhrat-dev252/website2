from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('info/', views.info, name='my_info'),
    # Добавь это в список urlpatterns
    path('contact/', views.contact, name='contact_page'),
    # Передаем ID студента в URL как целое число <int:id>
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
]