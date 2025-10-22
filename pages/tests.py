from django.test import SimpleTestCase
from django.test import TestCase


class SimpleTests(SimpleTestCase):

    def test_buy_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_sell_page(self):
        response = self.client.get('/sell/')
        self.assertEqual(response.status_code, 200)

    def test_info_page(self):
        response = self.client.get('/info_page/')
        self.assertEqual(response.status_code, 200)


# Create your tests here.
