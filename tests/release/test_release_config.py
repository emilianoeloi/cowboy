"""Guardrails for the project's release automation configuration."""

import json
import re
import shutil
import subprocess
import textwrap
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = REPO_ROOT / "release-please-config.json"
MANIFEST_PATH = REPO_ROOT / ".release-please-manifest.json"
RELEASE_WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "release-please.yml"
TITLE_WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "pr-title.yml"


class TestReleaseConfiguration(unittest.TestCase):
    def setUp(self) -> None:
        self.config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        self.manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        self.package = self.config["packages"]["."]
        self.release_workflow = RELEASE_WORKFLOW_PATH.read_text(encoding="utf-8")
        self.title_workflow = TITLE_WORKFLOW_PATH.read_text(encoding="utf-8")

    def test_release_config_and_manifest_are_valid(self) -> None:
        self.assertIn("$schema", self.config)
        self.assertIn(".", self.config["packages"])
        self.assertEqual(set(self.manifest), {"."})
        self.assertRegex(self.manifest["."], r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")

    def test_release_tags_use_clean_v_semver(self) -> None:
        self.assertTrue(self.package["include-v-in-tag"])
        self.assertFalse(self.package["include-component-in-tag"])

    def test_release_extra_files_do_not_override_apm_package_version(self) -> None:
        # apm.yml's version is the APM package version, not the application release tag.
        self.assertNotIn("apm.yml", self.package.get("extra-files", []))

    def test_release_as_is_not_pinned_in_config(self) -> None:
        self.assertNotIn("release-as", json.dumps(self.config).lower())

    def test_prerelease_versions_keep_prerelease_mode(self) -> None:
        if "-" in self.manifest["."]:
            self.assertEqual(self.package.get("versioning"), "prerelease")

    def test_release_workflow_is_manual_merge_only_and_pinned(self) -> None:
        self.assertRegex(self.release_workflow, r"(?m)^\s+branches:\s*\[main\]")
        self.assertIn("contents: write", self.release_workflow)
        self.assertIn("pull-requests: write", self.release_workflow)
        self.assertIn("group: release-please", self.release_workflow)
        self.assertIn("cancel-in-progress: false", self.release_workflow)
        self.assertRegex(
            self.release_workflow,
            r"googleapis/release-please-action@[0-9a-f]{40}\s+# v5\.0\.4",
        )
        for forbidden in (
            "auto-merge",
            "automerge",
            "gh pr merge",
            "--auto",
            "enablePullRequestAutoMerge",
        ):
            self.assertNotIn(forbidden.lower(), self.release_workflow.lower())

    def test_pull_request_title_workflow_checks_conventional_commits(self) -> None:
        self.assertIn("pull_request:", self.title_workflow)
        self.assertIn("[opened, edited, synchronize, reopened]", self.title_workflow)
        self.assertIn("contents: read", self.title_workflow)
        self.assertIn("PR_TITLE", self.title_workflow)
        title_pattern = (
            r"^(feat|fix|docs|chore|refactor|test|ci|build|perf|revert|style)"
            r"(\([a-z0-9._/-]+\))?!?: .+"
        )
        self.assertIn(title_pattern, self.title_workflow)
        self.assertIn(f"TITLE_PATTERN='{title_pattern}'", self.title_workflow)
        self.assertIn("=~ $TITLE_PATTERN", self.title_workflow)
        valid_titles = (
            "fix: correct a bug",
            "feat(calc): add logarithms",
            "refactor(api)!: break API",
        )
        for title in valid_titles:
            self.assertRegex(title, title_pattern)
        for title in ("fix:", "feature: add a feature", "fix : incorrect spacing"):
            self.assertNotRegex(title, title_pattern)

    def test_pull_request_title_workflow_runs_in_bash(self) -> None:
            bash = shutil.which("bash")
            if bash is None:
                self.skipTest("bash is unavailable")

            script_marker = "        run: |\n"
            self.assertIn(script_marker, self.title_workflow)
            script = textwrap.dedent(self.title_workflow.split(script_marker, 1)[1])
            syntax = subprocess.run(
                [bash, "-n"],
                input=script,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(syntax.returncode, 0, syntax.stderr)

            for title, expected_status in (
                ("feat(ci): automate releases", 0),
                ("fix:", 1),
            ):
                with self.subTest(title=title):
                    result = subprocess.run(
                        [bash, "-c", script],
                        env={"PR_TITLE": title},
                        text=True,
                        capture_output=True,
                        check=False,
                    )
                    self.assertEqual(
                        result.returncode,
                        expected_status,
                        result.stderr + result.stdout,
                    )


if __name__ == "__main__":
    unittest.main()
