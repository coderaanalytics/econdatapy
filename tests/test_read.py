import unittest
from unittest.mock import patch

import requests

from econdatapy import read


def response(status, content_type, body):
    result = requests.Response()
    result.status_code = status
    result.headers["Content-Type"] = content_type
    result._content = body.encode("utf-8")
    return result


@patch.object(read, "econdata_apikey", "test")
@patch.object(read.requests, "get")
class DatasetTests(unittest.TestCase):
    def test_html_error_on_next_page(self, get):
        metadata = '[null, {"data-sets": [[null, {"agencyid":"A","id":"B","version":"1"}]]}]'
        page = response(200, "application/json", '[null, {"data-sets": [[null, {"series":[]}]]}]')
        page.headers["Link"] = '<page2>; rel="next"'
        error = response(400, "text/html", "<html>Bad request" + "x" * 1000 + "end")
        get.side_effect = [response(200, "application/json", metadata), page, error]
        with self.assertRaisesRegex(requests.HTTPError, "400.*Bad request") as caught:
            read.dataset("B")
        self.assertIs(caught.exception.response, error)
        self.assertNotIn("end", str(caught.exception))

    def test_json_error(self, get):
        get.return_value = response(404, "application/problem+json; charset=UTF-8",
                                    '{"detail":"Unknown dataset"}')
        with self.assertRaisesRegex(requests.HTTPError, "404.*Unknown dataset"):
            read.dataset("B")

    def test_invalid_json_error(self, get):
        get.return_value = response(502, "application/json", "Bad gateway")
        with self.assertRaisesRegex(requests.HTTPError, "502.*Bad gateway"):
            read.dataset("B")

    def test_success(self, get):
        get.return_value = response(200, "application/json", '[null, {"data-sets":[]}]')
        self.assertEqual(read.dataset("B"), [])
