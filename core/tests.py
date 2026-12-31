from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from programs.models import Program
from schedules.models import ClassInfo
from trainers.models import Trainer


class PublicPageTests(TestCase):
    def test_pages_load_empty_and_seeded(self):
        names = ['home', 'about', 'programs', 'classes', 'trainers', 'contact']
        for _ in range(2):
            for name in names:
                self.assertEqual(self.client.get(reverse(f'core:{name}')).status_code, 200)
            call_command('seed_demo', verbosity=0)

    def test_unapproved_content_is_hidden(self):
        Program.objects.create(name='Hidden program', description='x')
        Trainer.objects.create(name='Hidden trainer', introduction='x')
        self.assertNotContains(self.client.get(reverse('core:programs')), 'Hidden program')
        self.assertNotContains(self.client.get(reverse('core:trainers')), 'Hidden trainer')

    def test_reservations_require_login(self):
        response = self.client.get(reverse('reservations:home'))
        self.assertIn(reverse('accounts:login'), response.url)

    def test_zero_length_class_is_rejected(self):
        program = Program.objects.create(name='Test', description='x')
        item = ClassInfo(program=program, days='Mon', start_time='07:00', duration_minutes=0)
        with self.assertRaises(ValidationError):
            item.full_clean()
