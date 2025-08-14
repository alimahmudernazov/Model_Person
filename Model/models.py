from django.db import models
from django.db.models import ImageField
from django.forms.fields import CharField



# Create your models here.


class Backendchilar(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='media/photos/', blank=True, null=True)
    phone = models.CharField(max_length=110)

    def __str__(self):
        return self.first_name


