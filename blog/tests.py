
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Category, Post, Comment


class BlogAPITests(APITestCase):

    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123"
        )

        # Create a category
        self.category = Category.objects.create(
            name="Trekking Guides"
        )

        # Create a published post
        self.published_post = Post.objects.create(
            title="Best Time to Trek in Nepal",
            excerpt="Learn about the best trekking seasons.",
            body="Spring and autumn are the best seasons.",
            status="published",
            published_at=timezone.now(),
            category=self.category,
            author=self.user
        )

        # Create a draft post
        self.draft_post = Post.objects.create(
            title="Upcoming Trekking Guide",
            excerpt="This is a draft post.",
            body="This post should not be public.",
            status="draft",
            category=self.category,
            author=self.user
        )

        self.post_list_url = "/api/v1/posts/"
        self.category_list_url = "/api/v1/categories/"
        self.comment_url = (
            f"/api/v1/posts/{self.published_post.id}/comments/"
        )

    # Test 1: Anyone can view published posts
    def test_published_posts_are_public(self):
        response = self.client.get(self.post_list_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    # Test 2: Draft posts are not visible publicly
    def test_draft_posts_are_hidden(self):
        response = self.client.get(self.post_list_url)

        post_titles = [
            post['title'] for post in response.data['results']
        ]

        self.assertNotIn(
            "Upcoming Trekking Guide",
            post_titles
        )

    # Test 3: Anyone can view categories
    def test_categories_are_public(self):
        response = self.client.get(self.category_list_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    # Test 4: Authenticated users can submit comments
    def test_authenticated_user_can_submit_comment(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.comment_url,
            {
                'body': 'This is a very helpful trekking guide.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Comment.objects.count(), 1)

    # Test 5: Unauthenticated users cannot submit comments
    def test_unauthenticated_user_cannot_submit_comment(self):
        response = self.client.post(
            self.comment_url,
            {
                'body': 'This is an unauthorized comment.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(Comment.objects.count(), 0)
