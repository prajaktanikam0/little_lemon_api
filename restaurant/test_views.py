from django.test import TestCase
from rest_framework.test import APIClient
from .models import Menu

class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(title="IceCream", price=80, inventory=100)
        self.client = APIClient()

    def test_getall(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
