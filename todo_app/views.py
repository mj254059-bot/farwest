from django.shortcuts import render
from todo_app.models import Todo
from django.http import HttpResponseRedirect

def todo_list(request):
    todos=Todo.objects.all()
    return render(request, "todo_list.html", {"todos":todos})
def todo_delete(request,pk):
    todo= Todo.objects.get(pk=pk)
    todo.delete()
    return HttpResponseRedirect("/")
def todo_create(request):
    if request.method=="GET":
        return render(request,"todo_create.html")
    else:
        data=request.POST["title"]
        Todo.objects.create(title=data)
        return HttpResponseRedirect("/")
    
def todo_update(request,pk):
    todo=Todo.objects.get(pk=pk)
    if request.method =="GET":
        return render(request, "todo_update.html",{"todo":todo})
    else:
        todo.title=request.POST["title"]
        todo.save()
        return HttpResponseRedirect("/")   
    