"""Contract tests for the local SonarQube FastMCP bridge."""

import asyncio
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest import mock
import hashlib

from max_mcp_server.server import fetch_sonar_issues, get_sonar_schema, mcp, query_sonar_sql


class McpServerTests(unittest.TestCase):
    def test_server_metadata_and_tool_registration(self) -> None:
        self.assertEqual(mcp.name, "SonarQube")

        tools = asyncio.run(mcp.list_tools())

        self.assertEqual(
            [tool.name for tool in tools],
            ["fetch_sonar_issues", "get_sonar_schema", "query_sonar_sql"],
        )

    def test_query_schema_and_read_only_restrictions(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / ".vscode").mkdir()
            database = root / ".vscode" / (
                "sonar-issues-main-" + hashlib.sha256(b"main").hexdigest()[:12] + ".sqlite"
            )
            connection = sqlite3.connect(database)
            try:
                connection.execute("CREATE TABLE issues (issue_key TEXT, message TEXT)")
                connection.executemany("INSERT INTO issues VALUES (?, ?)", [("A", "one"), ("B", "two")])
                connection.commit()
            finally:
                connection.close()
            with mock.patch.dict(
                os.environ,
                {"SONARQUBE_OUTPUT_DIR": str(root / ".vscode")},
                clear=True,
            ):
                result = query_sonar_sql("main", "SELECT issue_key FROM issues ORDER BY issue_key")
                self.assertEqual(result["rows"], [["A"], ["B"]])
                self.assertEqual(get_sonar_schema("main")["tables"][0]["name"], "issues")
                for statement in ("DELETE FROM issues", "PRAGMA user_version", "SELECT 1; SELECT 2"):
                    with self.assertRaises(ValueError):
                        query_sonar_sql("main", statement)

    def test_fetch_invokes_existing_script_without_returning_token(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            output_dir = root / ".vscode"
            output_dir.mkdir()
            with mock.patch.dict(
                os.environ,
                {
                    "SONARQUBE_OUTPUT_DIR": str(output_dir),
                    "SONAR_TOKEN": "secret-token",
                    "SONARQUBE_HOST": "https://sonar.example",
                    "SONARQUBE_PROJECT_UUID": "project-id",
                },
                clear=True,
            ), mock.patch("max_mcp_server.server.subprocess.run") as run:
                from max_mcp_server.server import _database_path
                database = _database_path("main")
                database.touch()
                run.return_value = mock.Mock(
                    returncode=0,
                    stdout=f"Fetched 2 issues across 1 pages to {database}\n",
                    stderr="",
                )
                result = fetch_sonar_issues("main")
                self.assertNotIn("secret-token", repr(result))
                run.assert_called_once()
                self.assertEqual(
                    run.call_args.args[0],
                    [__import__("sys").executable, "-m",
                     "max_mcp_server.fetch_sonar_issues", "main"],
                )
                self.assertEqual(run.call_args.kwargs["env"]["SONAR_TOKEN"], "secret-token")


if __name__ == "__main__":
    unittest.main()
