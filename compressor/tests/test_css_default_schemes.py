import os

from django.conf import settings
from django.test import TestCase, override_settings

from compressor.filters.css_default import CssAbsoluteFilter


@override_settings(
    COMPRESS_ENABLED=True,
    COMPRESS_URL="/static/",
    COMPRESS_CSS_HASHING_METHOD=None,
)
class CssAbsoluteFilterSchemeTestCase(TestCase):
    def assert_url_unchanged(self, url):
        filename = os.path.join(settings.COMPRESS_ROOT, "css/url/test.css")
        css = "p { background: url('%s') }" % url
        css_filter = CssAbsoluteFilter(css)
        self.assertEqual(
            css, css_filter.input(filename=filename, basename="css/url/test.css")
        )

    def test_uppercase_data_uri_is_not_rewritten(self):
        self.assert_url_unchanged("DATA:image/png;base64,iVBORw0KGgo=")

    def test_uppercase_https_url_is_not_rewritten(self):
        self.assert_url_unchanged("HTTPS://cdn.example.com/img/python.png")

    def test_non_http_scheme_url_is_not_rewritten(self):
        self.assert_url_unchanged("blob:https://example.com/1234")
