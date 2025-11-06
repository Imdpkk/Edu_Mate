from django.db import models

class Recommendation(models.Model):
    name = models.CharField(max_length=100)
    interest = models.CharField(max_length=100)
    hours = models.IntegerField()
    recommended_path = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.interest}"
