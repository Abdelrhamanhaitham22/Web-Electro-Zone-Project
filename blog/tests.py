from django.test import TestCase
from django.urls import reverse
from .models import Post, ContactMessage, Comment
from django.contrib.auth.models import User


class IndexViewTests(TestCase):
    def test_lists_posts_in_context(self):
        Post.objects.create(name="Test Product", slug="test-product", descrip="Desc", price="99")
        response = self.client.get(reverse("home"))
        self.assertIn("posts", response.context)
        self.assertEqual(len(response.context["posts"]), 1)

    def test_shows_empty_state_when_no_products(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Coming Soon")


class ServicesViewTests(TestCase):
    def test_shows_all_posts(self):
        Post.objects.create(name="Prod A", slug="prod-a", descrip="Desc", price="10")
        Post.objects.create(name="Prod B", slug="prod-b", descrip="Desc", price="20")
        response = self.client.get(reverse("services"))
        self.assertEqual(len(response.context["posts"]), 2)


class PostDetailViewTests(TestCase):
    def setUp(self):
        self.post = Post.objects.create(
            name="Test Product",
            slug="test-product",
            descrip="A great product",
            price="99",
        )

    def test_valid_slug_renders_post(self):
        response = self.client.get(reverse("post_detail", args=["test-product"]))
        self.assertEqual(response.context["post"], self.post)

    def test_unknown_slug_returns_404(self):
        response = self.client.get(reverse("post_detail", args=["no-such-slug"]))
        self.assertEqual(response.status_code, 404)

    def test_submits_comment_and_redirects(self):
        response = self.client.post(
            reverse("post_detail", args=["test-product"]),
            {"name": "Tester", "body": "Nice product"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 1)
        self.assertEqual(Comment.objects.first().post, self.post)


class ContactViewTests(TestCase):
    def test_saves_message_on_valid_post(self):
        response = self.client.post(
            reverse("contact"),
            {"name": "John", "email": "john@example.com", "subject": "Question", "message": "Hello"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/contact_success.html")
        self.assertEqual(ContactMessage.objects.count(), 1)


class SignupViewTests(TestCase):
    def test_creates_user_on_valid_post(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "Str0ng!Pass",
                "password2": "Str0ng!Pass",
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(User.objects.count(), 1)

    def test_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "Str0ng!Pass",
                "password2": "WrongPass",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/signup.html")
        self.assertEqual(User.objects.count(), 0)
