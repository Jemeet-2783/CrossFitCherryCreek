from django.core.validators import MinValueValidator
from django.db import models


class ClassInfo(models.Model):
    program = models.ForeignKey('programs.Program', on_delete=models.CASCADE)
    days = models.CharField(max_length=60)
    start_time = models.TimeField()
    duration_minutes = models.PositiveSmallIntegerField(
        default=60, validators=[MinValueValidator(1)])

    class Meta:
        ordering = ['start_time']

    def __str__(self):
        return f'{self.program} ({self.days})'
