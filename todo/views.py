from django.shortcuts import render,HttpResponse
from django.shortcuts import get_object_or_404,redirect
from django.utils.timezone import now
from django.contrib import messages
# Create your views here.

from .models import Todo

def list_todos(request):

    todos = Todo.active()
    return render(request,'todo.html',{'todos':todos})



def add_todo(request):
    if request.method == "POST":
        print(f"got post request {request.POST}")
        # messages.error(request,"Todo name cant be empty")

        name = request.POST.get('name','').strip()
        if not name:
            messages.error(request,"Todo name cant be empty")
            return redirect('todo_list')


        # save the todo 
        todo = Todo()
        todo.name = name
        todo.save()
         
        # messages.success(request,"Todo ")

    
    return redirect('todo_list')
            
    pass


def toggle_todo(request,id):
    # print(id)
    # first we will check if the todo is present or not in the db
    todo = get_object_or_404(Todo,id=id)
    todo.is_completed = not todo.is_completed
    todo.save()

    return redirect('todo_list')


def delete_todo(request,id):
    todo = get_object_or_404(Todo,id=id)
    todo.deleted_at = now()
    todo.save()
    
    return redirect('todo_list')


