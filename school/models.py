from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Group(models.Model):
    name = models.CharField(max_length=50)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teaching_groups')

    def __str__(self):
        return self.name


class Grade(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='grades')
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.subject.name}:{self.score}"