# MCP host configuration

The repository-root `.mcp.json` declares the existing SonarQube and Azure DevOps
Server MCP entries using `stdio`. A compatible host must support this
configuration format and stdio servers. Open the repository in the host and
explicitly select or add `.mcp.json` if needed; hosts differ, and the file is
not automatically loaded by every host. Check the host's documentation for
project configuration and environment-variable substitution support.

The root configuration contains deployment-specific settings; keep them out of
shared documentation. Its token values are environment-variable references,
not credentials. Supply the referenced tokens through the host's secure secret
input or environment mechanism before starting the servers. Do not put token
values in `.mcp.json`, source control, chat, command-line arguments, logs, or
MCP tool inputs.

The bundled SonarQube server requires Python 3.11 or newer and `uv`. From the
repository root, prepare its environment with `uv sync`; the configured server
command is `uv run sonarqube-mcp-server`. For server setup, environment
requirements, and tool details, see the [bundled SonarQube MCP server
guide](../../src/max_mcp_server/README.md).
