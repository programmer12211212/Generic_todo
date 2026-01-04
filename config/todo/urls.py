from django.urls import path
from .views import TodoListCreateApi, TodoDetailApi

urlpatterns = [
    path("todos/", TodoListCreateApi.as_view(), name="todo-list-create"),
    path("todos/<int:pk>/", TodoDetailApi.as_view(), name="todo-detail"),
]
