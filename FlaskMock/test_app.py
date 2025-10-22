import unittest
from unittest.mock import patch
from app import app

class WeatherTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    @patch('app.get_weather_from_api')
    def test_weather_returns_mocked_temperature(self, mock_get_weather):
        mock_get_weather.return_value = 28
        response = self.client.get('/weather/London')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"city": "London", "temperature": 28})

if __name__ == "__main__":
    unittest.main()
