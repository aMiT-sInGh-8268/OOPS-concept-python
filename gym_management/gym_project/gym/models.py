from django.db import models

class Member(models.Model):

    MEMBERSHIP_CHOICES = [
        ('Cardio', 'Cardio'),
        ('Weight Training', 'Weight Training'),
        ('Yoga', 'Yoga'),
        ('CrossFit', 'CrossFit'),
        ('Zumba', 'Zumba'),
        ('Full Access', 'Full Access'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership_type = models.CharField(
        max_length=50,
        choices=MEMBERSHIP_CHOICES
    )

    def __str__(self):
        return self.name