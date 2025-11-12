from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, verbose_name="Téléphone")
    address = models.TextField(blank=True, verbose_name="Adresse")
    city = models.CharField(max_length=100, blank=True, verbose_name="Ville")
    postal_code = models.CharField(max_length=10, blank=True, verbose_name="Code postal")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Date de naissance")

    class Meta:
        db_table = 'accounts_customuser'

    def __str__(self):
        return self.username
