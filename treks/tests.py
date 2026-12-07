
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Trek, Review


class TrekAPITests(APITestCase):

    def setUp(self):
        # Create a sample trek
        self.trek = Trek.objects.create(
            name="Annapurna Base Camp",
            region="Annapurna",
            difficulty="moderate",
            duration_days=7,
            max_altitude_m=4130,
            best_season="Spring and Autumn",
            description="A beautiful trek in the Annapurna region."
        )

        # Create a test user
        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123"
        )

        # API URLs
        self.trek_list_url = reverse('trek-list')
        self.trek_detail_url = reverse(
            'trek-detail',
            kwargs={'pk': self.trek.pk}
        )
        self.review_url = reverse(
            'trek-reviews-list',
            kwargs={'trek_pk': self.trek.pk}
        )

    # Test 1: Anyone can view the trek list
    def test_trek_list_is_public(self):
        response = self.client.get(self.trek_list_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    # Test 2: Anyone can view a trek's details
    def test_trek_detail_is_public(self):
        response = self.client.get(self.trek_detail_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data['name'],
            "Annapurna Base Camp"
        )

    # Test 3: Trek search works
    def test_trek_search(self):
        response = self.client.get(
            self.trek_list_url,
            {'search': 'Annapurna'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    # Test 4: Logged-in users can submit reviews
    def test_authenticated_user_can_submit_review(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.review_url,
            {
                'rating': 5,
                'comment': 'Amazing trekking experience!'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Review.objects.count(), 1)

    # Test 5: Unauthenticated users cannot submit reviews
    def test_unauthenticated_user_cannot_submit_review(self):
        response = self.client.post(
            self.review_url,
            {
                'rating': 5,
                'comment': 'Amazing trekking experience!'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(Review.objects.count(), 0)
