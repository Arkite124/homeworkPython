import mongoengine.base
from mongoengine import Document
from django.db import models
from pymongo import collection

# Create your models here.

class Employee(models.Model):
    name = models.CharField("이름", max_length=100)
    age = models.PositiveIntegerField("나이")              # 음수 방지
    job = models.CharField("직무", max_length=100)
    language = models.CharField("언어", max_length=100)
    pay = models.PositiveIntegerField("급여")              # 음수 방지

    class Meta:
        db_table = "employees"
        ordering = ["-id"]

    def __str__(self):
        return f"{self.name} ({self.job}, {self.language})"