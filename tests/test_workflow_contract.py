"""Static discovery and wiring checks for the delivery workflow."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".github" / "agents"
SKILL = ROOT / ".github" / "skills" / "delivery-workflow"
MCP_CONFIG = ROOT / ".vscode" / "mcp.json"
EXPECTED_TOOLS = {
    "max-agent": {
        "read",
        "search",
        "edit",
        "execute",
        "agent",
        "todo",
    },
    "item-reader": {"azure-devops-server/*"},
    "planner": {
        "read",
        "search",
    },
    "researcher": {
        "read",
        "search",
        "sonarqube_analyzeFile",
        "sonarqube_getPotentialSecurityIssues",
        "sonarqube/search_sonar_issues_in_projects",
    },
    "implementer": {
        "read",
        "search",
        "edit",
        "execute",
    },
    "reviewer": {
        "read",
        "search",
        "execute",
    },
}
SPECIALISTS = {
    "item-reader",
    "planner",
    "researcher",
    "implementer",
    "reviewer",
}


def frontmatter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"Missing frontmatter: {path}")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"Unclosed frontmatter: {path}") from exc

    fields = {}
    for line in lines[1:end]:
        key, separator, value = line.partition(":")
        if not separator or key in fields:
            raise ValueError(f"Invalid or duplicate field in {path}: {line}")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("[") and value.endswith("]"):
            fields[key] = [
                item.strip().strip("'\"")
                for item in value[1:-1].split(",")
                if item.strip()
            ]
            continue
        elif value in ("true", "false"):
            fields[key] = value == "true"
            continue
        fields[key] = value.strip("'\"")
    return fields


class WorkflowContractTests(unittest.TestCase):
    def test_agent_names_tools_and_visibility_are_scoped(self):
        paths = list(AGENTS.glob("*.agent.md"))
        actual = {path.name[: -len(".agent.md")] for path in paths}
        self.assertEqual(actual, set(EXPECTED_TOOLS))

        for name, tools in EXPECTED_TOOLS.items():
            path = AGENTS / f"{name}.agent.md"
            fields = frontmatter(path)
            body = path.read_text(encoding="utf-8").split("---", 2)[2]
            self.assertEqual(fields["name"], name)
            self.assertTrue(fields["description"])
            self.assertEqual(set(fields["tools"]), tools)
            self.assertNotIn("cmc", name.lower())
            self.assertNotIn("hooks", fields)
            self.assertNotIn("model", fields)
            self.assertEqual(fields["user-invocable"], name == "max-agent")
            self.assertIn("## Chat introduction", body)
            self.assertIn("first user-visible response", body)
            self.assertIn("MAX |", body)

        coordinator = frontmatter(AGENTS / "max-agent.agent.md")
        self.assertTrue(coordinator["disable-model-invocation"])
        self.assertEqual(set(coordinator["agents"]), SPECIALISTS)
        coordinator_body = (
            AGENTS / "max-agent.agent.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Before invoking a specialist", coordinator_body)
        for name in SPECIALISTS:
            fields = frontmatter(AGENTS / f"{name}.agent.md")
            self.assertEqual(fields["agents"], [])

        researcher_tools = set(
            frontmatter(AGENTS / "researcher.agent.md")["tools"]
        )
        self.assertIn("sonarqube_analyzeFile", researcher_tools)
        self.assertIn("sonarqube_getPotentialSecurityIssues", researcher_tools)
        self.assertIn("sonarqube/search_sonar_issues_in_projects", researcher_tools)

    def test_read_only_roles_cannot_edit_or_execute(self):
        read_only = ("item-reader", "planner", "researcher")
        for name in read_only:
            tools = set(frontmatter(AGENTS / f"{name}.agent.md")["tools"])
            self.assertNotIn("edit", tools)
            self.assertNotIn("execute", tools)

        reader = (AGENTS / "item-reader.agent.md").read_text(encoding="utf-8")
        self.assertIn("read-only", reader.lower())
        self.assertIn("remote write", reader.lower())
        normalized_reader = " ".join(reader.split())
        self.assertIn("Do not attempt Azure retrieval until", normalized_reader)
        self.assertIn(
            "Never ask the user to paste a token into chat",
            normalized_reader,
        )

    def test_azure_mcp_is_configured_read_only_with_secure_token_input(self):
        config = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
        self.assertEqual(set(config), {"inputs", "servers"})
        inputs = {item["id"]: item for item in config["inputs"]}
        self.assertEqual(
            set(inputs),
            {"azure-devops-server-token", "sonarqube-token"},
        )
        self.assertTrue(inputs["azure-devops-server-token"]["password"])
        self.assertTrue(inputs["sonarqube-token"]["password"])

        servers = config["servers"]
        self.assertEqual(set(servers), {"azure-devops-server", "sonarqube"})
        server = servers["azure-devops-server"]
        self.assertEqual(server["type"], "stdio")
        self.assertEqual(server["command"], "uvx")
        self.assertEqual(server["args"][-1], "azure-devops-server-mcp")
        env = server["env"]
        self.assertEqual(env["AZURE_DEVOPS_SERVER_READONLY"], "true")
        self.assertEqual(
            env["AZURE_DEVOPS_SERVER_TOKEN"],
            "${input:azure-devops-server-token}",
        )
        sonarqube_server = servers["sonarqube"]
        self.assertEqual(sonarqube_server["type"], "stdio")
        self.assertEqual(sonarqube_server["command"], "java")
        sonarqube_env = sonarqube_server["env"]
        self.assertEqual(
            sonarqube_env["SONARQUBE_TOKEN"],
            "${input:sonarqube-token}",
        )
        self.assertEqual(
            sonarqube_env["SONARQUBE_URL"],
            "https://prod.sonarqube.siemens.com",
        )
        self.assertEqual(
            sonarqube_env["SONARQUBE_PROJECT_KEY"],
            "DI_MC.sinumerik_cmc",
        )
        self.assertIn("Never ask for", (AGENTS / "max-agent.agent.md").read_text(
            encoding="utf-8"
        ))

    def test_prompt_and_skill_are_discoverable(self):
        prompt = frontmatter(ROOT / ".github" / "prompts" / "deliver.prompt.md")
        self.assertEqual(prompt["agent"], "max-agent")
        self.assertTrue(prompt["description"])
        prompt_text = (ROOT / ".github" / "prompts" / "deliver.prompt.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("user's requested", prompt_text)
        self.assertNotIn("${input}", prompt_text)

        skill_file = SKILL / "SKILL.md"
        skill = frontmatter(skill_file)
        self.assertEqual(skill["name"], SKILL.name)
        self.assertTrue(skill["description"])
        self.assertLess(len(skill_file.read_text(encoding="utf-8").splitlines()), 500)
        expected_references = {
            "delegation.md",
            "plan-contract.md",
            "work-item-intake.md",
        }
        self.assertEqual(
            {path.name for path in (SKILL / "references").glob("*.md")},
            expected_references,
        )
        for reference in (SKILL / "references").glob("*.md"):
            self.assertTrue(frontmatter(reference)["description"])

    def test_relative_markdown_links_resolve(self):
        documents = list((ROOT / ".github").rglob("*.md"))
        documents.append(ROOT / "README.md")
        for document in documents:
            text = document.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if "://" in target or target.startswith("#"):
                    continue
                relative = target.split("#", 1)[0].strip("<>")
                self.assertTrue(
                    (document.parent / relative).exists(),
                    f"{document}: {target}",
                )

    def test_customization_bodies_are_structured_without_prose_wrapping(self):
        for document in (ROOT / ".github").rglob("*.md"):
            with self.subTest(document=document.relative_to(ROOT)):
                text = document.read_text(encoding="utf-8")
                frontmatter(document)
                body = text.split("---", 2)[2]
                self.assertRegex(body, r"(?m)^# ")
                for line in body.splitlines():
                    if line.strip():
                        self.assertRegex(
                            line,
                            r"^(?:#{1,6} |[-*] |\d+\. |\|)",
                            f"{document}: use one complete heading, bullet, step, or table row per line",
                        )

    def test_coordinator_routes_every_role_and_keeps_plan_gate(self):
        coordinator = (AGENTS / "max-agent.agent.md").read_text(
            encoding="utf-8"
        )
        for name in EXPECTED_TOOLS:
            if name != "max-agent":
                self.assertIn(f"`{name}`", coordinator)
        self.assertIn("../skills/delivery-workflow/SKILL.md", coordinator)
        self.assertIn("explicit approval", coordinator.lower())
        normalized = " ".join(coordinator.split())
        self.assertIn("Do not request routine phase-by-phase workflow approval.", normalized)

        contract = (SKILL / "references" / "plan-contract.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("plan-rev-<n>-<specific-change>.md", contract)
        self.assertIn("same `runs/<task-id>/` folder", contract)
        self.assertIn("including earlier filenames without a", contract)
        self.assertIn("exact revision", contract)
        self.assertIn("material", contract.lower())
        self.assertIn("File Impact Analysis", contract)
        self.assertIn("Per-file change breakdown", contract)
        self.assertIn("DO (In-Scope)", contract)
        self.assertIn("DO NOT (Out-of-Scope)", contract)
        self.assertIn("minimalist", contract.lower())
        self.assertIn("new plan revision", contract.lower())
        self.assertIn("File Impact Analysis", coordinator)
        self.assertIn("hard boundary", normalized)
        self.assertIn("same topic folder", normalized)
        self.assertIn("plan-rev-<n>-<specific-change>.md", normalized)

        delegation = (
            SKILL / "references" / "delegation.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Stage-specific tools", delegation)
        self.assertIn("Parallel investigations", delegation)
        self.assertIn("database", delegation.lower())
        self.assertIn("web query", delegation.lower())
        self.assertIn("SonarQube tools", delegation)

    def test_runs_are_ignored_and_no_auto_approval_is_configured(self):
        gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn("runs/", gitignore)
        agents = list(AGENTS.glob("*.agent.md"))
        self.assertTrue(all("hooks" not in frontmatter(path) for path in agents))
        self.assertFalse((ROOT / ".github" / "hooks").exists())

        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        self.assertIn("does not disable", readme)
        self.assertIn("permission prompts", readme)


if __name__ == "__main__":
    unittest.main()
