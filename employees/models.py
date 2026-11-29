from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=100)
    salary = models.PositiveIntegerField()
    joining_date = models.DateField()

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]
