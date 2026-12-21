from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from business.models import Bid, Product

User = get_user_model()


def make_product(owner, **overrides):
    """Build a listed product that ends in 3 hours, with bidding enabled."""
    defaults = dict(
        owner=owner,
        title="Day-old bagels",
        base_price=Decimal("10.00"),
        min_price=Decimal("4.00"),
        quantity=5,
        status="listed",
        end_time=timezone.now() + timedelta(hours=3),
        enable_bidding=True,
    )
    defaults.update(overrides)
    return Product.objects.create(**defaults)


class DynamicPricingTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("shop", password="pw12345!")

    def test_no_end_time_returns_base_price(self):
        p = make_product(self.owner, end_time=None)
        self.assertEqual(p.get_current_price(), Decimal("10.00"))

    def test_more_than_an_hour_left_is_10_percent_off(self):
        p = make_product(self.owner)
        self.assertEqual(p.get_current_price(), Decimal("9.00"))

    def test_under_an_hour_left_is_15_percent_off(self):
        p = make_product(self.owner, end_time=timezone.now() + timedelta(minutes=45))
        self.assertEqual(p.get_current_price(), Decimal("8.50"))

    def test_under_30_minutes_left_is_20_percent_off(self):
        p = make_product(self.owner, end_time=timezone.now() + timedelta(minutes=10))
        self.assertEqual(p.get_current_price(), Decimal("8.00"))

    def test_price_never_drops_below_min_price(self):
        p = make_product(self.owner, min_price=Decimal("9.50"))
        self.assertEqual(p.get_current_price(), Decimal("9.50"))


class BiddingRuleTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("shop", password="pw12345!")
        self.bidder = User.objects.create_user("buyer", password="pw12345!")
        self.product = make_product(self.owner)

    def test_minimum_bid_starts_at_min_price(self):
        self.assertEqual(self.product.get_minimum_bid(), Decimal("4.00"))

    def test_minimum_bid_is_highest_bid_plus_50_cents(self):
        Bid.objects.create(product=self.product, bidder=self.bidder, amount=Decimal("6.00"))
        self.assertEqual(self.product.get_minimum_bid(), Decimal("6.50"))

    def test_bidding_requires_enable_flag(self):
        p = make_product(self.owner, enable_bidding=False)
        self.assertFalse(p.is_bidding_open())

    def test_bidding_closed_for_sold_out_product(self):
        p = make_product(self.owner, quantity=0)
        self.assertFalse(p.is_bidding_open())


class PlaceBidViewTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("shop", password="pw12345!")
        self.bidder = User.objects.create_user("buyer", password="pw12345!")
        self.product = make_product(self.owner)
        self.url = reverse("business:place_bid", args=[self.product.pk])

    def test_anonymous_user_is_redirected_to_login(self):
        resp = self.client.post(self.url, {"amount": "5.00"})
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Bid.objects.count(), 0)

    def test_valid_bid_is_saved(self):
        self.client.login(username="buyer", password="pw12345!")
        self.client.post(self.url, {"amount": "5.00"})
        self.assertEqual(Bid.objects.count(), 1)
        self.assertEqual(Bid.objects.get().amount, Decimal("5.00"))

    def test_bid_below_minimum_is_rejected(self):
        self.client.login(username="buyer", password="pw12345!")
        self.client.post(self.url, {"amount": "1.00"})
        self.assertEqual(Bid.objects.count(), 0)

    def test_get_request_is_not_allowed(self):
        self.client.login(username="buyer", password="pw12345!")
        self.assertEqual(self.client.get(self.url).status_code, 405)
