"""
Automated tests for Bharat Heritage Hub.
Run them with:   python manage.py test heritage
"""
from django.db import IntegrityError, transaction
from django.test import Client, TestCase
from django.urls import reverse

from .models import (
    CulturalItem, Festival, Food, Monument, QuizQuestion, Review, State, Suggestion,
)


class HeritageSiteTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.state = State.objects.create(
            name='Kerala', capital='Thiruvananthapuram', region='South',
            description="God's Own Country", famous_food='Appam, Sadya',
            famous_festivals='Onam, Vishu', traditions='Kathakali, Kalaripayattu',
        )
        cls.festival = Festival.objects.create(
            name='Onam', state=cls.state, region='Kerala', month='August',
            description='Harvest festival', cultural_significance='King Mahabali',
        )
        cls.item = CulturalItem.objects.create(name='Kathakali', category='Dance', state=cls.state, description='Dance-drama')
        cls.food = Food.objects.create(name='Appam', state=cls.state, description='Rice pancake')
        cls.monument = Monument.objects.create(name='Hampi', location='Karnataka', description='Ruins', is_unesco_site=True)
        Monument.objects.create(name='India Gate', location='New Delhi', description='War memorial')
        for i in range(6):
            QuizQuestion.objects.create(
                question=f'Question {i}?', category='States',
                option_a='a', option_b='b', option_c='c', option_d='d', correct_option='A',
            )

    # ---------- pages ----------
    def test_list_pages_load(self):
        for name in ['home', 'about', 'india_map', 'state_list', 'festival_list', 'art_list',
                     'food_list', 'monument_list', 'contact', 'search', 'quiz']:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200, msg=name)

    def test_detail_pages_load(self):
        self.assertContains(self.client.get(self.state.get_absolute_url()), 'Kerala')
        self.assertContains(self.client.get(self.festival.get_absolute_url()), 'Onam')
        self.assertContains(self.client.get(self.monument.get_absolute_url()), 'Hampi')
        self.assertContains(self.client.get(self.item.get_absolute_url()), 'Kathakali')
        self.assertContains(self.client.get(self.food.get_absolute_url()), 'Appam')

    def test_invalid_id_returns_404(self):
        for name in ['state_detail', 'festival_detail', 'monument_detail', 'culture_detail', 'food_detail']:
            self.assertEqual(self.client.get(reverse(name, args=[999])).status_code, 404, msg=name)

    def test_view_counter_increases(self):
        self.client.get(self.monument.get_absolute_url())
        self.client.get(self.monument.get_absolute_url())
        self.monument.refresh_from_db()
        self.assertEqual(self.monument.views, 2)

    def test_search_and_filters(self):
        self.assertContains(self.client.get(reverse('search'), {'q': 'kathak'}), 'Kathakali')
        self.assertContains(self.client.get(reverse('festival_list'), {'q': 'Kerala'}), 'Onam')
        response = self.client.get(reverse('monument_list'), {'unesco': '1'})
        self.assertContains(response, 'Hampi')
        self.assertNotContains(response, 'India Gate')

    def test_pagination(self):
        for i in range(10):
            State.objects.create(name=f'Test State {i}', description='d', famous_food='f',
                                 famous_festivals='f', traditions='t')
        response = self.client.get(reverse('state_list'))
        self.assertEqual(len(response.context['page_obj']), 9)      # 9 per page
        response = self.client.get(reverse('state_list'), {'page': 2})
        self.assertEqual(response.context['page_obj'].number, 2)

    # ---------- suggestions ----------
    def test_valid_suggestion_is_saved(self):
        response = self.client.post(reverse('contact'), {
            'name': 'Asha', 'email': 'asha@example.com',
            'subject': 'Folk songs', 'message': 'Please record village folk songs.',
        }, follow=True)
        self.assertRedirects(response, reverse('contact'))
        self.assertEqual(Suggestion.objects.count(), 1)
        self.assertContains(response, 'Thank you, Asha')

    def test_invalid_suggestion_shows_errors(self):
        response = self.client.post(reverse('contact'), {
            'name': 'A', 'email': 'not-an-email', 'subject': '', 'message': 'short',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Suggestion.objects.count(), 0)
        self.assertContains(response, 'Please correct the errors')

    # ---------- reviews ----------
    def test_review_needs_approval(self):
        url = self.festival.get_absolute_url()
        response = self.client.post(url, {'name': 'Ravi', 'rating': 5, 'comment': 'A wonderful harvest festival.'}, follow=True)
        self.assertRedirects(response, url)
        review = Review.objects.get()
        self.assertEqual(review.festival, self.festival)
        self.assertNotContains(response, 'A wonderful harvest festival.')   # hidden until approved
        review.is_approved = True
        review.save()
        self.assertContains(self.client.get(url), 'A wonderful harvest festival.')

    def test_invalid_review_rejected(self):
        self.client.post(self.monument.get_absolute_url(), {'name': 'R', 'rating': 9, 'comment': 'bad'})
        self.assertEqual(Review.objects.count(), 0)

    def test_review_constraint(self):
        # A review linked to neither a festival nor a monument breaks the CHECK constraint
        with self.assertRaises(IntegrityError), transaction.atomic():
            Review.objects.create(name='X', rating=3, comment='No item linked here')

    # ---------- quiz ----------
    def test_quiz_flow(self):
        self.client.get(reverse('quiz'))
        ids = self.client.session['quiz_ids']
        self.assertEqual(len(ids), 5)
        answers = {f'q_{pk}': 'A' for pk in ids}                 # all correct
        response = self.client.post(reverse('quiz'), answers, follow=True)
        self.assertRedirects(response, reverse('quiz_result'))
        self.assertEqual(response.context['score'], 5)

    def test_quiz_requires_all_answers(self):
        self.client.get(reverse('quiz'))
        response = self.client.post(reverse('quiz'), {})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please answer all the questions')

    def test_quiz_result_without_quiz_redirects(self):
        response = self.client.get(reverse('quiz_result'))
        self.assertRedirects(response, reverse('quiz'))


class MapAndChatbotTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.kerala = State.objects.create(
            name='Kerala', state_type='State', capital='Thiruvananthapuram', region='South',
            description="God's Own Country", famous_food='Appam, Sadya', famous_festivals='Onam, Vishu',
            traditions='Kathakali', dance_forms='Kathakali, Mohiniyattam', art_forms='Mural painting',
            attractions='Munnar, Alappuzha Backwaters', history='Home of the Chera dynasty.',
        )
        Festival.objects.create(name='Onam', state=cls.kerala, region='Kerala', month='August',
                                description='Harvest festival', cultural_significance='King Mahabali')
        Monument.objects.create(name='Red Fort', location='Old Delhi, Delhi', description='Mughal fort',
                                built_by='Shah Jahan', period='1639 - 1648', is_unesco_site=True)

    def test_slug_is_created_automatically(self):
        self.assertEqual(self.kerala.slug, 'kerala')

    def test_state_api_returns_database_data(self):
        response = self.client.get(reverse('state_api', args=['kerala']))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['name'], 'Kerala')
        self.assertEqual(data['capital'], 'Thiruvananthapuram')
        self.assertEqual(data['festivals'], ['Onam', 'Vishu'])
        self.assertEqual(data['dance'], ['Kathakali', 'Mohiniyattam'])
        self.assertEqual(data['records']['festivals'][0]['name'], 'Onam')
        self.assertEqual(data['url'], self.kerala.get_absolute_url())

    def test_state_api_unknown_state(self):
        response = self.client.get(reverse('state_api', args=['atlantis']))
        self.assertEqual(response.status_code, 404)
        self.assertIn('error', response.json())

    def test_map_page_lists_states(self):
        response = self.client.get(reverse('india_map'))
        self.assertContains(response, 'data-slug="kerala"')

    def test_chatbot_answers_from_database(self):
        response = self.client.post(reverse('chatbot_api'), data='{"message": "What is the capital of Kerala?"}',
                                    content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Thiruvananthapuram', response.json()['reply'])
        reply = self.client.post(reverse('chatbot_api'), data='{"message": "Who built the Red Fort?"}',
                                 content_type='application/json').json()['reply']
        self.assertIn('Shah Jahan', reply)

    def test_chatbot_does_not_guess(self):
        reply = self.client.post(reverse('chatbot_api'), data='{"message": "Tell me about the Eiffel Tower"}',
                                 content_type='application/json').json()['reply']
        self.assertIn("couldn't find", reply)

    def test_chatbot_requires_post_and_csrf(self):
        self.assertEqual(self.client.get(reverse('chatbot_api')).status_code, 405)
        strict = Client(enforce_csrf_checks=True)
        response = strict.post(reverse('chatbot_api'), data='{"message": "hi"}', content_type='application/json')
        self.assertEqual(response.status_code, 403)

    def test_chatbot_bad_json(self):
        response = self.client.post(reverse('chatbot_api'), data='not json', content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_missing_image_falls_back_to_placeholder(self):
        from heritage.templatetags.heritage_extras import photo_url
        self.kerala.image = 'states/does-not-exist.jpg'
        self.assertIn('placeholder.jpg', photo_url(self.kerala))
