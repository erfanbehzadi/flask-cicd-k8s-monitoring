import unittest

from app.app import app


class FlaskApplicationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint_returns_healthy_json(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "healthy"})

    def test_home_endpoint_returns_application_metadata(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["message"], "Hello from Flask App!")
        self.assertEqual(payload["version"], "1.0.0")
        self.assertTrue(payload["hostname"])


if __name__ == "__main__":
    unittest.main()
