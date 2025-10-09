from django.shortcuts import render, redirect, get_object_or_404 # <<
from django.http import HttpResponse 
from .models import ToDoItem, Event
# Converts a model instance into a Python dictionary
from django.forms.models import model_to_dict # <<
# built in User model and authentication functions
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# s04
from django.contrib.auth.hashers import make_password
from . forms import LoginForm, AddTaskForm, UpdateTaskForm, RegisterForm, AddEventForm
from django.utils import timezone
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request): 
	# return HttpResponse("Hello from the views.py file")
	todoitem_list = ToDoItem.objects.filter(user_id=request.user.id) # << s04

    # A context dictionary contains data that you want to pass to the template for rendering.
	context = {
		'todoitem_list': todoitem_list,
        'user': request.user  # include user for templates
	}

    # render() - function provided by Django to render a template
	return render(request, "todolist/index.html", context)

def todoitem(request, todoitem_id): # <<
	# %s - place holder 
	todoitem = get_object_or_404(ToDoItem, pk=todoitem_id)
	context = model_to_dict(todoitem)
	# context["user"] = request.user

	return render(request, "todolist/todoitem.html", context)
	# response = "You are viewing the details of %s"
	# return HttpResponse(response % todoitem_id)

# ------------ s04 LOGIN and REGISTER (User CRUD but with HTML form) --------------------

def register(request):

    # Initialize an empty context dictionary for template rendering
    context = {}

    if request.method == 'POST':

        # If the request was a POST, then request.POST, contains the form input values
        # puts the submitted form data into the 'form'

        # Retrieves the form inputs and create an object out of it using RegisterForm class
        form = RegisterForm(request.POST)

        if not form.is_valid():

            form = RegisterForm()

        else:
            # form.cleaned_data comes from the HTML form input values 
            username = form.cleaned_data['username']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']

            duplicates = User.objects.filter(email=email)
            
            if not duplicates and password == confirm_password:
                # is_staff=True -> the user can login in Django admin site
                User.objects.create(username=username, first_name=first_name, last_name=last_name, email=email, password=make_password(password), is_staff=False, is_active=True)
                return redirect("todolist:login")

            else:
                context = {
                    "error": True
                }

    return render(request, "todolist/register.html", context)

def change_password(request):
    is_user_authenticated = False
    user = authenticate(username="johndoe", password="johndoe1")

    print(user)
    if user is not None:
        authenticated_user = User.objects.get(username='johndoe')
        authenticated_user.set_password("john1234")
        # authenticated_user.first_name = "john john john john"
        authenticated_user.save()
        is_user_authenticated = True
    context = {
        "is_user_authenticated": is_user_authenticated
    }

    return render(request, "todolist/change_password.html", context)

def login_view(request):
    # Initialize an empty context dictionary for template rendering
    context = {}

    # Check if the request is a POST (form submission)
    if request.method == 'POST':

        # Bind form data to the LoginForm (with validation)
        form = LoginForm(request.POST)

        # If the form is invalid, reinitialize an empty form
        if form.is_valid() == False:

            form = LoginForm()

        else:
            # Extract validated form data
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            # Attempt to authenticate the user
            user = authenticate(username=username, password=password)
        
            context = {
                "username": username,
                "password": password
            }
            
            # If user credentials are correct
            if user is not None:
                # to save sessionId to cookie
                login(request, user)
                return redirect("todolist:index")
            else:
                # Set error flag to display error in template
                context = {
                    "error": True
                }

    return render(request, "todolist/login.html", context) # << update# << update# << update

def logout_view(request):
	# clear session cookie that is associated with login
    logout(request)
    return redirect("todolist:index") # << s04

# ------------ s04 CRUD TODOLIST --------------------

def add_task(request):
    context = {}
    if request.method == 'POST':
        form = AddTaskForm(request.POST)

        if form.is_valid() == False:
            form = AddTaskForm()

        else:
            task_name = form.cleaned_data['task_name']
            description = form.cleaned_data['description']
            duplicates = ToDoItem.objects.filter(task_name=task_name)

            if not duplicates:
                ToDoItem.objects.create(task_name=task_name, description=description, date_created=timezone.now(), user_id=request.user.id)
                # Redirect to the homepage after successful task creation
                return redirect("todolist:index")
            else:
                # If duplicate exists, pass an error message to the context
                context = {
                    "error": True
                }

    return render(request, "todolist/add_task.html", context)

# View for updating a task
def update_task(request, todoitem_id):

    # Retrieve the ToDoItem using its primary key
    todoitem = ToDoItem.objects.filter(pk=todoitem_id)

    context = {
        "user": request.user,
        "todoitem_id": todoitem_id,
        "task_name": todoitem[0].task_name,
        "description": todoitem[0].description,
        "status": todoitem[0].status
    }

    # Check if the request method is POST
    if request.method == 'POST':

        # Create a form instance with the submitted data
        form = UpdateTaskForm(request.POST)

        if form.is_valid() == False:

            form = UpdateTaskForm()

        else:
             # Extract cleaned/validated data from the form
            task_name = form.cleaned_data['task_name']
            description = form.cleaned_data['description']
            status = form.cleaned_data['status']
            
            if todoitem:
                # If the ToDoItem exists, update its values
                todoitem[0].task_name = task_name
                todoitem[0].description = description
                todoitem[0].status = status
                # todoitem[0].date_created = timezone.now()

                # Save changes to the database
                todoitem[0].save()
                return redirect("todolist:index")

            else:
                # If task was not found, update context to show an error
                context = {
                    "error": True
                }

    return render(request, "todolist/update_task.html", context)

def delete_task(request, todoitem_id):

    # todoitem = ToDoItem.objects.filter(pk=todoitem_id)
    # todoitem[0].delete()

    todoitem = ToDoItem.objects.get(id=todoitem_id)
    todoitem.delete()

    return redirect("todolist:index")


def add_event(request):
    if request.method == 'POST':
        form = AddEventForm(request.POST)

        if form.is_valid():
            event_name = form.cleaned_data['event_name']
            description = form.cleaned_data['description']

            # check for duplicate
            if not Event.objects.filter(event_name=event_name).exists():
                Event.objects.create(
                    event_name=event_name,
                    description=description,
                    date_created=timezone.now(),
                    user=request.user
                )
                return redirect("todolist:index")
            else:
                # event with same name exists
                return render(request, "todolist/add_event.html", {
                    "form": form,
                    "error": "An event with this name already exists."
                })
        else:
            # invalid form, return with errors
            return render(request, "todolist/add_event.html", {"form": form})
    else:
        form = AddEventForm()

    return render(request, "todolist/add_event.html", {"form": form})

def view_event(request, event_id):
    # get the event or return 404 if not found
    event = get_object_or_404(Event, id=event_id, user=request.user)

    context = {
        "event": event
    }
    return render(request, "todolist/view_event.html", context)

