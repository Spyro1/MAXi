"""Fetch every issue for a SonarQube branch into a SQLite database."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


DEFAULT_PAGE_SIZE = 500
DEFAULT_REQUEST_TIMEOUT_SECONDS = 30


class FetcherError(Exception):
    """An expected API response or output error."""


def _required_environment(name):
    value = os.environ.get(name)
    if not value or not value.strip():
        raise FetcherError("{} is required.".format(name))
    return value.strip()


def _integer_environment(name, default):
    value = os.environ.get(name, str(default))
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        raise FetcherError("{} must be a positive integer.".format(name)) from None
    if parsed < 1:
        raise FetcherError("{} must be a positive integer.".format(name))
    return parsed


def _page_size():
    return _integer_environment("SONARQUBE_PAGE_SIZE", DEFAULT_PAGE_SIZE)


def _request_timeout():
    return _integer_environment(
        "SONARQUBE_REQUEST_TIMEOUT_SECONDS", DEFAULT_REQUEST_TIMEOUT_SECONDS
    )


def _search_url(branch, page, page_size=None):
    if not isinstance(branch, str) or not branch:
        raise FetcherError("A branch name is required.")
    if page_size is None:
        page_size = _page_size()
    query = urlencode(
        (
            ("components", _required_environment("SONARQUBE_PROJECT_UUID")),
            ("branch", branch),
            ("issueStatuses", "CONFIRMED,OPEN"),
            ("additionalFields", "_all"),
            ("p", page),
            ("ps", page_size),
        )
    )
    return "{}/api/issues/search?{}".format(
        _required_environment("SONARQUBE_HOST").rstrip("/"), query
    )


def _output_path(branch):
    safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", branch).strip("._-") or "branch"
    branch_hash = hashlib.sha256(branch.encode("utf-8")).hexdigest()[:12]
    return Path(_required_environment("SONARQUBE_OUTPUT_DIR")) / "sonar-issues-{}-{}.sqlite".format(
        safe_name[:100], branch_hash
    )


def _response_page(branch, token, page, page_size=None):
    if page_size is None:
        page_size = _page_size()
    credentials = base64.b64encode((token + ":").encode("utf-8")).decode("ascii")
    request = Request(
        _search_url(branch, page, page_size),
        headers={"Authorization": "Basic " + credentials},
    )
    try:
        with urlopen(request, timeout=_request_timeout()) as response:
            body = response.read()
    except HTTPError as error:
        if error.code == 401:
            message = "SonarQube authentication failed (HTTP 401). Check SONAR_TOKEN."
        elif error.code == 403:
            message = "SonarQube denied access (HTTP 403). Check token permissions."
        else:
            message = "SonarQube returned HTTP {} while fetching issues.".format(
                error.code
            )
        raise FetcherError(message) from None
    except URLError:
        raise FetcherError("Unable to reach SonarQube while fetching issues.") from None

    try:
        result = json.loads(body)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise FetcherError("SonarQube returned a response that is not valid JSON.") from None
    if not isinstance(result, dict):
        raise FetcherError("SonarQube returned an invalid issues response.")
    return result


def _integer(value, name, minimum):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise FetcherError("SonarQube returned an invalid {}.".format(name))
    return value


def _issue_key(issue):
    if not isinstance(issue, dict):
        raise FetcherError("SonarQube returned an issue that is not a JSON object.")
    key = issue.get("key")
    if not isinstance(key, str) or not key.strip():
        raise FetcherError("SonarQube returned an issue with a missing or invalid key.")
    impacts = issue.get("impacts", [])
    if impacts is None:
        return key
    if not isinstance(impacts, list):
        raise FetcherError("SonarQube returned invalid issue impacts.")
    for impact in impacts:
        if not isinstance(impact, dict) or any(
            value is not None and not isinstance(value, str)
            for value in (impact.get("softwareQuality"), impact.get("severity"))
        ):
            raise FetcherError("SonarQube returned an invalid issue impact.")
    return key


def _metadata(page, name):
    entries = page.get(name, [])
    if not isinstance(entries, list):
        raise FetcherError("SonarQube returned invalid {} metadata.".format(name))
    result = {}
    for entry in entries:
        if not isinstance(entry, dict):
            raise FetcherError("SonarQube returned an invalid {} entry.".format(name))
        key = entry.get("key")
        if not isinstance(key, str) or not key:
            raise FetcherError(
                "SonarQube returned a {} entry with no valid identity.".format(name)
            )
        result.setdefault(key, entry)
    return result


def fetch_issues(branch, token):
    """Fetch and validate every issue page for branch."""
    if not isinstance(token, str) or not token:
        raise FetcherError("A non-empty SonarQube user token is required.")

    print("Fetching SonarQube issues...", file=sys.stderr, flush=True)
    first_page = _response_page(branch, token, 1)
    paging = first_page.get("paging")
    if not isinstance(paging, dict) or not isinstance(first_page.get("issues"), list):
        raise FetcherError("SonarQube returned an incomplete issues response.")
    page_size = _integer(paging.get("pageSize"), "page size", 1)
    total = _integer(paging.get("total"), "issue total", 0)
    page_count = max(1, (total + page_size - 1) // page_size)
    issues = []
    seen = set()
    metadata = {"components": {}, "rules": {}}

    for page_number in range(1, page_count + 1):
        page = first_page if page_number == 1 else _response_page(
            branch, token, page_number, page_size
        )
        current_paging = page.get("paging")
        current_issues = page.get("issues")
        if not isinstance(current_paging, dict) or not isinstance(current_issues, list):
            raise FetcherError("SonarQube returned an incomplete issues response.")
        current_index = current_paging.get("pageIndex")
        if (
            isinstance(current_index, bool)
            or not isinstance(current_index, int)
            or current_index != page_number
        ):
            raise FetcherError("SonarQube returned an inconsistent page index.")
        current_size = current_paging.get("pageSize")
        if (
            isinstance(current_size, bool)
            or not isinstance(current_size, int)
            or current_size != page_size
        ):
            raise FetcherError("SonarQube changed page size while fetching issues.")
        current_total = current_paging.get("total")
        if (
            isinstance(current_total, bool)
            or not isinstance(current_total, int)
            or current_total != total
        ):
            raise FetcherError("SonarQube changed the issue total while fetching issues.")

        expected = min(page_size, total - (page_number - 1) * page_size)
        if len(current_issues) != expected:
            raise FetcherError(
                "SonarQube returned an incomplete page of issues "
                "(expected {}, received {}).".format(expected, len(current_issues))
            )
        for issue in current_issues:
            key = _issue_key(issue)
            if key in seen:
                raise FetcherError("SonarQube returned a duplicate issue key.")
            seen.add(key)
            issues.append(issue)
        for name in metadata:
            for key, entry in _metadata(page, name).items():
                metadata[name].setdefault(key, entry)
        print(
            "Fetched page {}/{}: {}/{} issues".format(
                page_number, page_count, len(issues), total
            ),
            file=sys.stderr,
            flush=True,
        )

    if len(issues) != total:
        raise FetcherError(
            "SonarQube returned an incomplete issue set "
            "(expected {}, received {}).".format(total, len(issues))
        )
    export = {
        key: first_page[key] for key in ("paging", "facets") if key in first_page
    }
    export.update(
        issues=issues,
        components=list(metadata["components"].values()),
        rules=list(metadata["rules"].values()),
        pagesFetched=page_count,
    )
    return export


def _text(record, field):
    value = record.get(field)
    return value if isinstance(value, str) else None


def write_sqlite(output_path, export):
    """Atomically replace output_path with a queryable issue database."""
    output_path = Path(output_path)
    descriptor, temporary_path = tempfile.mkstemp(
        prefix=output_path.name + ".", suffix=".tmp", dir=str(output_path.parent)
    )
    os.close(descriptor)
    try:
        connection = sqlite3.connect(temporary_path)
        try:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.executescript(
                """
                CREATE TABLE issues (
                    issue_key TEXT PRIMARY KEY, project TEXT, component TEXT,
                    rule TEXT, severity TEXT, status TEXT, message TEXT,
                    line INTEGER, issue_type TEXT, raw_json TEXT NOT NULL
                );
                CREATE INDEX issues_severity_index ON issues(severity);
                CREATE INDEX issues_status_index ON issues(status);
                CREATE INDEX issues_component_index ON issues(component);
                CREATE INDEX issues_rule_index ON issues(rule);
                CREATE TABLE issue_impacts (
                    issue_key TEXT NOT NULL REFERENCES issues(issue_key),
                    impact_index INTEGER NOT NULL, software_quality TEXT,
                    severity TEXT, PRIMARY KEY (issue_key, impact_index)
                );
                CREATE INDEX issue_impacts_severity_index
                    ON issue_impacts(software_quality, severity);
                CREATE TABLE components (
                    component_key TEXT PRIMARY KEY, path TEXT, name TEXT,
                    qualifier TEXT, raw_json TEXT NOT NULL
                );
                CREATE TABLE rules (
                    rule_key TEXT PRIMARY KEY, name TEXT, language TEXT,
                    raw_json TEXT NOT NULL
                );
                CREATE TABLE export_metadata (
                    metadata_key TEXT PRIMARY KEY, raw_json TEXT NOT NULL
                );
                """
            )
            with connection:
                for issue in export["issues"]:
                    line = issue.get("line")
                    if isinstance(line, bool) or not isinstance(line, int):
                        line = None
                    connection.execute(
                        "INSERT INTO issues VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (
                            issue["key"], _text(issue, "project"),
                            _text(issue, "component"), _text(issue, "rule"),
                            _text(issue, "severity"), _text(issue, "status"),
                            _text(issue, "message"), line, _text(issue, "type"),
                            json.dumps(issue, ensure_ascii=False, separators=(",", ":")),
                        ),
                    )
                    for index, impact in enumerate(issue.get("impacts") or []):
                        connection.execute(
                            "INSERT INTO issue_impacts VALUES (?, ?, ?, ?)",
                            (
                                issue["key"], index, impact.get("softwareQuality"),
                                impact.get("severity"),
                            ),
                        )
                for component in export.get("components", []):
                    connection.execute(
                        "INSERT INTO components VALUES (?, ?, ?, ?, ?)",
                        (
                            component["key"], _text(component, "path"),
                            _text(component, "name"), _text(component, "qualifier"),
                            json.dumps(component, ensure_ascii=False, separators=(",", ":")),
                        ),
                    )
                for rule in export.get("rules", []):
                    connection.execute(
                        "INSERT INTO rules VALUES (?, ?, ?, ?)",
                        (
                            rule["key"], _text(rule, "name"), _text(rule, "lang"),
                            json.dumps(rule, ensure_ascii=False, separators=(",", ":")),
                        ),
                    )
                for key, value in export.items():
                    if key not in {"issues", "components", "rules"}:
                        connection.execute(
                            "INSERT INTO export_metadata VALUES (?, ?)",
                            (key, json.dumps(value, ensure_ascii=False, separators=(",", ":"))),
                        )
        finally:
            connection.close()
        os.replace(temporary_path, str(output_path))
    finally:
        if os.path.exists(temporary_path):
            os.remove(temporary_path)


def _parser():
    parser = argparse.ArgumentParser(
        description=(
            "Fetch all confirmed and open SonarQube issues for a branch. "
            "Uses the inherited SONAR_TOKEN without prompting."
        )
    )
    parser.add_argument("branch", help="SonarQube branch name")
    return parser


def _resolve_token():
    token = os.environ.get("SONAR_TOKEN")
    if not token:
        raise FetcherError("SONAR_TOKEN must contain a non-empty SonarQube user token.")
    return token


def main(argv=None):
    parser = _parser()
    arguments = parser.parse_args(argv)
    try:
        token = _resolve_token()
        export = fetch_issues(arguments.branch, token)
        output_path = _output_path(arguments.branch)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        write_sqlite(output_path, export)
    except (FetcherError, OSError, sqlite3.Error) as error:
        parser.exit(2, "Error: {}\n".format(error))
    print(
        "Fetched {} issues across {} pages to {}".format(
            len(export["issues"]), export["pagesFetched"], output_path
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
