"""
Tests for registration, login, logout and profile.
Run with:  python manage.py test accounts
"""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from heritage.models import Festival, Review, State, Suggestion

User = get_user_model()
PASSWORD = 'Heritage@2026x'


class AccountTests(TestCase):

    def register(self, **overrides):
        data = {'full_name': 'Priya Sharma', 'username': 'priya', 'email': 'priya@example.com',
                'password1': PASSWORD, 'password2': PASSWORD}
        data.update(overrides)
        return self.client.post(reverse('register'), data)

    def test_register_creates_user_and_logs_in(self):
        response = self.register()
        self.assertRedirects(response, reverse('profile'))
        user = User.objects.get(username='priya')
        self.assertEqual(user.first_name, 'Priya')
        self.assertEqual(user.last_name, 'Sharma')
        self.assertNotEqual(user.password, PASSWORD)            # stored as a secure hash
        self.assertTrue(user.check_password(PASSWORD))
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_duplicate_username_and_email_rejected(self):
        self.register()
        self.client.post(reverse('logout'))
        response = self.register(username='PRIYA', email='other@example.com')
        self.assertContains(response, 'already taken')
        response = self.register(username='priya2', email='Priya@Example.com')
        self.assertContains(response, 'already exists')
        self.assertEqual(User.objects.count(), 1)

    def test_password_mismatch_and_bad_name(self):
        response = self.register(password2='Different@2026x', full_name='A1')
        self.assertEqual(User.objects.count(), 0)
        self.assertContains(response, 'Name should not contain numbers')

    def test_login_with_username_or_email(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD, first_name='Ravi')
        response = self.client.post(reverse('login'), {'username': 'ravi', 'password': PASSWORD})
        self.assertRedirects(response, reverse('profile'))
        self.client.post(reverse('logout'))
        response = self.client.post(reverse('login'), {'username': 'RAVI@example.com', 'password': PASSWORD})
        self.assertRedirects(response, reverse('profile'))

    def test_wrong_password(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD)
        response = self.client.post(reverse('login'), {'username': 'ravi', 'password': 'wrong-password'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Incorrect username/email or password')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_logout_requires_post(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD)
        self.client.login(username='ravi', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)
        response = self.client.post(reverse('logout'))
        self.assertRedirects(response, reverse('home'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_profile_pages_need_login(self):
        for name in ['profile', 'profile_edit', 'password_change']:
            response = self.client.get(reverse(name))
            self.assertRedirects(response, f"{reverse('login')}?next={reverse(name)}")

    def test_navbar_shows_user_name(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD, first_name='Ravi')
        self.client.login(username='ravi', password=PASSWORD)
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Ravi')
        self.assertContains(response, 'My Profile')
        self.assertNotContains(response, '>Register</a>')

    def test_edit_profile(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD)
        User.objects.create_user('meena', 'meena@example.com', PASSWORD)
        self.client.login(username='ravi', password=PASSWORD)
        response = self.client.post(reverse('profile_edit'), {'full_name': 'Meena Iyer', 'email': 'meena@example.com'})
        self.assertContains(response, 'Another account already uses this email')
        self.client.post(reverse('profile_edit'), {'full_name': 'Ravi Kumar', 'email': 'ravi.k@example.com'})
        user = User.objects.get(username='ravi')
        self.assertEqual((user.first_name, user.last_name, user.email), ('Ravi', 'Kumar', 'ravi.k@example.com'))

    def test_password_change_keeps_user_logged_in(self):
        User.objects.create_user('ravi', 'ravi@example.com', PASSWORD)
        self.client.login(username='ravi', password=PASSWORD)
        new = 'NewHeritage@2027y'
        response = self.client.post(reverse('password_change'),
                                    {'old_password': PASSWORD, 'new_password1': new, 'new_password2': new})
        self.assertRedirects(response, reverse('profile'))
        self.assertTrue(User.objects.get(username='ravi').check_password(new))
        self.assertEqual(self.client.get(reverse('profile')).status_code, 200)

    def test_reviews_and_suggestions_linked_to_user(self):
        user = User.objects.create_user('ravi', 'ravi@example.com', PASSWORD, first_name='Ravi')
        self.client.login(username='ravi', password=PASSWORD)
        state = State.objects.create(name='Kerala', description='d', famous_food='f', famous_festivals='f', traditions='t')
        festival = Festival.objects.create(name='Onam', state=state, region='Kerala', description='d', cultural_significance='s')
        self.client.post(festival.get_absolute_url(), {'name': 'Ravi', 'rating': 5, 'comment': 'Wonderful harvest festival.'})
        self.client.post(reverse('contact'), {'name': 'Ravi', 'email': 'ravi@example.com',
                                              'subject': 'Folk songs', 'message': 'Record village folk songs.'})
        self.assertEqual(Review.objects.get().user, user)
        self.assertEqual(Suggestion.objects.get().user, user)
        response = self.client.get(reverse('profile'))
        self.assertContains(response, 'Waiting for admin approval')
        self.assertContains(response, 'Folk songs')
