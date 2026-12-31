from django.db import models


class Trainer(models.Model):
    name = models.CharField(max_length=80)
    introduction = models.TextField()
    photo = models.ImageField(upload_to='trainers/', blank=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.name
