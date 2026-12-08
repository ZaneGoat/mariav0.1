"""Tests for the home app: homepage sections, newsletter, static pages, sitemap."""
from django.test import TestCase
from django.urls import reverse

from apps.products.models import Brand, Category, Material, Product
from apps.reviews.models import Review
from apps.accounts.models import User

from .models import NewsletterSubscriber


class HomeTestMixin:
    def setUp(self):
        self.category = Category.objects.create(name="Necklaces")
        self.brand = Brand.objects.create(name="Maira Signature")
        self.material = Material.objects.create(name="Gold Plated")
        self.product = Product.objects.create(
            name="Pendant",
            category=self.category,
            brand=self.brand,
            material=self.material,
            price=200,
            discount_price=150,
            quantity=5,
            is_new=True,
            best_seller=True,
            featured=True,
        )


class HomepageTests(HomeTestMixin, TestCase):
    def test_index_renders(self):
        response = self.client.get(reverse("home:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "QuickMarket")
        self.assertContains(response, "Fast Command")

    def test_index_shows_sections(self):
        response = self.client.get(reverse("home:index"))
        self.assertContains(response, "QuickMarket Picks")
        self.assertContains(response, self.category.name)
        self.assertContains(response, "WhatsApp Quick Chat")

    def test_index_shows_discount_carousel(self):
        response = self.client.get(reverse("home:index"))
        self.assertContains(response, "This week")
        self.assertContains(response, "qm-deals-track")
        self.assertContains(response, "qm-deal-price-old")
        self.assertContains(response, "-25%")

    def test_discount_carousel_hidden_when_filtering(self):
        response = self.client.get(
            reverse("home:index"), {"category": self.category.slug}
        )
        self.assertNotContains(response, "qm-deals-track")

    def test_index_filters_by_category_and_query(self):
        response = self.client.get(
            reverse("home:index"),
            {"category": self.category.slug, "q": "Pendant"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_index_links_to_product(self):
        response = self.client.get(reverse("home:index"))
        self.assertContains(response, self.product.get_absolute_url())

    def test_index_renders_empty_catalogue(self):
        Product.objects.all().delete()
        response = self.client.get(reverse("home:index"))
        self.assertEqual(response.status_code, 200)


class NewsletterTests(HomeTestMixin, TestCase):
    def _url(self):
        return reverse("home:newsletter_subscribe")

    def test_valid_subscribe_saves(self):
        response = self.client.post(
            self._url(), {"email": "Nadia@Example.com", "next": "/"}
        )
        self.assertRedirects(response, "/")
        self.assertTrue(
            NewsletterSubscriber.objects.filter(email="Nadia@Example.com").exists()
        )

    def test_duplicate_subscribe_is_gentle(self):
        NewsletterSubscriber.objects.create(email="a@example.com")
        response = self.client.post(
            self._url(), {"email": "a@example.com", "next": "/"}
        )
        self.assertRedirects(response, "/")
        self.assertEqual(NewsletterSubscriber.objects.count(), 1)

    def test_invalid_email_rejected(self):
        response = self.client.post(self._url(), {"email": "not-an-email"})
        self.assertRedirects(response, "/")
        self.assertEqual(NewsletterSubscriber.objects.count(), 0)


class StaticPageTests(TestCase):
    def test_static_pages_render(self):
        for name in ("about", "contact", "privacy", "terms"):
            with self.subTest(page=name):
                response = self.client.get(reverse(f"home:{name}"))
                self.assertEqual(response.status_code, 200)


class SitemapTests(HomeTestMixin, TestCase):
    def test_sitemap_xml(self):
        response = self.client.get(reverse("home:sitemap"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/xml")
        self.assertContains(response, "<urlset")
        self.assertContains(response, "/products/")
        self.assertContains(response, self.product.get_absolute_url())
        self.assertContains(response, "/about/")
