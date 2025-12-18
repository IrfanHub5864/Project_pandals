from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from .models import Task
import json

@csrf_exempt
def task_list(request):
    if request.method == "GET":
        tasks = list(Task.objects.values())
        return JsonResponse(tasks, safe=False)

    elif request.method == "POST":
        data = json.loads(request.body)
        if "title" not in data:
            return JsonResponse({"error": "Title required"}, status=400)
        task = Task.objects.create(title=data["title"])
        return JsonResponse({"id": task.id, "title": task.title, "done": task.done}, status=201)

@csrf_exempt
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == "PUT":
        task.done = True
        task.save()
        return JsonResponse({"id": task.id, "title": task.title, "done": task.done})

    elif request.method == "DELETE":
        task.delete()
        return JsonResponse({"message": "Task deleted"}, status=200)
