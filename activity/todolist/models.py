from django.db import models
from django.contrib.auth.models import User # << s04

class ToDoItem(models.Model):
	task_name = models.CharField(max_length=50)
	description = models.CharField(max_length=200)
	# description = models.CharField(max_length=200, blank=True, null=True)
	status = models.CharField(max_length=50, default ="pending")
	# 'date created' is a human-readable label shown in admin or forms
	date_created = models.DateTimeField("date created")

	user = models.ForeignKey(User, on_delete=models.CASCADE, default="") # << s04

class Event(models.Model):
    event_name = models.CharField(max_length=200)
    description = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.event_name