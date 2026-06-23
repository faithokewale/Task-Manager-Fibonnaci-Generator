from django.urls import path
from . import views

urlpatterns = [
    path('fibonacci/', views.fibonacci_view, name='fibonacci'),
    path('todo/', views.todo_list_view, name='todo_list'),
    path('todo/toggle/<int:task_id>/', views.toggle_task_view, name='toggle_task'),
    path('todo/delete/<int:task_id>/', views.delete_task_view, name='delete_task'),
    path('todo/edit/<int:task_id>/', views.edit_task_view, name='edit_task'),
]