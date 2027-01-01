"""The NGINX C standard source list fits connectors with and without old modules."""

from __future__ import annotations

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


FRAMEWORK = Path(__file__).resolve().parents[2]
CHECKS = FRAMEWORK / "connector_suite/modsecurity_connector_ci/checks/connectors/nginx"
REMOVED = ("common/src/redaction.c", "common/src/crs.c")
MESSAGE = "NGINX C17 list exactly matches real NGINX config C sources"


class NginxCStandardSourcesTest(unittest.TestCase):
    def _verdict(self, present: tuple[str, ...], configured: tuple[str, ...]) -> str:
        script = (CHECKS / "check-nginx-c-standards.sh").read_text(encoding="utf-8")
        listed = set(
            re.findall(r"(?:connectors/nginx|connectors|common)/[\w./-]+\.c", script)
        )
        self.assertLessEqual(set(REMOVED), listed)
        kept = sorted(listed - set(REMOVED))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            for source in [*kept, *present]:
                (root / source).parent.mkdir(parents=True, exist_ok=True)
                (root / source).touch()
            config = []
            for source in [*kept, *configured]:
                if source.startswith("connectors/nginx/"):
                    config.append(
                        "$ngx_addon_dir/" + source.removeprefix("connectors/nginx/")
                    )
                elif source.startswith("common/src/"):
                    config.append(
                        "$MSCONNECTOR_COMMON_SRC/" + source.removeprefix("common/src/")
                    )
                else:
                    config.append("$MSCONNECTOR_PROFILE_REGISTRY_ROOT/" + source)
            (root / "connectors/nginx/config").write_text(
                "\n".join(config), encoding="utf-8"
            )
            (root / "common/include").mkdir(parents=True)
            git = [
                "git",
                "-C",
                str(root),
                "-c",
                "user.name=test",
                "-c",
                "user.email=test@localhost",
                "-c",
                "commit.gpgsign=false",
            ]
            for arguments in (
                ["init", "-q"],
                ["commit", "-q", "--allow-empty", "-m", "fixture"],
            ):
                subprocess.run([*git, *arguments], check=True, timeout=30)
            revision = subprocess.run(
                [*git, "rev-parse", "HEAD"],
                check=True,
                timeout=30,
                capture_output=True,
                text=True,
            ).stdout.strip()
            result = subprocess.run(
                [sys.executable, str(CHECKS / "check-nginx-c-standard-wiring.py")],
                env={
                    **os.environ,
                    "CONNECTOR_ROOT": str(root),
                    "CONNECTOR_REVISION": revision,
                    "TEST_ROOT": str(FRAMEWORK),
                    "PYTHONPATH": f"{FRAMEWORK}:{FRAMEWORK / 'connector_suite'}",
                },
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )
        verdicts = [
            line.split(":")[0] for line in result.stdout.splitlines() if MESSAGE in line
        ]
        self.assertEqual(len(verdicts), 1, result.stdout + result.stderr)
        return verdicts[0]

    def test_connector_with_the_old_modules(self) -> None:
        self.assertEqual(self._verdict(REMOVED, REMOVED), "PASS")

    def test_connector_without_the_old_modules(self) -> None:
        self.assertEqual(self._verdict((), ()), "PASS")

    def test_present_module_must_still_be_configured(self) -> None:
        self.assertEqual(self._verdict(REMOVED, ()), "FAIL")


if __name__ == "__main__":
    unittest.main()
