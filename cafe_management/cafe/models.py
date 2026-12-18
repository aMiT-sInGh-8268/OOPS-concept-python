from django.db import models


class MenuItem(models.Model):

    CATEGORY_CHOICES = [
        ('Coffee', 'Coffee'),
        ('Tea', 'Tea'),
        ('Snacks', 'Snacks'),
        ('Beverages', 'Beverages'),
        ('Desserts', 'Desserts'),
        ('Meals', 'Meals'),
    ]

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    description = models.TextField(blank=True)

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name