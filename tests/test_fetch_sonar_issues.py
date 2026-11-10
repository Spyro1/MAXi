"""Tests for the bundled, environment-configured SonarQube fetcher."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from max_mcp_server import fetch_sonar_issues as fetcher


class FetcherTests(unittest.TestCase):
    def test_environment_drives_url_page_size_timeout_and_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            with mock.patch.dict(
                os.environ,
                {
                    "SONARQUBE_HOST": "https://sonar.example/",
                    "SONARQUBE_PROJECT_UUID": "project-id",
                    "SONARQUBE_PAGE_SIZE": "17",
                    "SONARQUBE_REQUEST_TIMEOUT_SECONDS": "9",
                    "SONARQUBE_OUTPUT_DIR": temporary,
                },
                clear=True,
            ):
                url = fetcher._search_url("feature/x", 2)
                self.assertIn("components=project-id", url)
                self.assertIn("ps=17", url)
                self.assertTrue(url.startswith("https://sonar.example/api/"))
                self.assertEqual(fetcher._request_timeout(), 9)
                self.assertEqual(
                    fetcher._output_path("feature/x"),
                    Path(temporary) / "sonar-issues-feature_x-"
                    "217d2bf51f16.sqlite",
                )

    def test_required_configuration_and_token_never_prompt(self):
        with mock.patch.dict(
            os.environ,
            {"SONARQUBE_PROJECT_UUID": "project-id"},
            clear=True,
        ):
            with self.assertRaisesRegex(fetcher.FetcherError, "SONARQUBE_HOST"):
                fetcher._search_url("main", 1)
            with self.assertRaisesRegex(fetcher.FetcherError, "SONAR_TOKEN"):
                fetcher._resolve_token()

    def test_invalid_operational_values_are_rejected(self):
        with mock.patch.dict(
            os.environ,
            {"SONARQUBE_PAGE_SIZE": "zero"},
            clear=True,
        ):
            with self.assertRaises(fetcher.FetcherError):
                fetcher._page_size()


if __name__ == "__main__":
    unittest.main()
