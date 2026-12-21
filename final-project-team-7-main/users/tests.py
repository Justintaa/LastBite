from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class LoginRedirectTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("buyer", password="pw12345!")

    def test_valid_login_goes_to_customer_dashboard(self):
        resp = self.client.post(reverse("users:login"), {"username": "buyer", "password": "pw12345!"})
        self.assertRedirects(resp, reverse("dashboard:user_dashboard"), fetch_redirect_response=False)

    def test_bad_password_returns_to_landing_page(self):
        resp = self.client.post(reverse("users:login"), {"username": "buyer", "password": "wrong"})
        self.assertRedirects(resp, reverse("landing:index"), fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_ignores_open_redirect_to_other_site(self):
        resp = self.client.post(
            reverse("users:login"),
            {"username": "buyer", "password": "pw12345!", "next": "https://evil.example.com/"},
        )
        self.assertNotIn("evil.example.com", resp["Location"])

    def test_logout_clears_session(self):
        self.client.login(username="buyer", password="pw12345!")
        self.client.get(reverse("users:logout"))
        self.assertNotIn("_auth_user_id", self.client.session)
