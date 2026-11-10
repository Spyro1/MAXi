"""Read-only FastMCP bridge to the CMC SonarQube SQLite export."""

import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from typing import Any

from mcp.server.fastmcp import FastMCP
from . import fetch_sonar_issues as fetcher

mcp = FastMCP("SonarQube")

_FETCH_TIMEOUT_SECONDS = 300
_DEFAULT_MAX_ROWS = 100
_ABSOLUTE_MAX_ROWS = 1000
_SUMMARY_RE = re.compile(r"Fetched (\d+) issues across (\d+) pages to (.+)")


def _branch_name(branch: str) -> str:
    if not isinstance(branch, str) or not branch.strip():
        raise ValueError("A non-empty branch name is required.")
    return branch.strip()


def _database_path(branch: str) -> Path:
    return fetcher._output_path(branch).resolve()


def _read_only_connection(path: Path) -> sqlite3.Connection:
    if not path.is_file():
        raise FileNotFoundError("No SonarQube database is available for this branch.")
    uri = f"{path.as_uri()}?mode=ro"
    try:
        connection = sqlite3.connect(uri, uri=True)
    except sqlite3.Error as error:
        raise RuntimeError("The SonarQube database could not be opened read-only.") from error
    connection.row_factory = sqlite3.Row
    return connection


@mcp.tool()
def fetch_sonar_issues(branch: str) -> dict[str, Any]:
    """Fetch the selected branch and return its generated local SQLite database."""
    branch = _branch_name(branch)
    token = os.environ.get("SONAR_TOKEN")
    if not token:
        raise RuntimeError("SONAR_TOKEN is required; set it in the server environment.")
    try:
        database = _database_path(branch)
    except fetcher.FetcherError as error:
        raise RuntimeError(str(error)) from error
    try:
        completed = subprocess.run(
            [sys.executable, "-m", "max_mcp_server.fetch_sonar_issues", branch],
            env=os.environ.copy(),
            capture_output=True,
            text=True,
            timeout=_FETCH_TIMEOUT_SECONDS,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise RuntimeError("SonarQube fetching timed out.") from error
    except OSError as error:
        raise RuntimeError("The bundled SonarQube fetch process could not be started.") from error
    if completed.returncode:
        raise RuntimeError("SonarQube fetching failed; see the CMC fetcher diagnostics.")
    if not database.is_file():
        raise RuntimeError("The SonarQube fetch completed without creating its database.")
    summary = _SUMMARY_RE.search(completed.stdout or "")
    if not summary:
        raise RuntimeError("The SonarQube fetch returned an invalid success summary.")
    return {
        "branch": branch,
        "database": str(database),
        "issues": int(summary.group(1)),
        "pages": int(summary.group(2)),
    }


def _database_for_branch(branch: str) -> Path:
    return _database_path(_branch_name(branch))


@mcp.tool()
def get_sonar_schema(branch: str) -> dict[str, Any]:
    """Return tables and columns from the generated branch database."""
    database = _database_for_branch(branch)
    connection = _read_only_connection(database)
    try:
        tables = []
        for row in connection.execute(
            "SELECT name, sql FROM sqlite_master "
            "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ):
            columns = [
                dict(column)
                for column in connection.execute(
                    'SELECT name, type, "notnull" AS is_not_null, pk '
                    "FROM pragma_table_info(?) ORDER BY cid",
                    (row["name"],),
                )
            ]
            tables.append({"name": row["name"], "sql": row["sql"], "columns": columns})
        return {"database": str(database), "tables": tables}
    finally:
        connection.close()


def _validate_query(sql: str, max_rows: int) -> int:
    if not isinstance(sql, str) or not sql.strip():
        raise ValueError("A SQL statement is required.")
    if isinstance(max_rows, bool) or not isinstance(max_rows, int) or max_rows < 1:
        raise ValueError("max_rows must be a positive integer.")
    if max_rows > _ABSOLUTE_MAX_ROWS:
        raise ValueError(f"max_rows cannot exceed {_ABSOLUTE_MAX_ROWS}.")
    statement = sql.strip()
    if statement.endswith(";"):
        statement = statement[:-1].rstrip()
    if ";" in statement or not statement:
        raise ValueError("Exactly one SQL statement is allowed.")
    first = re.match(r"(?is)^(?:/\*.*?\*/|--[^\r\n]*(?:\r?\n|$)|\s)*([a-z]+)", statement)
    keyword = first.group(1).lower() if first else ""
    if keyword not in {"select", "with", "explain"}:
        raise ValueError("Only SELECT, WITH, and EXPLAIN statements are allowed.")
    if re.search(
        r"(?i)\b(insert|update|delete|replace|create|drop|alter|vacuum|attach|detach|pragma)\b",
        statement,
    ):
        raise ValueError("The SQL statement contains a prohibited operation.")
    return max_rows


@mcp.tool()
def query_sonar_sql(
    branch: str,
    sql: str,
    parameters: list[Any] | dict[str, Any] | None = None,
    max_rows: int = _DEFAULT_MAX_ROWS,
) -> dict[str, Any]:
    """Run one parameterized, read-only SQL query against a branch export."""
    limit = _validate_query(sql, max_rows)
    database = _database_for_branch(branch)
    connection = _read_only_connection(database)
    try:
        cursor = connection.execute(sql, parameters or ())
        columns = [description[0] for description in cursor.description or ()]
        rows = [list(row) for row in cursor.fetchmany(limit + 1)]
        truncated = len(rows) > limit
        return {
            "database": str(database),
            "columns": columns,
            "rows": rows[:limit],
            "truncated": truncated,
        }
    except sqlite3.Error as error:
        raise ValueError("The read-only SonarQube query could not be executed.") from error
    finally:
        connection.close()


def main() -> None:
    """Run the MAX MCP server over the SDK's default stdio transport."""

    mcp.run()


if __name__ == "__main__":
    main()
