import unittest
from unittest.mock import patch, call

import requests

from utils.request_manager import RequestManager


def make_response(status_code, headers=None):
    response = requests.Response()
    response.status_code = status_code
    response.url = "https://example.com"

    if headers:
        response.headers.update(headers)

    return response


@patch("utils.request_manager.time.sleep")
@patch("utils.request_manager.requests.get")
class TestRequestManager(unittest.TestCase):

    def test_successful_request(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(200)

        manager = RequestManager()
        response = manager.get("https://example.com")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(mock_get.call_count, 1)

    def test_consistent_user_agent(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(200)

        manager = RequestManager()
        manager.get("https://example.com")

        headers = mock_get.call_args.kwargs["headers"]

        self.assertEqual(
            headers["User-Agent"],
            "HybridDataExtractionEngine/1.0"
        )

    def test_server_error_retry(self, mock_get, mock_sleep):
        mock_get.side_effect = [
            make_response(500),
            make_response(502),
            make_response(200)
        ]

        manager = RequestManager(retries=3, delay=1)
        response = manager.get("https://example.com")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(mock_get.call_count, 3)

        self.assertEqual(
            mock_sleep.call_args_list,
            [call(1), call(2)]
        )

    def test_timeout_retry(self, mock_get, mock_sleep):
        mock_get.side_effect = [
            requests.exceptions.Timeout(),
            make_response(200)
        ]

        manager = RequestManager()
        response = manager.get("https://example.com")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(mock_get.call_count, 2)

    def test_connection_error_retry(self, mock_get, mock_sleep):
        mock_get.side_effect = [
            requests.exceptions.ConnectionError(),
            make_response(200)
        ]

        manager = RequestManager()
        response = manager.get("https://example.com")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(mock_get.call_count, 2)

    def test_no_retry_on_404(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(404)

        manager = RequestManager()
        response = manager.get("https://example.com")

        self.assertIsNone(response)
        self.assertEqual(mock_get.call_count, 1)

    def test_rate_limit_stops_requests(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(429)

        manager = RequestManager()

        first = manager.get("https://example.com")
        second = manager.get("https://example.com")

        self.assertIsNone(first)
        self.assertIsNone(second)
        self.assertEqual(mock_get.call_count, 1)

    def test_retry_after_stops_requests(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(
            503,
            {"Retry-After": "60"}
        )

        manager = RequestManager()

        self.assertIsNone(
            manager.get("https://example.com")
        )

        self.assertIsNone(
            manager.get("https://example.com")
        )

        self.assertEqual(mock_get.call_count, 1)

    def test_retry_exhaustion(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(500)

        manager = RequestManager(retries=3)
        response = manager.get("https://example.com")

        self.assertIsNone(response)
        self.assertEqual(mock_get.call_count, 3)

    def test_request_pacing(self, mock_get, mock_sleep):
        mock_get.return_value = make_response(200)

        manager = RequestManager(delay=2)

        manager.get("https://example.com/page1")
        manager.get("https://example.com/page2")

        mock_sleep.assert_called_once_with(2)
        self.assertEqual(mock_get.call_count, 2)

    def test_ssl_error_no_retry(self, mock_get, mock_sleep):
        mock_get.side_effect = requests.exceptions.SSLError()

        manager = RequestManager()
        response = manager.get("https://example.com")

        self.assertIsNone(response)
        self.assertEqual(mock_get.call_count, 1)

    def test_invalid_configuration(self, mock_get, mock_sleep):
        with self.assertRaises(ValueError):
            RequestManager(retries=0)

        with self.assertRaises(ValueError):
            RequestManager(delay=-1)

        with self.assertRaises(ValueError):
            RequestManager(timeout=0)


if __name__ == "__main__":
    unittest.main()