from django.test import TestCase
from django.urls import reverse

from .models import User

DATA = {'username': 'asha', 'email': 'asha@example.com',
        'password1': 'Str0ng-pass-91', 'password2': 'Str0ng-pass-91'}


class AccountTests(TestCase):
    def test_public_pages_load(self):
        for name in ('core:home', 'core:about', 'accounts:login', 'accounts:register'):
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_register_creates_member_even_if_role_is_posted(self):
        response = self.client.post(reverse('accounts:register'), {**DATA, 'role': 'admin'})
        self.assertRedirects(response, reverse('accounts:dashboard'))
        self.assertEqual(User.objects.get().role, User.Role.MEMBER)

    def test_invalid_and_missing_data_rejected(self):
        for data in ({}, {**DATA, 'password2': 'different'}, {**DATA, 'email': 'bad'}):
            self.assertEqual(self.client.post(reverse('accounts:register'), data).status_code, 200)
        self.assertEqual(User.objects.count(), 0)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('accounts:dashboard'))
        self.assertIn(reverse('accounts:login'), response.url)
