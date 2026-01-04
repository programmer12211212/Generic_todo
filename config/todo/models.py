from django.db import models


class Todo(models.Model):
    PRIORITY_CHOICES = ((1, "past"),(2, "orta"),(3, "yuqori"),)
    title = models.CharField(max_length=130)
    description = models.TextField(blank=True, null=True)
    priority = models.IntegerField(choices=PRIORITY_CHOICES)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.title
