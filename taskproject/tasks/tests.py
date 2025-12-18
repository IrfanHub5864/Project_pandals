from django.test import TestCase, Client
from .models import Task
import json

class TaskTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_add_task(self):
        response = self.client.post("/tasks/", json.dumps({"title": "Buy milk"}), content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)

    def test_get_tasks(self):
        Task.objects.create(title="Read book")
        response = self.client.get("/tasks/")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertTrue(len(data) > 0)

    def test_mark_done(self):
        task = Task.objects.create(title="Jogging")
        response = self.client.put(f"/tasks/{task.id}/", content_type="application/json")
        self.assertEqual(response.status_code, 200)
        task.refresh_from_db()
        self.assertTrue(task.done)

    def test_delete_task(self):
        task = Task.objects.create(title="Meditate")
        response = self.client.delete(f"/tasks/{task.id}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Task.objects.count(), 0)
