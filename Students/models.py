from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    dept = models.CharField(max_length=50)
    email = models.EmailField(null=True)
    fee = models.IntegerField(null=True,default=0)

    def __str__(self):
        return self.name
