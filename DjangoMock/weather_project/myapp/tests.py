from django.test import TestCase, Client
from unittest.mock import patch

class WeatherViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    @patch('myapp.views.get_weather_from_api')
    def test_weather_view_returns_mocked_temperature(self, mock_get_weather):
        mock_get_weather.return_value = 30
        response = self.client.get('/weather/London/')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"city": "London", "temperature": 30})
