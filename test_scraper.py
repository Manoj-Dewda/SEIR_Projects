import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch, Mock

import scraper

HTML = """<html><head><title> Demo Page </title><style>p{}</style></head>
<body><p>Hello world</p><script>alert(1)</script>
<a href="/about">About</a><a>no href</a><a href="https://example.com">Ex</a></body></html>"""


class ScraperTest(unittest.TestCase):
    def run_scraper(self, html):
        resp = Mock(text=html)
        resp.raise_for_status = Mock()
        out = io.StringIO()
        with patch("scraper.requests.get", return_value=resp), redirect_stdout(out):
            scraper.my_code("https://test.local")
        return out.getvalue()

    def test_title_body_links(self):
        out = self.run_scraper(HTML)
        self.assertIn("#Page-Title\nDemo Page", out)
        self.assertIn("Hello world", out)
        self.assertNotIn("alert(1)", out)  # scripts stripped
        self.assertNotIn("p{}", out)  # styles stripped
        self.assertIn("/about\nhttps://example.com", out)

    def test_missing_title_and_body(self):
        out = self.run_scraper("<html></html>")
        self.assertIn("No title available", out)

    def test_network_error_exits(self):
        with patch("scraper.requests.get", side_effect=scraper.requests.ConnectionError("down")):
            with self.assertRaises(SystemExit):
                scraper.my_code("https://test.local")


if __name__ == "__main__":
    unittest.main()
