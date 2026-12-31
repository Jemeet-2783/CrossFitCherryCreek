from datetime import time

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from programs.models import Program
from schedules.models import ClassInfo
from trainers.models import Trainer

PROGRAMS = [
    ('Foundations', 'foundations', 'Mon, Wed', time(7),
     'A beginner course covering squats, presses, pulls and safe lifting technique. '
     'Coaches scale every movement to your level.'),
    ('CrossFit WOD', 'wod', 'Mon–Fri', time(18),
     'The coached workout of the day, mixing strength, gymnastics and conditioning '
     'in a one-hour group class.'),
    ('Mobility', 'mobility', 'Saturday', time(9),
     'Guided stretching and movement drills that improve range of motion and recovery.'),
]
TRAINERS = [
    ('Alex (example coach)', 'coach-strength',
     'Leads Foundations and strength classes, with a focus on good technique.'),
    ('Sam (example coach)', 'coach-mobility',
     'Leads mobility sessions and helps members train around tight joints.'),
]


def attach(obj, field, name):
    """Give a record its default illustration unless a picture was already uploaded."""
    current = getattr(obj, field)
    if not current or not current.storage.exists(current.name):
        with open(settings.BASE_DIR / 'static' / 'images' / f'{name}.svg', 'rb') as f:
            current.save(f'{name}.svg', File(f))


class Command(BaseCommand):
    help = 'Adds demonstration programs, classes and trainers. Safe to run twice.'

    def handle(self, *args, **options):
        # Remove the placeholder trainers from the earlier version
        Trainer.objects.filter(name__startswith='Sample Coach').delete()
        for name, image, days, start, description in PROGRAMS:
            program, _ = Program.objects.update_or_create(
                name=name, defaults={'description': description, 'is_approved': True})
            attach(program, 'image', image)
            ClassInfo.objects.get_or_create(program=program, days=days, start_time=start)
        for name, image, intro in TRAINERS:
            trainer, _ = Trainer.objects.get_or_create(
                name=name, defaults={'introduction': intro, 'is_approved': True})
            attach(trainer, 'photo', image)
        self.stdout.write('Demo content added.')
