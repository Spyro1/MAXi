# Bundled SonarQube MCP server

`max_mcp_server` is a local FastMCP bridge over the bundled SonarQube issue
fetcher. It fetches confirmed and open issues for a branch into a deterministic
local SQLite database, then exposes bounded schema and SQL-read tools.

## Run locally

Python 3.11 or newer and `uv` are required. From `C:\MAX`:

```powershell
uv sync
uv run sonarqube-mcp-server
```

The server uses the MCP SDK's standard `stdio` transport. The repository-root
[MCP host configuration](../../docs/mcp/README.md) runs the same command.

## Environment

Set these values in the MCP server environment:

- `SONAR_TOKEN`: required, non-empty SonarQube token.
- `SONARQUBE_HOST`: required SonarQube base URL.
- `SONARQUBE_PROJECT_UUID`: required project identifier used for the issue
  search.
- `SONARQUBE_OUTPUT_DIR`: required directory for generated branch databases.
- `SONARQUBE_PAGE_SIZE`: positive integer page size; default `500`.
- `SONARQUBE_REQUEST_TIMEOUT_SECONDS`: positive integer request timeout;
  default `30`.

Resolve the token through a secure host input or environment mechanism. Never
put it in chat, a tool argument, a command line, a file, logs, or query
results. The token is inherited by the fetch subprocess and is not an MCP tool
parameter.

## Tools

The server exposes:

- `fetch_sonar_issues(branch)`: runs the bundled fetcher and atomically writes a
  branch-specific database below `SONARQUBE_OUTPUT_DIR`.
- `get_sonar_schema(branch)`: opens the generated database read-only and returns
  its tables and columns.
- `query_sonar_sql(branch, sql, parameters, max_rows)`: runs one parameterized,
  single `SELECT`, `WITH`, or `EXPLAIN` statement against a read-only
  connection.

SQL rejects prohibited write operations and returns at most `1000` rows; the
default is `100`. The result reports whether additional rows were truncated.
Database access is restricted to the deterministic fetcher-generated file for
the requested branch.

The fetcher's confirmation/status validation and SQLite contract are bundled
here. They do not automatically receive later changes made in another source
repository.
