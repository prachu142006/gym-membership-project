from django.db import models

# Create your models here.
from django.db import models
from django.core.validators import MinValueValidator


class Member(models.Model):

    MEMBERSHIP_CHOICES = [
        ('Personal Trainer', 'Personal Trainer'),
        ('Without Trainer', 'Without Trainer'),
        ('Cardio', 'Cardio'),
    ]

    name = models.CharField(max_length=100)

    age = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    city = models.CharField(max_length=100)

    membership_type = models.CharField(
        max_length=30,
        choices=MEMBERSHIP_CHOICES
    )

    def __str__(self):
        return self.name