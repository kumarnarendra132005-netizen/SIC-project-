from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    road = models.CharField(max_length=200)
    condition = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='feedback_images/', blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.road}"
