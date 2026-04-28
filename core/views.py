from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from .models import Todo, User


def create_todo(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'L')
        username = request.POST.get('username')
        
        try:
            user = User.objects.get(username=username)
            Todo.objects.create(
                title=title,
                description=description,
                priority=priority,
                user=user
            )
            return redirect('core:get_todos')
        except User.DoesNotExist:
            return HttpResponse("User not found", status=404)
    
    users = User.objects.all()
    return render(request, 'create_todo.html', {'users': users})


def get_todos(request):
    todos = Todo.objects.all()
    newtodos = []
    for todo in todos:
        newtodos.append(
            {
                "id": todo.id,
                "title": todo.title,
                "description": todo.description,
                "user": todo.user.username,
            }
        )
    print(newtodos)
    return render(request, "index.html", {"todo_lists": newtodos})


def get_todo_by_id(request, todo_id):
    find_todo = Todo.objects.get(pk=todo_id)
    if not find_todo:
        return HttpResponse("Todo not found", status=404)
    return render(request, "detail.html", {"todo": find_todo})


def update_todo(request):
    return HttpResponse("Update a todo")


def delete_todo(request, todo_id):
    try:
        todo = Todo.objects.get(pk=todo_id)
        todo.delete()
        return redirect('core:get_todos')
    except Todo.DoesNotExist:
        return HttpResponse("Todo not found", status=404)
