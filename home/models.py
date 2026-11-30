
from django.db import models


class Contact(models.Model):

    CATEGORY_CHOICES = [
        ('Favourite', 'Favourite'),
        ('Personal', 'Personal'),
        ('Professional', 'Professional'),
    ]

    name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)

    date_of_birth = models.DateField()

    email = models.EmailField()
    phone = models.CharField(max_length=20)

    company = models.CharField(max_length=150, blank=True)
    company_mail = models.EmailField(blank=True)

    flag_tag = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='Personal'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def full_name(self):
        return " ".join(
            part for part in [
                self.name,
                self.middle_name,
                self.last_name
            ] if part
        )

    def __str__(self):
        return self.full_name
