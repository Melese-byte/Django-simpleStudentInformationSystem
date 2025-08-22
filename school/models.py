from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Student(models.Model):
    DEPARTMENTS = [
        ("CS", "Computer Science"),
        ("EE", "Electrical Engineering"),
        ("ME", "Mechanical Engineering"),
        ("BA", "Business Administration"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50, choices=DEPARTMENTS)
    gpa = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(4.0)]
    )

    def __str__(self):
        return f"{self.name} ({self.department})"


class Course(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    credit_hours = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )

    def __str__(self):
        return f"{self.code} — {self.name}"


class Enrollment(models.Model):
    student = models.ForeignKey(
        "Student", on_delete=models.CASCADE, related_name="enrollments"
    )
    course = models.ForeignKey(
        "Course", on_delete=models.CASCADE, related_name="enrollments"
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")  # no duplicate enrollments

    def __str__(self):
        return f"{self.student} -> {self.course}"
