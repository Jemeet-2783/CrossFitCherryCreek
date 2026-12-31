from django.db import models


class Program(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='programs/', blank=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.name
