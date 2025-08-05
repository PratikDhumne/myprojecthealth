from django.db import models

# Create your models here.
from django.db import models

class HealthRecord(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField()
    weight = models.FloatField()
    height = models.FloatField()

    def __str__(self):
        return self.name
