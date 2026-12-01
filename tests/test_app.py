
import json
import unittest

from app import lambda_handler


class TestCloudAPI(unittest.TestCase):

    def test_home_endpoint(self):
        response = lambda_handler({"rawPath": "/"}, None)

        self.assertEqual(response["statusCode"], 200)

        body = json.loads(response["body"])
        self.assertEqual(body["application"], "AWS Python Cloud API")

    def test_health_endpoint(self):
        response = lambda_handler({"rawPath": "/health"}, None)

        self.assertEqual(response["statusCode"], 200)

        body = json.loads(response["body"])
        self.assertEqual(body["status"], "healthy")

    def test_unknown_endpoint(self):
        response = lambda_handler({"rawPath": "/unknown"}, None)

        self.assertEqual(response["statusCode"], 404)


if __name__ == "__main__":
    unittest.main()
