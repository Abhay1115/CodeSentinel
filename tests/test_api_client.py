"""Offline tests for get_json. Only the network call is replaced."""

import unittest
from io import StringIO
from unittest.mock import patch

import requests

from api_client import get_json


URL = "https://example.test/repos/sample"


def response(body, status=200):
    # Use Requests' real JSON parser and HTTP status checks.
    result = requests.Response()
    result.url = URL
    result.status_code = status
    result._content = body
    return result


class GetJsonTests(unittest.TestCase):
    def setUp(self):
        self.get = self.enterContext(patch("api_client.requests.get"))
        self.output = self.enterContext(patch("sys.stdout", new_callable=StringIO))

    def test_repository(self):
        self.get.return_value = response(b'{"name": "CodeSentinel"}')
        self.assertEqual(get_json(URL), {"name": "CodeSentinel"})
        self.get.assert_called_once_with(URL, params=None, timeout=10)

    def test_pull_requests_with_query_parameters(self):
        params = {"state": "open", "per_page": 5}
        self.get.return_value = response(b'[{"number": 1}]')
        self.assertEqual(get_json(URL, params), [{"number": 1}])
        self.get.assert_called_once_with(URL, params=params, timeout=10)

    def test_empty_list_is_success(self):
        self.get.return_value = response(b"[]")
        self.assertEqual(get_json(URL), [])
        self.assertEqual(self.output.getvalue(), "")

    def assert_failure(self, message):
        self.assertIsNone(get_json(URL))
        self.assertIn(message, self.output.getvalue())

    def test_timeout(self):
        self.get.side_effect = requests.exceptions.Timeout()
        self.assert_failure("Request timed out")

    def test_connection_failure(self):
        self.get.side_effect = requests.exceptions.ConnectionError()
        self.assert_failure("Unable to connect")

    def test_invalid_url(self):
        self.get.side_effect = requests.exceptions.InvalidURL("Invalid URL")
        self.assert_failure("Request Error: Invalid URL")

    def test_missing_repository(self):
        self.get.return_value = response(b'{"message": "Not Found"}', 404)
        self.assert_failure("HTTP Error: 404")

    def test_server_error_before_json_parsing(self):
        self.get.return_value = response(b"Server unavailable", 500)
        self.assert_failure("HTTP Error: 500")

    def test_invalid_json_with_status_200(self):
        self.get.return_value = response(b'{"name":')
        self.assert_failure("Invalid JSON response")

    def test_null_response(self):
        self.get.return_value = response(b"null")
        self.assert_failure("received null")
