from django.core.cache import cache
from django.test import Client, TestCase, override_settings


class PortfolioViewsTests(TestCase):
    def setUp(self):
        self.client = Client(HTTP_HOST="localhost")

    def test_home_page_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Javokhirbek")
        self.assertContains(response, "Wunderkind Exam Platform")

    def test_projects_page_renders_all_projects(self):
        response = self.client.get("/projects/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Wunderkind Exam Platform")
        self.assertContains(response, "Tayyib.io")
        self.assertContains(response, "HR Bot")
        self.assertContains(response, "Exam Bot")
        self.assertContains(response, "ExamCook")

    def test_about_page_renders(self):
        response = self.client.get("/about/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ipoteka-Bank")
        self.assertContains(response, "Westminster International University")

    def test_blog_list_renders(self):
        response = self.client.get("/blog/")
        self.assertEqual(response.status_code, 200)


class AdminProtectionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = Client(HTTP_HOST="localhost")

    @override_settings(ADMIN_URL_PREFIX="/admin/", ADMIN_ALLOWED_IPS=["10.0.0.1"])
    def test_admin_returns_404_for_disallowed_ip(self):
        response = self.client.get("/admin/login/", REMOTE_ADDR="203.0.113.10")
        self.assertEqual(response.status_code, 404)

    @override_settings(
        ADMIN_URL_PREFIX="/admin/",
        ADMIN_ALLOWED_IPS=[],
        ADMIN_LOGIN_MAX_ATTEMPTS=2,
        ADMIN_LOGIN_LOCKOUT_SECONDS=60,
    )
    def test_admin_login_rate_limits_after_failed_attempts(self):
        for _ in range(2):
            resp = self.client.post(
                "/admin/login/",
                {"username": "wrong", "password": "wrong"},
                REMOTE_ADDR="198.51.100.7",
            )
            self.assertNotEqual(resp.status_code, 429)

        blocked = self.client.post(
            "/admin/login/",
            {"username": "wrong", "password": "wrong"},
            REMOTE_ADDR="198.51.100.7",
        )
        self.assertEqual(blocked.status_code, 429)
