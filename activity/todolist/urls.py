from django.urls import path
from . import views # . means same folder (current folder)

app_name = 'todolist' # << s04

urlpatterns = [
# /todolist/login

		  # file.function
	path("", views.index, name="index"),
	path("<int:todoitem_id>/", views.todoitem, name="viewtodoitem"), # <<

	# s03
	# /todolist/register
	path('register', views.register, name="register"),
    path('change_password', views.change_password, name="change_password"),
    path('login', views.login_view, name="login"),
    path('logout', views.logout_view, name="logout"),

    #s04 CRUD TODOLIST
    path('add_task', views.add_task, name="add_task"),
    path('add_event', views.add_event, name="add_event"),
    path('<int:todoitem_id>/edit', views.update_task, name='update_task'),
    path('<int:todoitem_id>/delete', views.delete_task, name='delete_task'),
    path("todolist/event/<int:event_id>/", views.view_event, name="view_event"),
    path("event/<int:event_id>/", views.view_event, name="view_event"),
]