from django.core.cache import cache
from django.test import Client, TestCase, override_settings


class PortfolioViewsTests(TestCase):
    def setUp(self):
        self.client = Client(HTTP_HOST="localhost")

    def test_home_page_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Javokhirbek")
        self.assertContains(response, "Wunderkind Online Exam Platform")

    def test_projects_page_renders_all_projects(self):
        response = self.client.get("/projects/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Wunderkind Online Exam Platform")
        self.assertContains(response, "Telegram Automation")
        self.assertContains(response, "Tayyib.io")
        self.assertContains(response, "ExamCook")

    def test_about_page_renders(self):
        response = self.client.get("/about/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ipoteka-Bank")
        self.assertContains(response, "Westminster International University")

    def test_blog_list_renders(self):
        response = self.client.get("/blog/")
        self.assertEqual(response.status_code, 200)


class LanguageSwitchTests(TestCase):
    def setUp(self):
        self.client = Client(HTTP_HOST="localhost")

    def test_switch_to_russian_persists_in_cookie(self):
        resp = self.client.get("/lang/ru/?next=/about/")
        self.assertRedirects(resp, "/about/")
        self.assertEqual(resp.cookies["portfolio_lang"].value, "ru")

        page = self.client.get("/about/")
        self.assertEqual(page.status_code, 200)
        self.assertContains(page, 'lang="ru"')
        self.assertContains(page, "Обо мне.")
        self.assertContains(page, "Ipoteka-Bank (OTP Group)")

    def test_switch_to_uzbek_persists_in_cookie(self):
        resp = self.client.get("/lang/uz/?next=/projects/")
        self.assertRedirects(resp, "/projects/")
        self.assertEqual(resp.cookies["portfolio_lang"].value, "uz")

        page = self.client.get("/projects/")
        self.assertEqual(page.status_code, 200)
        self.assertContains(page, 'lang="uz"')
        self.assertContains(page, "Qilgan loyihalarim.")
        self.assertContains(page, "5 filial")

    def test_query_param_overrides_language(self):
        ru_home = self.client.get("/?lang=ru")
        self.assertContains(ru_home, "DevOps- и backend-разработчик.")

        uz_home = self.client.get("/?lang=uz")
        self.assertContains(uz_home, "DevOps va backend dasturchi.")

    def test_unsafe_next_redirect_falls_back_to_home(self):
        resp = self.client.get("/lang/ru/?next=https://evil.example/phish")
        self.assertRedirects(resp, "/")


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
