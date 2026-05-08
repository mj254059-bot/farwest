
from django.contrib import admin
from django.urls import path
from todo_app import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("",views.todo_list),
    path("todo-delete/<int:pk>/",views.todo_delete),
    path("todo-create/",views.todo_create),
    path("todo-update/<int:pk>/", views.todo_update),
]
